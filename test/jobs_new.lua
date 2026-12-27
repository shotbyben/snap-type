-- key words, captions, numbers, strips on key words and depth, together with every kind of animation
local r = {}
local texts = { "*BIG* ~day~ +4.2% $1,250", "היום *24 שעות*\n~רק~ -3.5%", "*one\ntwo* three", "**", "*a", "", "~~*x*~", "1,000,000.50", "*שלום* world *12*" }
for a = 0, 42 do
	r[#r + 1] = { id = "new " .. a, len = 48, w = 320, h = a % 2 == 0 and 180 or 400, frames = { 0, 3, 11, 25, 42, 47 }, v = { StyledText = texts[a % #texts + 1], Font = "Suez One", AccFont = a % 3 == 0 and "Anton" or "", AccStyle = a % 3 == 0 and "Regular" or "",
		InAnim = a, OutAnim = a, By = a % 4, CapMode = a % 6, PageWords = a % 4, CapPop = 0.1, Count = a % 3, CountTime = 0.8, Signs = a % 2, Strip = a % 6, StripShape = a % 11, Mixed = a % 3, SmallTint = a % 2, SmallFont = a % 4 == 0 and "Gveret Levin" or "", SmallStyle = a % 4 == 0 and "Regular" or "", Align = a % 4, StripCut = a % 7 == 0 and 1 or 0, StripDelay = 0.2, StripTime = 0.4,
		Depth = a % 4 == 1 and 0.4 or 0, Ticker = a % 11 == 5 and 1 or 0, KeepIn = a % 2, SlowZoom = 0.5, SlowSpread = 0.5, Fit = a % 3, TallBoost = 2, WordTimes = a % 6 == 0 and "0, 0.4 0.9" or "" } }
end
return r
