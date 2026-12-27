-- every animation together with the poster, paper and print controls, plus awkward texts
local r = {}
for a = 1, 42 do
	r[#r + 1] = { id = "mix " .. a, len = 48, w = 320, h = 180, frames = { 0, 2, 9, 24, 41, 47 }, v = { StyledText = a % 2 == 0 and "Big day,\nהיום 24" or "GO", Font = "Suez One",
		InAnim = a, OutAnim = a, By = a % 4, Fit = a % 3, Strip = a % 4, Rows = a % 3, Stretch = (a % 5) * 0.25, Slant = 0.2, Angle = a % 20, Frame = a % 3, Wear = 0.4, Misprint = 0.2, StripBoil = 5, Curve = a % 7 == 0 and 0.5 or 0, WAmount = a % 6 == 0 and 0.2 or 0 } }
end
for i, s in ipairs({ " ", "A", "A\n\nB", "\nA", "a  b ", "!!!" }) do
	for fit = 0, 2 do r[#r + 1] = { id = "text " .. i .. " " .. fit, len = 2, w = 320, h = 180, frames = { 0, 1 }, v = { StyledText = s, Fit = fit, Strip = 1 + fit, Rows = 1, Stretch = 1, Frame = 1, InAnim = 41, OutAnim = 41 } } end
end
return r
