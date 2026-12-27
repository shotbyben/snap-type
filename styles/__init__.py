"""The Snap Type library. Every file in this folder holds one family of styles:

def styles(A):            # A = animation name -> number
    return {'Name': S('What it is for, in plain words.', [layer, layer, ...], bg, frame, group)}

A layer is one text (or one drawing) with its own values, listed from back to front.
label = what the Inspector calls it, show = extra controls the title should offer."""
import importlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
def S(about, layers, bg, frame=50, group='', length=84, fade=.35): return dict(fade=fade, about=about, layers=layers, bg=bg, frame=frame, group=group, length=length)
def rgb(k, h): return {k + c: int(h[i:i + 2], 16) / 255 for c, i in (('R', 0), ('G', 2), ('B', 4))}
def layer(label, text, font=None, style='Regular', color='ffffff', size=.1, *parts, **kw):
    """one text. color = its colour, parts = more dicts, kw = any control of the plugin"""
    d = dict(label=label, StyledText=text, Size=size, TallBoost=2.1, FillH=.62, Together=1, OutTime=.35, **rgb('Color', color))
    if font: d.update(Font=font, Style=style)
    for p in parts: d.update(p)
    d.update(kw); return d
def every(A):
    out = {}
    for f in sorted(os.listdir(HERE)):
        if f.endswith('.py') and f[0] != "_":
            for n, x in importlib.import_module('styles.' + f[:-3]).styles(A).items():
                assert n not in out, 'two styles are called ' + n
                out[n] = x
    return out
