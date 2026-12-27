"""Dumps font outlines for the test bench, in the same units Fusion's font metrics use."""
import os, sys
from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.basePen import BasePen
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
EXTRA = [0x2019, 0x2018, 0x20AA, 0x201C, 0x201D, 0xB0, 0x2014, 0x2013, 0x2022, 0xB7, 0x2026, 0xA9, 0xAE, 0xD7, 0x2192, 0x2197, 0x2198, 0x2190, 0x2193, 0x20AC, 0xA3, 0x2116, 0x2122, 0x25CF, 0x2212, 0x25B2, 0x25BC, 0xBD] + list(range(0xC0, 0x180))
def dump(font, name, where):
    with open(os.path.join(where, name.replace('|', '_') + '.lua'), 'w') as out: write(font, name, out)
def write(font, name, out):
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
    asc, desc = font['hhea'].ascent / upm * 1000, -font['hhea'].descent / upm * 1000
    scale = 1.25 * (asc + desc)
    out.write('local G={}\n')
    for cp in list(range(32, 127)) + list(range(0x5D0, 0x5EB)) + EXTRA:
        if cp not in cmap: continue
        pen = Flat(gs); gs[cmap[cp]].draw(pen); k = 1000 / upm; adv = gs[cmap[cp]].width * k
        cs = ','.join('{' + ','.join('%.1f,%.1f' % (x * k - adv / 2, y * k) for x, y in c) + '}' for c in pen.c if len(c) > 2)
        out.write('G[%d]=function() return {%.2f,{%s}} end\n' % (cp, adv, cs))
    pen = Flat(gs); gs['.notdef'].draw(pen); k = 1000 / upm; adv = gs['.notdef'].width * k
    out.write('G[65535]=function() return {%.2f,{%s}} end\n' % (adv, ','.join('{' + ','.join('%.1f,%.1f' % (x * k - adv / 2, y * k) for x, y in c) + '}' for c in pen.c if len(c) > 2)))
    out.write('return {Scale=%f,asc=%f,desc=%f,g=setmetatable({}, {__index=function(t, k) local f=G[k] if f then local v=f() t[k]=v return v end end})}\n' % (scale, asc, desc))
def name_of(f):
    n = f['name']; return (n.getDebugName(16) or n.getDebugName(1)), (n.getDebugName(17) or n.getDebugName(2))
def job(a):
    file, names, out = a; f = TTFont(file)
    for n in names or ['|'.join(name_of(f))]: dump(f, n, out)
def main(out):
    from concurrent.futures import ProcessPoolExecutor
    os.makedirs(out, exist_ok=True)
    fonts = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts') + '/'
    mac = os.path.exists('/System/Library/Fonts/HelveticaNeue.ttc')
    if mac:
        for file, full, name in (('HelveticaNeue', 'Helvetica Neue Bold', 'Helvetica Neue'), ('ArialHB', 'Arial Hebrew Bold', 'Arial Hebrew')):
            for f in TTCollection('/System/Library/Fonts/%s.ttc' % file).fonts:
                if f['name'].getDebugName(4) == full: dump(f, name, out)
    lib = os.path.join(fonts, 'lib') + '/'
    jobs = [(lib + f, None, out) for f in sorted(os.listdir(lib)) if f.endswith('.ttf')]
    # fonts/own: your own fonts, never part of the repository
    own = os.path.join(fonts, 'own') + '/'
    if os.path.isdir(own): jobs += [(own + f, None, out) for f in sorted(os.listdir(own)) if f.endswith('.ttf')]
    # Rubik stands in for the system fonts away from the Mac, and for the font of the older test jobs
    jobs += [(lib + 'Rubik_wght_900.ttf', ['Heebo Black'], out)] + ([] if mac else [(lib + 'Rubik_wght_700.ttf', ['Helvetica Neue', 'Arial Hebrew'], out)])
    with ProcessPoolExecutor() as ex: list(ex.map(job, jobs))
if __name__ == '__main__': main(sys.argv[1])
