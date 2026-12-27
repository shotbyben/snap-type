"""Travel and film: surf magazines, road trips, small hotels, film openings."""
from styles import S, layer, rgb
CREAM = 'f4ead6'
def styles(A):
    G = 'Travel and film'
    out = dict(OutAnim=A['Soft Fade'], OutTime=.4)
    calm = dict(out, InAnim=A['Soft Fade'], InTime=.6, KeepIn=1, By=2, Stagger=.3)
    rise = dict(OutAnim=A['Behind a Line'], To=1, OutTime=.4, InAnim=A['Behind a Line'], From=1, Ease=.5)
    pen = dict(out, InAnim=A['Written'], By=0, Stagger=.9, Ease=.2)
    mono = dict(LetterSpace=.04, LineSpace=1.15)
    shade = dict(ShOp=.7, ShSoft=.6, ShDist=.02)
    hand = dict(pen, StrokeW=.03, KeepIn=1, **rgb('Stroke', 'ffffff'))
    return {
    'Bottom Edge': S('Giant block letters standing on the bottom edge of the picture, with a small magazine column on top. For surf, travel and sport videos.', [
        layer('Big word', 'SWELL', 'Gasoek One', 'Regular', CREAM, .2, rise, FillW=.98, Tall=1.55, Pin=7, Margin=0, LetterSpace=.01, InTime=1.1, Stagger=.45, SlowZoom=.12),
        layer('Issue', 'Issue 09\nThe winter\nwater number', 'Instrument Sans', 'SemiBold', CREAM, .028, calm, Pin=1, Align=0, Delay=.75, LineSpace=1),
        layer('Details', 'NW 14 KT\n2.8 M AT 13 S\n06:41', 'Geist Mono', 'Medium', CREAM, .022, calm, mono, shade, Pin=3, Align=2, Delay=.9),
        ], 'photo:846:.15', 50, G),
    'Half Sun': S('Chunky seventies letters sitting on the horizon in front of a rising half sun. For beach days, summer trips and sunsets.', [
        layer('Sun', '', None, 'Regular', 'f0562a', .1, out, Marks=19, MarkSize=.38, InTime=1.2, Ease=.5, OffY=.0),
        layer('Big word', 'Late June', 'Caprasimo', 'Regular', CREAM, .16, rise, FillW=.94, LetterSpace=-.03, InTime=1, Delay=.25, Stagger=.4),
        layer('Small line', 'Four friends, one van, no plan', 'Caprasimo', 'Regular', CREAM, .026, calm, OffY=-.125, Delay=1),
        ], 'photo:973', 50, G),
    'Script Over Day': S('A tall elegant day name with big flowing handwriting across it. For weekend films, weddings away and slow travel diaries.', [
        layer('Big word', 'SUNDAY', 'Abril Fatface', 'Regular', CREAM, .16, rise, FillW=.94, Tall=1.8, LetterSpace=-.04, InTime=1.1, Stagger=.5),
        layer('Script', 'Slowly', 'Luxurious Script', 'Regular', 'ff4d1c', .34, pen, KeepIn=1, OffX=-.005, OffY=-.035, InTime=1, Delay=.55),
        layer('Small line', 'Coffee at nine, the boat at noon', 'Instrument Serif', 'Italic', CREAM, .042, calm, shade, Pin=7, Delay=1.1),
        ], 'photo:323:.15', 50, G),
    'Ochre Masthead': S('A lowercase magazine name across the top in warm yellow, with small columns at the bottom. For road trips and travel series.', [
        layer('Big word', 'nowhere', 'Hanken Grotesk', 'ExtraBold', 'f5ae1b', .2, rise, FillW=.98, Pin=2, Margin=.025, LetterSpace=-.075, From=0, To=0, InTime=1, Stagger=.35, SlowZoom=.1),
        layer('Left column', 'No. 31\nThe long\nway round', 'Hanken Grotesk', 'ExtraBold', 'f5ae1b', .042, calm, Pin=6, Align=0, LineSpace=.92, LetterSpace=-.03, Delay=.65),
        layer('Right column', '1,204 km of road,\nthree flat tyres and\nthe best soup of my life', 'Instrument Sans', 'SemiBold', CREAM, .02, calm, Pin=8, Align=0, LineSpace=1.1, Delay=.9),
        ], 'photo:563:.25', 50, G),
    'Quiet Opening': S('A wide calm title that comes into focus slowly like the first shot of a film, with small credits. For short films, trailers and emotional stories.', [
        layer('Title', 'הקיץ האחרון', 'Bellefair', 'Regular', CREAM, .11, out, KeepIn=1, InAnim=A['Into Focus'], InTime=1.6, Stagger=.45, Order=2, OrderOut=2, LetterSpace=.16, SlowSpread=.2),
        layer('Top line', 'סרט של נועה ברק', 'Bellefair', 'Regular', CREAM, .028, calm, LetterSpace=.08, OffY=.09, Delay=.9),
        layer('Credits', 'צילום  איתי לב\nעריכה  מאיה שגיא\nמוזיקה  דן אור', 'Bellefair', 'Regular', CREAM, .024, calm, Pin=7, LetterSpace=.05, LineSpace=1.15, Delay=1.1),
        ], 'photo:477:.3', 56, G),
    'Route Counter': S('A huge distance that counts up while the route draws itself on the picture. For hikes, road trips, runs and cycling.', [
        layer('Route', '', None, 'Regular', 'ff5a2c', .1, out, Marks=15, MarkSize=.34, MarkW=.6, StrokeW=.2, **rgb('Stroke', 'ff5a2c'), Center=(.66, .53), InTime=1.5, Ease=.3, Seed=4),
        layer('Distance', '214', 'Six Caps', 'Regular', CREAM, .5, out, InAnim=A['Soft Fade'], By=3, InTime=.3, Count=1, CountTime=1.4, Pin=6, Margin=.05, Align=0, KeepIn=1),
        layer('Unit', 'KM ON FOOT\n9 DAYS, 2 BLISTERS', 'Geist Mono', 'Medium', CREAM, .021, calm, mono, Pin=6, Align=0, Margin=.055, OffY=.285, Delay=.9),
        layer('Place', 'Harrow Pass', 'Instrument Serif', 'Italic', CREAM, .075, calm, shade, Pin=1, Align=0, Delay=.4),
        layer('Coordinates', '57.50° N\n6.27° W', 'Geist Mono', 'Medium', CREAM, .021, calm, shade, mono, Pin=3, Align=2, Delay=.6),
        ], 'photo:1018:.3', 50, G),
    'Loose Handwriting': S('Handwritten words scattered over the whole picture, written one after the other. For diaries, memories and love letters to a place.', [
        layer('Word 1', 'we', 'Reenie Beanie', 'Regular', 'ffffff', .22, hand, Center=(.2, .84), InTime=.35),
        layer('Word 2', 'never', 'Reenie Beanie', 'Regular', 'ffffff', .26, hand, Pin=5, Margin=.08, OffY=.085, Angle=5, InTime=.5, Delay=.25),
        layer('Word 3', 'got', 'Reenie Beanie', 'Regular', 'ffffff', .2, hand, Center=(.22, .44), Angle=-6, InTime=.35, Delay=.65),
        layer('Word 4', 'home', 'Reenie Beanie', 'Regular', 'ffc94d', .33, hand, rgb('Stroke', 'ffc94d'), Pin=8, Align=2, Margin=.05, InTime=.5, Delay=.95),
        layer('Small line', 'The last week of August,\nwith salt still in our hair', 'Instrument Serif', 'Italic', 'ffffff', .032, calm, Pin=3, Align=2, Delay=1.2),
        ], 'photo:154:.3', 50, G),
    'Small Hotel': S('A tall fine name like the sign of a small seaside hotel, with one handwritten word and centered small capitals. For hotels, villas, restaurants and weddings.', [
        layer('Name', 'MORELLA', 'Viaoda Libre', 'Regular', '1b2d45', .16, rise, KeepIn=1, Tall=1.35, LetterSpace=-.02, InTime=1.2, Stagger=.5, Order=2, OffY=.04, SlowZoom=.12),
        layer('Script', 'Hotel', 'Imperial Script', 'Regular', 'd63a17', .17, pen, OffX=-.1, OffY=.128, Delay=.6, InTime=.8),
        layer('Lines below', 'ELEVEN ROOMS ABOVE THE SEA\nOPEN APRIL TO OCTOBER', 'Marcellus', 'Regular', '1b2d45', .022, calm, LetterSpace=.14, LineSpace=1.35, OffY=-.075, Delay=1),
        layer('Room', 'No. 11', 'Viaoda Libre', 'Regular', '1b2d45', .04, calm, Marks=10, MarkW=.16, OffY=-.165, Delay=1.1),
        ], 'photo:947', 50, G),
    }
