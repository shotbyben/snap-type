"""Cars, motorbikes, running, gym, music and streetwear, then drawn, printed and cut-paper looks."""
from styles import S, layer, rgb
CREAM, INK = 'f4ead6', '16130f'
def styles(A):
    out = dict(OutAnim=A['Soft Fade'], OutTime=.35)
    cut = dict(OutAnim=A['None'])  # paper does not fade, it is simply gone
    late = dict(out, InAnim=A['Soft Fade'], InTime=.4, By=3)
    mono = ('Geist Mono', 'Medium')
    tech = ('Chakra Petch SemiBold', 'Regular')
    # texts that belong to a word filling the width grow with the width, not with TallBoost
    lock = dict(TallBoost=1)
    sport, hand = 'Sport and street', 'Hand made'
    return {
    'Fast and Slanted': S('A very wide yellow word that streaks in, with a slanted outline word sitting on its corner. For cycling, cars, motorbikes and match days.', [
        layer('Big word', 'BREAK', 'Archivo Expanded', 'Black', 'ffd21a', .16, out, FillW=.97, Tall=1.35, LetterSpace=-.05, InAnim=A['Speed Streak'], InTime=.6, MBlur=1, From=2, SlowSpread=.12),
        layer('Slanted word', 'AWAY', 'Archivo Expanded', 'Black', CREAM, .15, out, lock, KeepIn=1, OffX=.17, OffY=-.135, Angle=7, Slant=.25, FillOp=0, StrokeW=.18, ShOp=.6, ShSoft=.4, ShDist=.02, LetterSpace=0, InAnim=A['Speed Streak'], InTime=.5, Delay=.35, MBlur=1, From=3, **rgb('Stroke', CREAM)),
        layer('Top left', 'STAGE 04\n168 KM', *mono, CREAM, .021, late, Pin=1, Align=0, Delay=.8, LineSpace=1.1),
        layer('Top right', '///', 'Archivo Expanded', 'Black', 'ffd21a', .04, late, Pin=3, Align=2, Delay=.7),
        layer('Bottom line', 'NOBODY WAITS AT THE TOP', *mono, CREAM, .021, late, Pin=6, Align=0, KeepIn=1, Delay=.9)], 'photo:1077:.3', 45, sport),
    'Off the Edge': S('One huge red serif word that runs off both sides of the picture, with a small handwritten note. For cars, road trips and fashion.', [
        layer('Big word', 'Sunday', 'Tinos', 'Bold', 'ee3315', .3, out, FillW=1.16, Tall=1.3, LetterSpace=-.075, Center=(.5, .7), InAnim=A['Behind a Line'], InTime=1.1, Ease=.5, SlowZoom=.12),
        layer('Handwritten note', 'no rush, the long way', 'Covered By Your Grace', 'Regular', CREAM, .1, out, lock, KeepIn=1, Center=(.5, .7), OffX=.02, OffY=-.265, Angle=5, InAnim=A['Written'], InTime=.9, Delay=.6, ShOp=.5, ShSoft=.6, ShDist=.02),
        layer('Bottom left', 'COAST ROAD\nKM 0 TO 212', 'Instrument Sans', 'SemiBold', CREAM, .021, late, Pin=6, Align=0, Delay=.95, LineSpace=1.1),
        layer('Bottom right', '1967', 'Tinos', 'Bold', CREAM, .05, late, Pin=8, Align=2, Delay=1.05, LetterSpace=-.04)], 'photo:314', 50, sport),
    'Trail Map': S('An outdoor poster: map lines, a wide technical title, coordinates and a barcode. For hiking, climbing, vans and gear.', [
        layer('Map lines', '', None, None, 'ff7a3d', .1, out, Marks=17, MarkW=.14, MarkSize=.6, Center=(.6, .62), InAnim=A['Soft Fade'], InTime=1.6, Ease=.3),
        layer('Big word', 'RIDGE', 'Syne', 'ExtraBold', CREAM, .13, out, FillW=.9, Tall=2.1, LetterSpace=-.03, InAnim=A['Thin to Wide'], InTime=.9, Ease=.4),
        layer('Orange tag', 'ROUTE 7 / DAY TWO', *tech, INK, .052, out, lock, KeepIn=1, OffX=.17, OffY=.135, Strip=3, StripShape=0, StripTear=0, StripTilt=0, StripTex=.1, StripShade=0, StripPad=.35, InAnim=A['Soft Fade'], InTime=.3, Delay=.7, **rgb('Paper', 'ff5a1f'), **rgb('PaperB', 'ff5a1f')),
        layer('Place', '30.61° N  34.80° E\nELEV. 1 037 M', *tech, CREAM, .023, late, Pin=1, Align=0, Delay=.8, LineSpace=1.1),
        layer('Barcode', 'RIDGE07', 'Libre Barcode 39 Text', 'Regular', CREAM, .07, out, Pin=8, Align=2, InAnim=A['Curtain'], InTime=.6, Delay=.8),
        layer('Bottom left', 'WATER 3 L\nSHADE NONE', *tech, CREAM, .023, late, Pin=6, Align=0, Delay=.95, LineSpace=1.1)], 'photo:1016:.45', 50, sport),
    'Run Stats': S('A route draws itself while the distance counts up, with time and pace under it. For running, cycling and training days.', [
        layer('Route', '', None, None, 'ff4a1c', .1, out, Marks=15, MarkW=.6, MarkSize=.32, Seed=4, Center=(.68, .62), InAnim=A['Soft Fade'], InTime=1.5, Ease=.4),
        layer('Distance', '21.1', 'Sofia Sans Extra Condensed', 'Black', CREAM, .36, out, KeepIn=1, Align=0, Pin=6, Margin=.06, OffY=.04, LetterSpace=-.03, Count=1, CountTime=1.4, InAnim=A['Behind a Line'], InTime=.7, Ease=.3, By=3),
        layer('Numbers', 'TIME 1:44:09    PACE 4:56    CLIMB 312 M', *tech, CREAM, .024, late, Pin=6, Align=0, Delay=.9, KeepIn=1),
        layer('Title', 'before anyone\nwoke up', 'Instrument Serif', 'Italic', CREAM, .06, out, Pin=1, Align=0, LineSpace=.85, InAnim=A['Behind a Line'], InTime=.8, Delay=.5, By=2, Ease=.4),
        layer('Unit', 'KM', *tech, 'ff4a1c', .05, late, Pin=8, Align=2, Delay=.8)], 'photo:770:.3', 50, sport),
    'Four Letter Block': S('Four fat letters stacked two by two in a frame, in worn ink like the back of a T-shirt. For clothing, skate and music.', [
        layer('Four letters', 'SL\nOW', 'Gasoek One', 'Regular', CREAM, .23, out, Center=(.5, .36), LineSpace=.8, LetterSpace=-.02, Fit=2, Frame=1, FrameW=.18, FramePad=.12, Wear=.28, WearScale=.25, InAnim=A['Stamp'], InTime=.45, By=3, Look=2, SlowZoom=.1, **rgb('Stroke', CREAM)),
        layer('Handwritten', 'wear it out', 'Rock Salt', 'Regular', 'ffb52e', .075, out, Center=(.5, .36), OffX=.05, OffY=-.155, Angle=8, InAnim=A['Written'], InTime=.8, Delay=.5),
        layer('Bottom line', 'HEAVY COTTON\nPRINTED BY HAND', *mono, CREAM, .02, late, Pin=6, Align=0, LineSpace=1.1, Delay=.8)], 'photo:669:.15', 45, sport),
    'Pink Brush': S('Pink brush lettering painted over a peach circle on a yellow sheet. For openings, quotes and anything loud and happy.', [
        layer('Top note', 'rule no. 1', 'Nanum Pen', 'Regular', INK, .055, out, cut, Pin=1, Align=0, InAnim=A['None'], Strip=3, StripShape=11, StripTear=0, StripTilt=0, StripShade=0, StripTex=.12, StripTime=.35, **rgb('Paper', 'ffce1f'), **rgb('PaperB', 'ffce1f')),
        layer('Circle', '', None, None, 'ff8a3c', .1, out, cut, Marks=8, MarkSize=.4, Center=(.56, .56), InAnim=A['Soft Fade'], InTime=.8, Delay=.15, Look=2),
        layer('Brush words', 'eat\nthe\npeach', 'Knewave', 'Regular', 'e8156c', .25, out, cut, KeepIn=1, Angle=7, LineSpace=.66, InAnim=A['Written'], InTime=1.2, Delay=.2, Look=2, Rough=.15),
        layer('Small note', '(the rest can wait)', 'Nanum Pen', 'Regular', INK, .055, late, cut, Pin=8, Align=2, Delay=1.1)], 'photo:645', 50, hand),
    'Seventies Sun': S('Fat rounded seventies letters in front of a sun made of rings. For summer, surf, music and food.', [
        layer('Outer ring', '', None, None, 'b8331a', .1, out, Marks=8, MarkSize=.46, OffY=.03, InAnim=A['Soft Fade'], InTime=.9, Ease=.4),
        layer('Middle ring', '', None, None, 'ea6a1e', .1, out, Marks=8, MarkSize=.36, OffY=.03, InAnim=A['Soft Fade'], InTime=.9, Ease=.4, Delay=.12),
        layer('Sun', '', None, None, 'f6b32c', .1, out, Marks=8, MarkSize=.26, OffY=.03, InAnim=A['Soft Fade'], InTime=.9, Ease=.4, Delay=.24),
        layer('Big words', 'Good\nHeat', 'Chango', 'Regular', CREAM, .19, out, KeepIn=1, LineSpace=.7, LetterSpace=-.05, Depth=.22, DepthAngle=-70, InAnim=A['Behind a Line'], InTime=1, Delay=.2, Ease=.3, SlowZoom=.12, **rgb('Dep', '5a1a10')),
        layer('Small line', 'ALL SUMMER LONG', 'Caprasimo', 'Regular', CREAM, .036, late, KeepIn=1, Pin=7, LetterSpace=.1, Delay=.9)], 'photo:645:.2', 50, hand),
    'Cut Paper Words': S('Words cut out of torn paper and laid down one after another. For diaries, crafts, fashion and funny stories.', [
        layer('Paper words', 'we *said*\none\n~coffee~', 'Abril Fatface', 'Regular', INK, .125, out, cut, KeepIn=1, LineSpace=1.02, WordSpace=.2, Strip=2, StripShape=0, StripTear=.6, StripTilt=.7, StripTex=.7, StripShade=.6, StripPad=.2, Look=2, By=1, InAnim=A['Stamp'], InTime=1.2, Stagger=1, AccFont='Shrikhand', AccStyle='Regular', AccSize=1.2, SmallFont='Special Elite', SmallStyle='Regular', SmallSize=.9, **rgb('Acc', 'd8230f'), **rgb('Paper', 'f2e8d2'), **rgb('PaperB', 'f0b429')),
        layer('Pen note', 'three hours ago', 'Nanum Pen', 'Regular', CREAM, .08, out, cut, OffX=.05, OffY=-.23, Angle=5, InAnim=A['Written'], InTime=.7, Delay=.9)], 'photo:604:.2', 50, hand),
    'Two Color Print': S('A big word pressed in two inks that do not quite line up, like a hand-carved gig poster. For music, markets and events.', [
        layer('Big word', 'מדבר', 'Noto Serif Hebrew ExtraCondensed', 'Black', 'c8321b', .34, out, KeepIn=1, Tall=1.3, Center=(.5, .62), Misprint=.16, MisAngle=-40, Wear=.32, WearScale=.3, Rough=.2, RoughSpeed=0, Look=2, By=0, InAnim=A['Stamp'], InTime=.7, **rgb('Mis', 'f0b429')),
        layer('Second line', 'לילה אחד של גיטרות', 'Suez One', 'Regular', INK, .05, out, KeepIn=1, Center=(.5, .62), OffY=-.19, Wear=.2, Look=2, InAnim=A['Stamp'], By=1, InTime=.6, Delay=.6),
        layer('Date', '14.08', 'Suez One', 'Regular', 'c8321b', .08, late, Pin=1, Align=0, Wear=.2, Delay=.9),
        layer('Place', 'שערים\n20:30', 'Suez One', 'Regular', INK, .032, late, Pin=3, Align=2, LineSpace=1, Delay=1)], 'photo:334', 50, hand),
    }
