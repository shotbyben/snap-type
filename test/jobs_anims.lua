local names = { "Fade", "Slide", "Typewriter", "3D Rotate", "Scale", "Ink Bleed", "Flicker", "Hacked", "Blur", "Grow Rotate", "Tracking", "Skew", "Bounce", "Wave", "Elastic", "Swing", "Fold", "Spin", "Squeeze", "Jitter", "Converge", "Smear", "Snap", "Roll", "Outline", "Wipe", "Ghost", "Cascade", "Fly In", "Orbit", "Scatter", "Dissolve", "Ripple", "Glitch", "Zoom Blur", "Baseline", "Zigzag", "Squash", "Blinds", "Unstack" }
local jobs = {}
for i, n in ipairs(names) do jobs[i] = { id = n, len = 72, w = 480, h = 200, v = { InAnim = i, OutAnim = 0, InTime = 1.2, StyledText = "Your Text", Size = 0.26 }, frames = { 3, 7, 11, 15, 19, 24, 32 } } end
return jobs
