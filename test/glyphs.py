"""Dumps font outlines for the test bench, in the same units Fusion's font metrics use."""
import os, sys
from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.basePen import BasePen
FONTS = [('GveretLevin-Regular.ttf', 'Gveret Levin', 0), ('Karantina-Bold.ttf', 'Karantina', 0), ('SuezOne-Regular.ttf', 'Suez One', 0), ('Anton-Regular.ttf', 'Anton', 0),
    ('InterTight.ttf', 'Inter Tight|Medium', 500), ('InterTight.ttf', 'Inter Tight|Bold', 700), ('InterTight.ttf', 'Inter Tight|Black', 900), ('Montserrat.ttf', 'Montserrat|Medium', 500), ('Montserrat.ttf', 'Montserrat|Black', 900),
    ('Playfair-Italic.ttf', 'Playfair Display|Bold Italic', 700), ('FrankRuhl.ttf', 'Frank Ruhl Libre|Bold', 700), ('JetBrainsMono.ttf', 'JetBrains Mono|Bold', 700), ('Rubik.ttf', 'Rubik|Bold', 700), ('Rubik.ttf', 'Rubik|Black', 900)]
class Flat(BasePen):
    def __init__(s, gs): super().__init__(gs); s.c = []
    def _moveTo(s, p): s.c.append([p])
    def _lineTo(s, p): s.c[-1].append(p)
    def _curveToOne(s, a, b, c):
        p = s._getCurrentPoint()
        for i in range(1, 9):
            t = i / 8; u = 1 - t
            s.c[-1].append(tuple(u**3*p[k] + 3*u*u*t*a[k] + 3*u*t*t*b[k] + t**3*c[k] for k in (0, 1)))
    def _qCurveToOne(s, a, c):
        p = s._getCurrentPoint()
        for i in range(1, 6):
            t = i / 5; u = 1 - t
            s.c[-1].append(tuple(u*u*p[k] + 2*u*t*a[k] + t*t*c[k] for k in (0, 1)))
def dump(font, name, out):
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
    asc, desc = font['hhea'].ascent / upm * 1000, -font['hhea'].descent / upm * 1000
    scale = 1.25 * (asc + desc)
    out.write('FONTS[%r]={Scale=%f,asc=%f,desc=%f,g={\n' % (name, scale, asc, desc))
    for cp in list(range(32, 127)) + list(range(0x5D0, 0x5EB)) + [0x2019, 0x20AA, 0x201C, 0x201D, 0xB0, 0x2014]:
        if cp not in cmap: continue
        pen = Flat(gs); gs[cmap[cp]].draw(pen); k = 1000 / upm; adv = gs[cmap[cp]].width * k
        cs = ','.join('{' + ','.join('%.1f,%.1f' % (x * k - adv / 2, y * k) for x, y in c) + '}' for c in pen.c if len(c) > 2)
        out.write('[%d]={%.2f,{%s}},\n' % (cp, adv, cs))
    pen = Flat(gs); gs['.notdef'].draw(pen); k = 1000 / upm; adv = gs['.notdef'].width * k
    out.write('[65535]={%.2f,{%s}},\n' % (adv, ','.join('{' + ','.join('%.1f,%.1f' % (x * k - adv / 2, y * k) for x, y in c) + '}' for c in pen.c if len(c) > 2)))
    out.write('}}\n')
with open(sys.argv[1], 'w') as out:
    out.write('FONTS={}\n')
    fonts = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
    def heebo(w):
        from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
        return instantiateVariableFont(TTFont(fonts + '/Heebo.ttf'), {'wght': w}, overlap=OverlapMode.REMOVE)
    if os.path.exists('/System/Library/Fonts/HelveticaNeue.ttc'):
        for f in TTCollection('/System/Library/Fonts/HelveticaNeue.ttc').fonts:
            if f['name'].getDebugName(4) == 'Helvetica Neue Bold': dump(f, 'Helvetica Neue', out)
        for f in TTCollection('/System/Library/Fonts/ArialHB.ttc').fonts:
            if f['name'].getDebugName(4) == 'Arial Hebrew Bold': dump(f, 'Arial Hebrew', out)
    else:  # away from the Mac: Heebo stands in for the system fonts
        dump(heebo(700), 'Helvetica Neue', out); dump(heebo(700), 'Arial Hebrew', out)
    dump(heebo(900), 'Heebo Black', out)
    from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
    for file, name, weight in FONTS:
        f = TTFont(fonts + '/' + file)
        if weight: f = instantiateVariableFont(f, {'wght': weight}, overlap=OverlapMode.REMOVE)
        dump(f, name, out)
