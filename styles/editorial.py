"""Clients and brands: fashion, coffee, restaurants, studios, weddings, product launches."""
from styles import S, layer, rgb
G = 'Clients and brands'
def styles(A):
    out = dict(OutAnim=A['Soft Fade'], OutTime=.35, By=3)
    hero = dict(OutAnim=A['Soft Fade'], OutTime=.35, Stagger=.25)
    mono = dict(out, InAnim=A['Soft Fade'], InTime=.5, LetterSpace=.04, LineSpace=1.25, KeepIn=1)
    rise = dict(hero, InAnim=A['Behind a Line'], From=1)
    pen = dict(hero, InAnim=A['Written'], By=0)
    sans = ('Instrument Sans', 'SemiBold')
    return {
    'Script Over Serif': S('A huge flowing handwriting line laid over a heavy black magazine word. For fashion, beauty and lifestyle clients.', [
        layer('Big word', 'MUSE', 'Bodoni Moda', 'Black', '14110f', .16, rise, FillW=1.02, Tall=1.35, LetterSpace=-.05, InTime=.9, Ease=.5, Pin=7, Margin=.05, SlowZoom=.1),
        layer('Script', 'Modern', 'Monsieur La Doulaise', 'Regular', 'ff3d1f', .19, pen, rgb('Stroke', 'ff3d1f'), StrokeW=.06, FillW=1.0, InTime=1.0, Delay=.45, Pin=7, Margin=.05),
        layer('Top left', 'ISSUE 07', *sans, '14110f', .019, mono, Pin=1, Align=0, Delay=.9),
        layer('Top right', 'THE LINEN\nEDIT', *sans, '14110f', .019, mono, Pin=3, Align=2, Delay=1.0),
        ], 'photo:64', 50, G),
    'Bold Meets Light': S('One word that changes from thin letters to thick slanted ones halfway through. For weddings, couples and love stories.', [
        layer('Big word', 'for*ever*', 'Instrument Serif', 'Regular', 'f4ead6', .2, hero, rgb('Acc', 'f4ead6'), FillW=.94, AccFont='Bodoni Moda', AccStyle='Black Italic', AccSize=.92, LetterSpace=-.045, InAnim=A['Into Focus'], InTime=1.1, Ease=.4, Pin=2, Margin=.09, SlowSpread=.1),
        layer('Names', 'Lena\n& Oren', 'Instrument Serif', 'Italic', 'f4ead6', .05, pen, By=2, LineSpace=.85, LetterSpace=-.02, Pin=6, Align=0, InTime=.8, Delay=.6),
        layer('Date and place', '14.06\nVILLA\nOLEA', *sans, 'f4ead6', .019, mono, Pin=8, Align=2, Delay=1),
        ], 'photo:1083:.15', 50, G),
    'Red Serif, Hand Note': S('Tight red newspaper letters with a small handwritten remark beside them. For restaurants, chefs and food videos.', [
        layer('Big words', 'Still\nwarm', 'Tinos', 'Bold', 'e8200f', .25, rise, By=2, LetterSpace=-.085, LineSpace=.66, Align=3, InTime=.8, Ease=.4, KeepIn=1, SlowZoom=.12),
        layer('Hand note', 'last pour\nat 2 am', 'Reenie Beanie', 'Regular', '14110f', .062, pen, rgb('Stroke', '14110f'), By=2, LineSpace=.75, Align=0, StrokeW=.05, OffX=.055, OffY=.085, Angle=7, InTime=.9, Delay=.6),
        layer('Bottom left', 'TABLE 09', *sans, '14110f', .019, mono, Pin=6, Align=0, Delay=1),
        layer('Bottom right', 'THU TO SAT', *sans, '14110f', .019, mono, Pin=8, Align=2, Delay=1.1),
        ], 'photo:326', 50, G),
    'Orange Block': S('One very heavy orange word across the picture with small columns of facts under it. For coffee, food and shop videos.', [
        layer('Big word', 'ROAST', 'Gasoek One', 'Regular', 'ff5a1f', .2, hero, FillW=1.0, Tall=1.35, LetterSpace=-.03, InAnim=A['Push'], InTime=.7, Ease=.3, MBlur=1, Wear=.12, Pin=2, Margin=.05, SlowZoom=.08),
        layer('Column 1', 'ORIGIN\nHuila,\n1,850 m', *sans, 'f4ead6', .02, mono, Pin=6, Align=0, Delay=.7),
        layer('Column 2', 'DROPS\nFriday,\n6 am', *sans, 'f4ead6', .02, mono, Pin=7, Align=0, Delay=.8),
        layer('Column 3', '250 G\n$18', *sans, 'f4ead6', .02, mono, Pin=8, Align=2, Delay=.9),
        ], 'photo:431:.2', 50, G),
    'Label on Tall Word': S('A very tall narrow word with a colored label stuck across it. Works in Hebrew and English, for shop openings, collections and street style.', [
        layer('Big word', 'חדש', 'Noto Sans Hebrew ExtraCondensed', 'Black', 'f4ead6', .47, rise, Tall=1.9, LetterSpace=-.03, InTime=.8, Ease=.4, KeepIn=1, SlowZoom=.1),
        layer('Label', 'קולקציית חורף', 'Noto Sans Hebrew ExtraCondensed', 'Black', '14110f', .1, out, rgb('Paper', 'ffc21a'), Strip=3, StripTear=0, StripTilt=0, StripTex=.2, StripShade=.2, StripPad=.3, Angle=-6, OffY=-.03, Delay=.6, InAnim=A['None'], KeepIn=1),
        layer('Bottom left', 'נפתח ביום חמישי', 'Noto Sans Hebrew ExtraCondensed', 'Black', 'f4ead6', .026, mono, Pin=6, Align=0, Delay=1),
        layer('Bottom right', '48 פריטים', 'Noto Sans Hebrew ExtraCondensed', 'Black', 'f4ead6', .026, mono, Pin=8, Align=2, Delay=1.1),
        ], 'photo:669:.3', 50, G),
    'Color Sheet': S('A colored sheet covers the picture and your video shows only inside the fat letters. For product launches and reveals.', [
        layer('Big word', 'RI\nPE', 'Chango', 'Regular', 'ffffff', .42, hero, rgb('Paper', 'f4dfd0'), FillW=.88, Fit=2, LineSpace=.75, LetterSpace=-.05, Strip=3, StripShape=11, StripCut=1, StripTex=.1, StripTear=0, StripShade=0, StripTilt=0, StripTime=.6, InAnim=A['Grow'], InTime=.8, SlowZoom=.2),
        layer('Top left', 'Batch no. 3', 'Instrument Serif', 'Italic', 'd4152c', .046, mono, LetterSpace=0, Pin=1, Align=0, Delay=.8),
        layer('Bottom left', 'COLD PRESSED\nNOTHING ADDED', *sans, 'd4152c', .019, mono, Pin=6, Align=0, Delay=.9),
        layer('Bottom right', 'OUT\n21 JUNE', *sans, 'd4152c', .019, mono, Pin=8, Align=2, Delay=1),
        ], 'photo:1080', 50, G),
    'Lime Capitals': S('Curly storybook capitals in bright lime with tiny columns of text. For flowers, music, events and artists.', [
        layer('Big word', 'BLOOM', 'Elsie Swash Caps Black', 'Regular', 'd6ff3d', .2, rise, FillW=1.0, Tall=1.7, LetterSpace=-.03, InTime=.9, Ease=.5, SlowZoom=.1),
        layer('Top left', 'Night\nflower\nmarket', *sans, 'd6ff3d', .026, mono, Pin=1, Align=0, LetterSpace=-.02, LineSpace=1, Delay=.8),
        layer('Bottom left', 'Doors 19:00', *sans, 'd6ff3d', .02, mono, Pin=6, Align=0, LetterSpace=0, Delay=.9),
        layer('Bottom right', 'Last stem 23:30', *sans, 'd6ff3d', .02, mono, Pin=8, Align=2, LetterSpace=0, Delay=1),
        ], 'photo:696:.25', 50, G),
    'Price Card': S('The old price is crossed out and a bright card drops over it while the number counts down. For offers, menus and shop ads that need to sell.', [
        layer('Old price', '$58', 'Abril Fatface', 'Regular', '14110f', .11, out, rgb('Paper', 'f4ead6'), Strip=3, StripTear=0, StripTilt=0, StripTex=.2, StripShade=.4, StripPad=.35, StripTime=.3, OffX=.13, OffY=.13, Angle=9, InAnim=A['None']),
        layer('Crossed out price', '$58', 'Abril Fatface', 'Regular', '14110f', .11, out, rgb('Paper', 'e8371c'), FillOp=0, Strip=3, StripShape=4, StripTime=.3, StripTilt=.3, OffX=.13, OffY=.13, Angle=9, Delay=.7, InAnim=A['None']),
        layer('New price', '$29', 'Abril Fatface', 'Regular', '14110f', .3, out, rgb('Paper', 'ffc21a'), KeepIn=1, LetterSpace=-.04, Strip=3, StripTear=0, StripTilt=0, StripTex=.2, StripShade=.4, StripPad=.16, StripTime=.35, Count=1, CountFrom=58, CountTime=1.1, InAnim=A['Soft Fade'], InTime=.25, Delay=.15, Angle=-3, OffY=-.02, SlowZoom=.1),
        layer('What it is', 'Dinner for two', 'Shrikhand', 'Regular', 'f4ead6', .058, out, rgb('Paper', 'e8371c'), Strip=3, StripTear=0, StripTilt=0, StripTex=.2, StripShade=.3, StripPad=.35, OffX=-.02, OffY=-.128, Angle=3, Delay=.8, InAnim=A['None'], KeepIn=1),
        layer('Bottom', 'THIS WEEK ONLY', *sans, 'f4ead6', .022, mono, Pin=7, Delay=1.1),
        ], 'photo:292:.4', 50, G),
    }
