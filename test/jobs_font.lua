local function j(id, v) v.OutAnim = 0 return { id = id, len = 72, w = 960, h = 240, v = v, frames = { 12, 40 } } end
return {
	j("helvetica with hebrew letters", { StyledText = "שלום Snap", Size = 0.16 }),
	j("missing font", { StyledText = "No such font", Font = "Nope", Size = 0.14 }),
	j("heebo", { StyledText = "שלום Snap", Font = "Heebo Black", Size = 0.16 }),
}
