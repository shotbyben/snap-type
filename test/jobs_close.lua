local function j(id, v, frames, x) local t = { id = id, len = 72, w = 960, h = 400, v = v, frames = frames or { 20, 24 } } v.OutAnim = v.OutAnim or 0 if x then t.w, t.h = x[1], x[2] end return t end
return {
	j("rough 0.5 (Heebo Black)", { StyledText = "41 ANIMATIONS", Font = "Heebo Black", Size = 0.17, Rough = 0.5, LetterSpace = -0.02 }),
	j("rough 1", { StyledText = "DRAG & DROP", Font = "Heebo Black", Size = 0.19, Rough = 1 }),
	j("rough 0.3 fine", { StyledText = "Paper text", Font = "Heebo Black", Size = 0.22, Rough = 0.3, RoughScale = 0.12, Grain = 0.5 }),
	j("rough + stroke fading", { StyledText = "Rough stroke", Font = "Heebo Black", Size = 0.18, Rough = 0.6, StrokeW = 0.35, ColorB = 0.1, InAnim = 1 }, { 9, 24 }),
	j("zoom blur", { StyledText = "BIG MOMENT", Size = 0.18, By = 3, InAnim = 35, InTime = 0.8 }, { 3, 6 }),
	j("ink bleed", { StyledText = "Ink Bleed", Size = 0.24, InAnim = 6, InTime = 1.4 }, { 10, 20 }),
	j("dissolve", { StyledText = "Dissolve", Size = 0.24, InAnim = 32, InTime = 1.4 }, { 10, 20 }),
	j("glitch", { StyledText = "Glitch", Size = 0.28, InAnim = 34, InTime = 1.4 }, { 14, 22 }),
	j("hacked", { StyledText = "Access granted", Size = 0.17, InAnim = 8, InTime = 1.4 }, { 12, 22 }),
	j("3d rotate + fold", { StyledText = "Turn over", Size = 0.24, InAnim = 4, InTime = 1.4 }, { 8, 16 }),
	j("bidi", { StyledText = "קניתי 3.5 BTC ב-20% (זול)", Font = "Heebo Black", Size = 0.11 }, { 30, 40 }),
	j("smear left", { StyledText = "Smear", Size = 0.28, InAnim = 22, From = 2, By = 0, InTime = 1.2 }, { 5, 11 }),
}
