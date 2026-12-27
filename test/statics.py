"""Makes the fixed-weight fonts the library uses from the variable ones.  statics.py OUTDIR"""
import os, shutil, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import OverlapMode, instantiateVariableFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts') + '/'
VAR = {'InterTight.ttf': (500, 700, 900), 'Montserrat.ttf': (500, 900), 'Playfair-Italic.ttf': (700,), 'FrankRuhl.ttf': (700,), 'JetBrainsMono.ttf': (700,), 'Rubik.ttf': (700, 900)}
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for f, ws in VAR.items():
    for w in ws:
        t = instantiateVariableFont(TTFont(F + f), {'wght': w}, updateFontNames=True, overlap=OverlapMode.REMOVE)  # outlined letters show overlaps
        n = t['name']; print([n.getDebugName(i) for i in (1, 2, 4, 6, 16, 17)])
        t.save('%s/%s.ttf' % (out, n.getDebugName(6)))
for f in ('GveretLevin-Regular.ttf', 'Anton-Regular.ttf', 'Karantina-Bold.ttf', 'SuezOne-Regular.ttf'): shutil.copy(F + f, out)
