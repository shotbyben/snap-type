-- Runs the gallery script against a pretend Resolve.  luajit test/gallery.lua ROOT_OF_PROJECT
local root = arg[1]
local home = os.getenv("SNAP_TMP") .. "/home"
os.execute(string.format("mkdir -p '%s/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion' && ln -sfn '%s/dist/Snap Type' '%s/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Snap Type'", home, root, home))
os.getenv = function(k) return k == "HOME" and home or nil end

local rate, sep, F = 24, ":", nil
local tl
local function Tool(name) local t = { set = {} } function t:GetAttrs() return { TOOLS_RegID = "Fuse.SnapType", TOOLS_Name = name } end function t:SetInput(k, v) t.set[k] = v end return t end
local uid = 0
local function Item(s, e, title)
	uid = uid + 1
	local it, tools = { s = s, e = e, id = tostring(uid) }, {}
	for _, n in ipairs(title or {}) do tools[#tools + 1] = Tool(n) end
	it.tool, it.tools = tools[1], tools
	function it:GetStart() return it.s end function it:GetEnd() return it.e end function it:GetUniqueId() return it.id end
	function it:GetFusionCompCount() return title and 1 or 0 end
	function it:GetFusionCompByIndex() return { GetToolList = function() return tools end, Lock = function() end, Unlock = function() end, StartUndo = function() end, EndUndo = function() end } end
	return it
end
local function Timeline(start, tracks)
	local t = { tracks = tracks, start = start, now = start, locked = {} }
	function t:GetStartFrame() return start end
	function t:GetEndFrame() local m = start for _, tr in ipairs(tracks) do for _, i in ipairs(tr) do m = math.max(m, i.e) end end return m end
	function t:GetTrackCount() return #tracks end function t:GetItemListInTrack(_, i) return tracks[i] end
	function t:GetSetting() return tostring(rate) end
	function t:GetStartTimecode() return F.timecodeOf(start, rate, sep) end
	function t:GetCurrentTimecode() return F.timecodeOf(t.now, rate, sep) end
	function t:SetCurrentTimecode(tc) t.now = math.min(F.framesOf(tc, rate), t:GetEndFrame()) return true end
	function t:GetIsTrackLocked(_, i) return t.locked[i] or false end
	function t:AddTrack() tracks[#tracks + 1] = {} return true end
	function t:InsertFusionTitleIntoTimeline(name) -- pushes later clips, like the real one
		for _, tr in ipairs(tracks) do for _, i in ipairs(tr) do assert(i.e <= t.now, "a clip was pushed") end end
		local i = Item(t.now, t.now + 120, F.inside(name)) table.insert(tracks[1], i) return i
	end
	function t:MoveItems(l, p)
		local i = l[1]
		for _, tr in ipairs(tracks) do for n = #tr, 1, -1 do if tr[n] == i then table.remove(tr, n) end end end
		i.e = p.startFrame + i.e - i.s i.s = p.startFrame
		for _, o in ipairs(tracks[p.trackIndex]) do assert(o.s >= i.e or o.e <= i.s, "a clip was covered") end
		table.insert(tracks[p.trackIndex], i) return true
	end
	function t:GetSelectedClips() return t.selected or {} end function t:GetCurrentVideoItem() return tracks[1][1] end
	return t
end
resolve = { GetProjectManager = function() return { GetCurrentProject = function() return { GetCurrentTimeline = function() return tl end } end } end }

-- a window that accepts everything and remembers what it was given
local ids, order = {}, {}
local function El(kind) return function(_, a, b) local e = type(a) == "table" and a or {} e.kind = kind if e.ID then ids[e.ID] = e end return e end end
local ui = setmetatable({ FindWindow = function() end }, { __index = function(_, k) return El(k) end })
local timer = { Start = function() end, Stop = function() end }
ui.Timer = function() return timer end
fu = { UIManager = ui }
local On = setmetatable({}, { __index = function(t, k) local v = {} rawset(t, k, v) return v end })
local disp = { On = {}, AddWindow = function() return { RecalcLayout = function() end, On = On, GetItems = function() return ids end, Show = function() end, Hide = function() end } end, RunLoop = function() order.ran = true end, ExitLoop = function() end }
bmd = { UIDispatcher = function() return disp end }

SNAP_TYPE_TEST = true
local file = root .. "/gallery/Snap Type Gallery.lua"
F = dofile(file)
local D = F.data
-- the tools of a title are read from the title that was built
function F.inside(name)
	local f = assert(io.open(root .. "/dist/Titles/" .. name .. ".setting"), name) local s = f:read("*a") f:close()
	local l = {} for n in s:gmatch("(%w+) = Fuse%.SnapType") do l[#l + 1] = n end return l
end
local one, two, many = {}, {}, nil
for _, s in ipairs(D.styles) do
	assert(#s.texts > 0 and (s.values == nil) == (#F.inside(s.name) > 1), s.name)
	if s.values then one[#one + 1] = s else two[#two + 1] = s end
end
many = two[1]
-- timecode goes there and back
for _, r in ipairs({ { 24, ":" }, { 25, ":" }, { 29.97, ";" }, { 59.94, ";" }, { 23.976, ":" } }) do
	for n = 0, 400000, 7 do local tc = F.timecodeOf(n, r[1], r[2]) assert(F.framesOf(tc, r[1]) == n, tc .. " " .. n) end
end
assert(F.timecodeOf(1800, 29.97, ";") == "00:01:00;02")
-- a title lands at the playhead, above what is there, and nothing else moves
for _, r in ipairs({ { 24, ":" }, { 29.97, ";" } }) do
	rate, sep = r[1], r[2]
	local S = 3600 * math.floor(rate + 0.5)
	local a, b, c = Item(S, S + 500), Item(S + 500, S + 900), Item(S + 80, S + 200)
	tl = Timeline(S, { { a, b }, { c } }) tl.now = S + 100
	local msg = F.add(one[1], { "hello" })
	assert(msg:find("track 3"), msg)
	local t = tl.tracks[3][1]
	assert(t.s == S + 100 and t.tool.set.StyledText == "hello" and tl.now == S + 100)
	assert(a.s == S and b.s == S + 500 and c.s == S + 80 and #tl.tracks[1] == 2)
	tl.now = S + 400
	assert(F.add(one[2], {}):find("track 2"))
	tl.selected = { t, a }
	assert(F.restyle(one[5], {}):find("^Changed the title"))
	for k, v in pairs(one[5].values) do assert(t.tool.set[k] == v, k) end
	assert(t.tool.set.StyledText == "hello" and t.tool.set.Center == nil)
	assert(F.restyle(many, {}):find("Use Add"))
	tl.now = S + 1000 local last = many.texts[#many.texts]
	F.add(many, { [last.n] = "bye" })
	local m for _, tr in ipairs(tl.tracks) do for _, i in ipairs(tr) do if #i.tools > 1 then m = i end end end
	for _, x in ipairs(m.tools) do assert(x.set.StyledText == (x:GetAttrs().TOOLS_Name == "Text" .. last.n and "bye" or nil)) end
	tl.selected = { m } assert(F.restyle(one[5], {}):find("Use Add"))
	tl.selected = { a } assert(F.restyle(one[5], {}):find("^Select"))
	tl.locked[1] = true assert(F.add(one[1], {}):find("Unlock"))
end
tl = Timeline(86400, { {} }) assert(F.add(one[1], {}):find("^Added")) assert(tl.tracks[1][1].s == 86400)
tl = nil assert(F.add(one[1], {}):find("^Open"))
-- the window opens and every button works
SNAP_TYPE_TEST = nil
dofile(file)
assert(order.ran)
for n in ipairs(D.styles) do On["Style" .. n].Clicked() disp.On.Timeout({ who = "Play" }) end
for g in ipairs(D.groups) do On["Tab" .. g].Clicked() end
On.Add.Clicked() assert(ids.Message.Text:find("^Open"), ids.Message.Text)
local function has(p) local f = assert(io.open(p), p) f:close() end
for _, s in ipairs(D.styles) do has(root .. "/dist/Snap Type/pictures/" .. s.file .. ".jpg") for n = 0, D.frames - 1 do has(string.format("%s/dist/Snap Type/previews/%s/%02d.jpg", root, s.file, n)) end end
print("gallery ok, " .. #D.styles .. " styles")
