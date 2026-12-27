-- Snap Type Gallery: pick a text style by looking at it, type the words, add it to the timeline.
-- Resolve: Workspace > Scripts > Snap Type Gallery
local fu = fu or fusion or resolve:Fusion()
local ui = fu.UIManager
local disp = bmd.UIDispatcher(ui)

-- the styles and their pictures are installed next to Fusion's other folders
local function exists(p) local f = io.open(p, "r") if f then f:close() return true end end
local HOME = os.getenv("HOME") or ""
local ROOT
for _, p in ipairs({ HOME .. "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Snap Type/",
	(os.getenv("APPDATA") or "") .. "/Blackmagic Design/DaVinci Resolve/Support/Fusion/Snap Type/",
	HOME .. "/.local/share/DaVinciResolve/Fusion/Snap Type/" }) do
	if exists(p .. "styles.lua") then ROOT = p break end
end
assert(ROOT, "Snap Type: styles.lua is missing, install the plugin again")
local DATA = dofile(ROOT .. "styles.lua")

------------------------------------------------------------------------------
-- timecode
------------------------------------------------------------------------------
local function framesOf(tc, rate)
	local h, m, s, sep, f = tc:match("(%d+):(%d+):(%d+)([:;])(%d+)")
	h, m, s, f = tonumber(h), tonumber(m), tonumber(s), tonumber(f)
	local base = math.floor(rate + 0.5)
	local n = ((h * 60 + m) * 60 + s) * base + f
	if sep == ";" then
		local drop = base / 15
		local min = h * 60 + m
		n = n - drop * (min - math.floor(min / 10))
	end
	return n, sep
end
local function timecodeOf(n, rate, sep)
	local base = math.floor(rate + 0.5)
	if sep == ";" then
		local drop = base / 15
		local ten, one = base * 600 - drop * 9, base * 60 - drop
		local d, r = math.floor(n / ten), n % ten
		n = n + drop * 9 * d + (r >= drop and drop * math.floor((r - drop) / one) or 0)
	end
	local s = math.floor(n / base)
	return string.format("%02d:%02d:%02d%s%02d", math.floor(s / 3600), math.floor(s / 60) % 60, s % 60, sep, n % base)
end

------------------------------------------------------------------------------
-- timeline
------------------------------------------------------------------------------
local function timeline()
	local project = resolve:GetProjectManager():GetCurrentProject()
	return project and project:GetCurrentTimeline()
end

-- the texts inside a Snap Type title by their number, how many there are, and the composition they live in
local function letters(item)
	local ok, comp = pcall(function() return item:GetFusionCompCount() > 0 and item:GetFusionCompByIndex(1) end)
	if not ok or not comp then return {}, 0 end
	local found, n = {}, 0
	for _, tool in pairs(comp:GetToolList(false)) do
		local a = tool:GetAttrs()
		if (a.TOOLS_RegID or ""):find("SnapType", 1, true) then
			found[tonumber((a.TOOLS_Name or ""):match("^Text(%d+)")) or 1] = tool
			n = n + 1
		end
	end
	return found, n, comp
end

local function count(tl)
	local n, last = 0, tl:GetStartFrame()
	for t = 1, tl:GetTrackCount("video") do
		for _, it in ipairs(tl:GetItemListInTrack("video", t) or {}) do n = n + 1 last = math.max(last, it:GetEnd()) end
	end
	return n, last
end

-- lowest track that is above every clip in this stretch of time
local function freeTrack(tl, from, to, skip)
	local top = 1
	for t = 1, tl:GetTrackCount("video") do
		for _, it in ipairs(tl:GetItemListInTrack("video", t) or {}) do
			if it:GetUniqueId() ~= skip and it:GetStart() < to and it:GetEnd() > from then top = t end
		end
	end
	for t = top + 1, tl:GetTrackCount("video") do if not tl:GetIsTrackLocked("video", t) then return t end end
	if not tl:AddTrack("video") then return nil end
	return tl:GetTrackCount("video")
end

-- Resolve can only insert a title by pushing later clips along. So the title is made after the
-- last clip, where nothing can be pushed, and then moved to the playhead.
local function addTitle(style, words)
	local tl = timeline()
	if not tl then return "Open a timeline first." end
	local rate = tonumber(tl:GetSetting("timelineFrameRate")) or 24
	local now = tl:GetCurrentTimecode()
	local at, sep = framesOf(now, rate)
	-- frame numbers and timecode can start from different places
	local shift = tl:GetStartFrame() - framesOf(tl:GetStartTimecode(), rate)
	at = at + shift
	local before, last = count(tl)
	local tail = math.max(last, tl:GetEndFrame())
	if tl:GetIsTrackLocked("video", 1) then return "Unlock video track 1, then try again." end
	if before > 0 then
		tl:SetCurrentTimecode(timecodeOf(tail - shift, rate, sep))
		local there = framesOf(tl:GetCurrentTimecode(), rate) + shift
		if there < tail then
			tl:SetCurrentTimecode(now)
			return "The playhead could not go past the last clip, so nothing was added."
		end
	end
	local item = tl:InsertFusionTitleIntoTimeline(style.name)
	if not item then tl:SetCurrentTimecode(now) return "“" .. style.name .. "” is not installed. Restart Resolve after installing." end
	local tools = letters(item)
	for n, w in pairs(words) do
		if w ~= "" and tools[n] then tools[n]:SetInput("StyledText", w) end
	end
	local length = item:GetEnd() - item:GetStart()
	local msg = "Added " .. style.title .. "."
	if before > 0 then
		local track = freeTrack(tl, at, at + length, item:GetUniqueId())
		if not track or not tl:MoveItems({ item }, { trackIndex = track, startFrame = at }) then
			msg = style.title .. " is after your last clip. Drag it where you need it."
		else msg = "Added " .. style.title .. " on video track " .. track .. "." end
	end
	tl:SetCurrentTimecode(now)
	return msg
end

-- gives titles that are already on the timeline another style and keeps their words
local function restyle(style, words)
	local tl = timeline()
	if not tl then return "Open a timeline first." end
	if not style.values then return "“" .. style.title .. "” is built from several texts, so it can't replace another title. Use Add instead." end
	local items = tl:GetSelectedClips() or {}
	if #items == 0 then items = { tl:GetCurrentVideoItem() } end
	local done, built = 0, false
	for _, item in ipairs(items) do
		local tools, n, comp = letters(item)
		local tool = tools[1]
		if n > 1 then built = true
		elseif tool then
			comp:Lock()
			comp:StartUndo("Snap Type style")
			for id, v in pairs(DATA.defaults) do
				if style.values[id] ~= nil then v = style.values[id] end
				tool:SetInput(id, v)
			end
			if (words[1] or "") ~= "" then tool:SetInput("StyledText", words[1]) end
			comp:EndUndo(true)
			comp:Unlock()
			done = done + 1
		end
	end
	if done == 0 and built then return "That title is built from several texts, so its style can't be changed. Use Add instead." end
	if done == 0 then return "Select a Snap Type title on the timeline first." end
	return done == 1 and "Changed the title to " .. style.title .. "." or "Changed " .. done .. " titles to " .. style.title .. "."
end

------------------------------------------------------------------------------
-- window
------------------------------------------------------------------------------
if SNAP_TYPE_TEST then return { add = addTitle, restyle = restyle, framesOf = framesOf, timecodeOf = timecodeOf, data = DATA } end

local old = ui:FindWindow("SnapTypeGallery")
if old then old:Show() old:Raise() return end

local COLS, TW, TH = 4, 176, 99
local MOST = 1 -- the most texts in one style
local ABOUT = 70 -- room for four lines: a wrapping label does not ask for its own height here
for _, s in ipairs(DATA.styles) do MOST = math.max(MOST, #s.texts) end
local CSS = [[QWidget { background: #1c1c1f; color: #eee; font-size: 13px; }
QPushButton { background: #2c2c31; border: 1px solid #3a3a40; border-radius: 5px; padding: 6px 12px; }
QPushButton:hover { border-color: #8a8a92; }
QPushButton:checked { background: #eee; color: #111; }
QPushButton:disabled { background: #1c1c1f; color: #66666e; border-color: #2c2c31; }
QTextEdit { background: #111113; border: 1px solid #3a3a40; border-radius: 5px; font-size: 14px; }]]
local CARD = "QPushButton { background: #111113; border: 2px solid transparent; padding: 0px; border-radius: 6px; } QPushButton:hover { border-color: #77777f; } QPushButton:checked { border-color: #ffd21a; }"

local tabs, pages = {}, {}
for g, group in ipairs(DATA.groups) do
	tabs[g] = ui:Button { ID = "Tab" .. g, Text = group.name, Checkable = true, Checked = g == 1, Weight = 0 }
	local page = { ID = "Page" .. g, Weight = 1, Spacing = 10 }
	for i = 1, #group, COLS do
		local row = { Weight = 0, Spacing = 10 }
		for j = i, i + COLS - 1 do
			local s = DATA.styles[group[j]]
			if s then
				row[#row + 1] = ui:VGroup { Weight = 0, Spacing = 3,
					ui:Button { ID = "Style" .. group[j], Checkable = true, Flat = true, StyleSheet = CARD, ToolTip = s.about, Icon = ui:Icon { File = ROOT .. "pictures/" .. s.file .. ".jpg" },
						IconSize = { TW, TH }, MinimumSize = { TW + 8, TH + 8 }, MaximumSize = { TW + 8, TH + 8 } },
					ui:Label { Text = s.title, Alignment = { AlignHCenter = true }, Weight = 0 } }
			end
		end
		row[#row + 1] = ui:HGap(0, 1)
		page[#page + 1] = ui:HGroup(row)
	end
	page[#page + 1] = ui:VGap(0, 1)
	pages[g] = ui:VGroup(page)
end
tabs[#tabs + 1] = ui:HGap(0, 1)
tabs.Weight, tabs.Spacing = 0, 6
pages.ID, pages.Weight = "Pages", 1

-- one box for every text of the style; the ones a style does not need are hidden
local words = { Weight = 1, Spacing = 3 }
for n = 1, MOST do
	words[#words + 1] = ui:Label { ID = "Label" .. n, Weight = 0 }
	words[#words + 1] = ui:TextEdit { ID = "Words" .. n, Weight = 1, AcceptRichText = false, MinimumSize = { 10, 34 }, MaximumSize = { 4000, 110 } }
end
words[#words + 1] = ui:VGap(0, 0.01)

local win = disp:AddWindow({ ID = "SnapTypeGallery", WindowTitle = "Snap Type", Geometry = { 200, 60, 1230, 850 }, StyleSheet = CSS }, ui:VGroup { Spacing = 12,
	ui:HGroup(tabs),
	ui:HGroup { Weight = 1, Spacing = 18,
		ui:Stack(pages),
		ui:VGroup { Weight = 0, Spacing = 8, MinimumSize = { 412, 10 }, MaximumSize = { 412, 4000 },
			ui:Button { ID = "Preview", Weight = 0, Flat = true, StyleSheet = "border: none; background: #111113; padding: 0px;", IconSize = { 384, 216 }, MinimumSize = { 384, 216 }, MaximumSize = { 384, 216 } },
			ui:Label { ID = "Name", Weight = 0, StyleSheet = "font-size: 20px;" },
			ui:Label { ID = "About", Weight = 0, WordWrap = true, Alignment = { AlignTop = true, AlignLeft = true }, MinimumSize = { 412, ABOUT }, MaximumSize = { 412, ABOUT } },
			ui:VGroup(words),
			ui:Label { Text = "Leave a box empty to keep its example. Stars mark the *key word*.", Weight = 0, StyleSheet = "color: #a5a5ad;" },
			ui:Button { ID = "Add", Text = "Add at the playhead", Weight = 0, StyleSheet = "QPushButton { background: #ffd21a; color: #111; font-weight: bold; padding: 10px; border: none; border-radius: 5px; } QPushButton:hover { background: #ffe064; }" },
			ui:Button { ID = "Restyle", Text = "Change the selected title to this style", Weight = 0 },
			ui:Label { ID = "Message", Weight = 0, WordWrap = true, StyleSheet = "color: #ffd21a;", MinimumSize = { 10, 36 } } } } })
local it = win:GetItems()
local current, frame = nil, 0
local timer = ui:Timer { ID = "Play", Interval = 1000 / DATA.fps }

local function picture()
	it.Preview.Icon = ui:Icon { File = string.format("%spreviews/%s/%02d.jpg", ROOT, current.file, frame) }
end
local function choose(n)
	for i in ipairs(DATA.styles) do it["Style" .. i].Checked = i == n end
	current, frame = DATA.styles[n], 0
	it.Name.Text, it.About.Text, it.Message.Text = "<b>" .. current.title .. "</b>", current.about, ""
	for i = 1, MOST do
		local t = current.texts[i]
		it["Label" .. i].Hidden, it["Words" .. i].Hidden = t == nil, t == nil
		it["Words" .. i].PlainText = ""
		if t then it["Label" .. i].Text, it["Words" .. i].PlaceholderText = t.label, t.example end
	end
	it.Restyle.Enabled = current.values ~= nil
	win:RecalcLayout()
	picture()
end
local function open(g)
	for i in ipairs(DATA.groups) do it["Tab" .. i].Checked = i == g end
	it.Pages.CurrentIndex = g - 1
	choose(DATA.groups[g][1])
end
local function run(what)
	local typed = {}
	for i, t in ipairs(current.texts) do typed[t.n] = it["Words" .. i].PlainText or "" end
	local ok, msg = pcall(what, current, typed)
	it.Message.Text = ok and msg or "Something went wrong: " .. tostring(msg)
end

for g in ipairs(DATA.groups) do win.On["Tab" .. g].Clicked = function() open(g) end end
for n in ipairs(DATA.styles) do win.On["Style" .. n].Clicked = function() choose(n) end end
function win.On.Add.Clicked() run(addTitle) end
function win.On.Restyle.Clicked() run(restyle) end
function win.On.SnapTypeGallery.Close() disp:ExitLoop() end
function disp.On.Timeout(ev)
	if ev.who == "Play" and current then frame = (frame + 1) % DATA.frames picture() end
end

open(1)
win:Show()
timer:Start()
disp:RunLoop()
timer:Stop()
win:Hide()
