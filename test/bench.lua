-- Runs SnapType.fuse with stand-ins for Fusion's drawing classes and writes every
-- drawing step to a file. render.py turns the steps into pictures.
local dir, jobs, outname = arg[1], arg[2], arg[3]
-- fonts are read when a title asks for them
FONTS = setmetatable({}, { __index = function(t, k)
	local f = loadfile(os.getenv("SNAP_TMP") .. "/glyphs/" .. k:gsub("|", "_") .. ".lua")
	local v = f and f() or false
	rawset(t, k, v)
	return v
end })
local OUT = io.open(outname, "w")
local function J(v)
	local t = type(v)
	if t == "number" then if v ~= v or v == 1/0 or v == -1/0 then error("bad number") end return string.format("%.6g", v)
	elseif t == "string" then return '"' .. v:gsub('[%c"\\]', function(c) return string.format("\\u%04x", c:byte()) end) .. '"'
	elseif t == "boolean" then return tostring(v)
	elseif t == "table" then
		local r = {}
		if #v > 0 or next(v) == nil then for i = 1, #v do r[i] = J(v[i]) end return "[" .. table.concat(r, ",") .. "]" end
		for k, x in pairs(v) do r[#r + 1] = J(tostring(k)) .. ":" .. J(x) end
		return "{" .. table.concat(r, ",") .. "}"
	end
	return "null"
end
-- shapes: list of { points } contours, plus an optional outline width
local ShapeMT = {} ShapeMT.__index = ShapeMT
function Shape() return setmetatable({ c = {} }, ShapeMT) end
function ShapeMT:MoveTo(x, y) self.c[#self.c + 1] = { x, y } end
function ShapeMT:LineTo(x, y) local c = self.c[#self.c] c[#c + 1] = x c[#c + 1] = y end
function ShapeMT:Close() end
function ShapeMT:IsEmpty() return #self.c == 0 end
function ShapeMT:AddShape(o) for _, c in ipairs(o.c) do self.c[#self.c + 1] = c end self.outline = o.outline or self.outline end
function ShapeMT:Boundary()
	local a, b, c, d = 1e9, 1e9, -1e9, -1e9
	for _, k in ipairs(self.c) do for i = 1, #k, 2 do a, c = math.min(a, k[i]), math.max(c, k[i]) b, d = math.min(b, k[i + 1]), math.max(d, k[i + 1]) end end
	return { X = a, Y = b }, { X = c, Y = d }
end
function Matrix4(t) assert(#t == 16) for i = 1, 16 do assert(t[i] == t[i] and math.abs(t[i]) < 1e9, "bad matrix") end return t end
function ShapeMT:TransformOfShape(m)
	local r = Shape()
	for _, k in ipairs(self.c) do
		local o = {}
		for i = 1, #k, 2 do
			local x, y = k[i], k[i + 1]
			local w = x * m[4] + y * m[8] + m[16]
			o[i], o[i + 1] = (x * m[1] + y * m[5] + m[13]) / w, (x * m[2] + y * m[6] + m[14]) / w
		end
		r.c[#r.c + 1] = o
	end
	return r
end
function ShapeMT:OutlineOfShape(w) local r = Shape() r.c = self.c r.outline = w return r end
function ShapeMT:BooleanOfShape(box, op)
	assert(op == "SBO_Intersection")
	local a, b = box:Boundary()
	local r = Shape()
	for _, k in ipairs(self.c) do
		local p = k
		for _, e in ipairs({ { 1, a.X, 1 }, { 1, b.X, -1 }, { 2, a.Y, 1 }, { 2, b.Y, -1 } }) do
			local o = {}
			for i = 1, #p, 2 do
				local j = i == 1 and #p - 1 or i - 2
				local P, Q = { p[j], p[j + 1] }, { p[i], p[i + 1] }
				local dp, dq = (P[e[1]] - e[2]) * e[3], (Q[e[1]] - e[2]) * e[3]
				if (dp >= 0) ~= (dq >= 0) then local t = dp / (dp - dq) o[#o + 1] = P[1] + (Q[1] - P[1]) * t o[#o + 1] = P[2] + (Q[2] - P[2]) * t end
				if dq >= 0 then o[#o + 1] = Q[1] o[#o + 1] = Q[2] end
			end
			p = o
		end
		if #p >= 6 then r.c[#r.c + 1] = p end
	end
	return r
end
function TextStyleFont(f, s) return FONTS[f .. "|" .. (s or "")] and f .. "|" .. s or f end
function TextStyleFontMetrics(f)
	local F = FONTS[f] or { Scale = 1, asc = 0, desc = 0, g = { [0xFFFF] = { 0, {} } } }
	return {
		Scale = F.Scale, TextAscent = F.asc / 10 / F.Scale, TextDescent = F.desc / 10 / F.Scale,
		CharacterWidth = function(_, cp) local g = F.g[cp] or F.g[0xFFFF] return g[1] / 10 / F.Scale end,
		CharacterKerning = function() return 0 end,
		GetCharacterShape = function(_, cp) local g = F.g[cp] or F.g[0xFFFF] if #g[2] == 0 then return nil end local s = Shape() s.c = g[2] return s end,
	}
end
FontManager = { GetFontList = function() return { a = 1 } end }
function Text(v) return { Value = v } end
function Pixel(t) return t end
function FillStyle() return {} end
function ChannelStyle() return {} end
-- images only remember what was done to them
local steps, nimg
local ImgMT = {} ImgMT.__index = ImgMT
local dims
function Image(a) nimg = nimg + 1 dims[nimg] = { a.IMG_Width or Width, a.IMG_Height or Height } return setmetatable({ id = nimg }, ImgMT) end
function ImgMT:Fill() end
function ImageChannel(img)
	return { SetStyleFill = function() end, ShapeFill = function(s, sh) s.sh = sh end,
		PutToImage = function(s, mode, cs)
			steps[#steps + 1] = { op = "draw", dst = img.id, c = s.sh.c, outline = s.sh.outline or 0, col = { cs.Color.R, cs.Color.G, cs.Color.B, cs.Opacity or 1 }, sx = cs.SoftnessX or 0, sy = cs.SoftnessY or 0 }
		end }
end
function DVIPComputeNode(req, name, src, pname, psrc)
	local n = { inp = {}, out = nil }
	function n:GetParamBlock() local b = {} for t, id, c in psrc:gmatch("(%w+) (%w+)%[(%d+)%]") do b[id] = {} end return b end
	function n:SetParamBlock(b)
		n.p = {}
		for t, id, c in psrc:gmatch("(%w+) (%w+)%[(%d+)%]") do local l = {} for i = 0, c - 1 do l[#l + 1] = b[id][i] or error(id .. i) end n.p[#n.p + 1] = { t, l } end
	end
	function n:AddSampler() end
	function n:AddInput(_, i) n.inp[#n.inp + 1] = i.id end
	function n:AddOutput(_, i) n.out = i.id end
	function n:RunSession() steps[#steps + 1] = { op = name, src = n.inp, dst = n.out, p = n.p } return true end
	return n
end
CT_SourceTool, IMDP_128bitFloat, TEX_FILTER_MODE_LINEAR, TEX_ADDRESS_MODE_CLAMP, TEX_NORMALIZED_COORDS_TRUE = 1, 1, 1, 1, true
function FuRegisterClass() end
local chunk = assert(loadfile(dir .. "/src/SnapType.fuse"))
setfenv(chunk, getfenv(1)) chunk()
local controls, values = {}, {}
local tool = { Comp = { GetPrefs = function() return 24 end } }
function tool:AddInput(name, id, at)
	assert(not values[id], "duplicate " .. id)
	local d = at.INP_Default
	if at.LINKID_DataType == "Point" then d = { X = at.INP_DefaultX, Y = at.INP_DefaultY } end
	if at.LINKID_DataType == "Text" then d = at.INPS_DefaultText or "" end
	values[id] = d
	local items for _, x in ipairs(at) do items = items or {} items[#items + 1] = x.CCS_AddString end
	controls[#controls + 1] = { id = id, name = name, type = at.LINKID_DataType, control = at.INPID_InputControl, def = d, items = items, grp = at.IC_ControlGroup, lo = at.INP_MinScale, hi = at.INP_MaxScale }
	return { GetValue = function() if type(values[id]) == "table" then return values[id] end return { Value = values[id] } end }
end
function tool:BeginControlNest(name, id, open) controls[#controls + 1] = { nest = id, name = name, open = open } end
function tool:EndControlNest() controls[#controls + 1] = { nest = "end" } end
self = tool
Create(tool)
local base = {} for k, v in pairs(values) do base[k] = v end
local sentImage OutImage = { Set = function(_, _, img) sentImage = img.id end }
OUT:write(J({ controls = controls }), "\n")
if jobs == "controls" then OUT:close() return end
local list = dofile(jobs)
for _, job in ipairs(list) do
	-- a title is one text, or several on top of each other
	local layers = {}
	for i, set in ipairs(job.layers or { job.v or {} }) do
		layers[i] = {}
		for k, v in pairs(base) do layers[i][k] = v end
		for k, v in pairs(set) do assert(base[k] ~= nil, "no control " .. k) layers[i][k] = v end
		layers[i].ClipStart, layers[i].ClipEnd = 0, (job.len or 60) - 1
	end
	for _, t in ipairs(job.frames) do
		local made = {}
		for i, set in ipairs(layers) do
			for k, v in pairs(set) do values[k] = v end
			steps, nimg, dims = {}, 0, {}
			Width, Height, Scale, XAspect, YAspect = job.w or 640, job.h or 360, 1, 1, 1
			Process({ Time = t })
			made[i] = { steps = steps, dims = dims, out = sentImage }
		end
		OUT:write(J({ job = job.id, t = t, w = Width, h = Height, layers = made, fade = job.fade and job.fade > 0 and math.max(0, math.min(1, ((job.len or 60) - 1 - t) / (job.fade * 24))) or 1 }), "\n")
	end
end
OUT:close()
