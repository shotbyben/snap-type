"""Builds the Snap Type titles from the plugin's own control list and installs everything.

  test/run.sh build.py            build into dist/
  test/run.sh build.py install    build, then copy into DaVinci Resolve's user folders

The controls are read from src/SnapType.fuse, so a control added there shows up in the titles.
Restart Resolve after installing: it only reads plugins and titles when it starts.
"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'test'))
import render, library
from PIL import Image

FUSION = os.path.expanduser('~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion')
TITLES = os.path.join(FUSION, 'Templates/Edit/Titles/Ben Mazur/Snap Type')
HIDDEN = {'ClipStart', 'ClipEnd'}
HOST = 'Letters'

# name: (values that differ from the plugin's defaults, frame for the thumbnail)
def presets(anim):
    P = {n: (v, t) for n, (_, v, t, _) in library.library(anim).items()}
    P.update({
        'Snap Type': ({'StyledText': 'Your Text', 'Size': 0.12}, 14),
        'Snap Type - Torn Paper': ({'StyledText': 'TORN PAPER', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.13, 'LetterSpace': -0.02, 'InAnim': anim['Into Focus'], 'OutAnim': anim['Soft Fade'],
            'By': 1, 'InTime': 0.7, 'Rough': 0.55, 'WAmount': 0.05, 'ShOp': 0.45, 'ShSoft': 0.35, 'ShDist': 0.05, 'Look': 2}, 30),
        'Snap Type - Caption Pop': ({'StyledText': 'Say it louder', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.1, 'InAnim': anim['Pop'], 'OutAnim': anim['Grow'], 'By': 1, 'InTime': 0.6, 'OutTime': 0.25,
            'ColorB': 0.1, 'ColorG': 0.88, 'StrokeW': 0.4, 'ShOp': 0.6, 'ShSoft': 0.3}, 30),
        'Snap Type - Neon': ({'StyledText': 'Neon', 'Size': 0.17, 'InAnim': anim['Faulty Light'], 'OutAnim': anim['Faulty Light'], 'InTime': 1.2, 'StrokeW': 0.13, 'FillOp': 0, 'StrokeR': 0.45, 'StrokeG': 0.95, 'StrokeB': 1,
            'Glow': 1.4, 'GlowR': 0.6, 'Order': 4, 'OrderOut': 4}, 40),
        'Snap Type - Light Sweep': ({'StyledText': 'LIGHT SWEEP', 'Size': 0.11, 'LetterSpace': 0.06, 'InAnim': anim['Soft Fade'], 'OutAnim': anim['Soft Fade'], 'ColorR': 0.3, 'ColorG': 0.3, 'ColorB': 0.33, 'Shine': 1, 'ShineW': 1.1}, 24),
        'Snap Type - Soft Words': ({'StyledText': 'Soft words\nfade in one by one', 'Style': 'Medium', 'Size': 0.075, 'LineSpace': 1, 'InAnim': anim['Into Focus'], 'OutAnim': anim['Into Focus'], 'By': 1, 'InTime': 1.6, 'OutTime': 0.8}, 18),
        'Snap Type - Hacked': ({'StyledText': 'ACCESS GRANTED', 'Font': 'Menlo', 'Style': 'Bold', 'Size': 0.085, 'InAnim': anim['Code Breaker'], 'OutAnim': anim['Broken Signal'], 'InTime': 1.4, 'ColorR': 0.35, 'ColorG': 1, 'ColorB': 0.55, 'Glow': 0.6, 'GlowR': 0.4}, 20),
        'Snap Type - Liquid Gradient': ({'StyledText': 'Liquid', 'Size': 0.17, 'InAnim': anim['Rubber Band'], 'OutAnim': anim['Thin to Wide'], 'InTime': 1.3, 'GradOn': 1, 'GradAR': 1, 'GradAG': 0.25, 'GradAB': 0.55, 'GradBR': 1, 'GradBG': 0.8, 'GradBB': 0.2, 'GradAngle': 20, 'GradSpeed': 0.35}, 40),
        'Snap Type - Big Hit': ({'StyledText': 'BIG HIT', 'Style': 'Condensed Black', 'Size': 0.24, 'InAnim': anim['Zoom Punch'], 'OutAnim': anim['Zoom Punch'], 'By': 3, 'InTime': 0.4, 'OutTime': 0.3, 'TAmount': 0.05, 'TSpeed': 8}, 5),
        'Snap Type - Typewriter': ({'StyledText': 'Typed out, letter by letter.', 'Font': 'American Typewriter', 'Style': 'Regular', 'Size': 0.07, 'InAnim': anim['Typed Out'], 'OutAnim': anim['Soft Fade'], 'InTime': 1.8}, 26),
        # bold poster
        'Poster - Block': ({'StyledText': 'MAKE\nIT LOUDER\nTODAY', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.17, 'LetterSpace': -0.02, 'Fit': 1, 'LineSpace': 0.8, 'InAnim': anim['Behind a Line'], 'OutAnim': anim['Behind a Line'],
            'By': 2, 'InTime': 0.7, 'OutTime': 0.4, 'From': 1, 'To': 0}, 40),
        'Poster - Squeeze': ({'StyledText': 'WEEKEND', 'Font': 'Karantina', 'Style': 'Bold', 'Size': 0.36, 'Tall': 1.3, 'InAnim': anim['Push'], 'OutAnim': anim['Push'], 'InTime': 1.1, 'OutTime': 0.6, 'Stretch': 0.55, 'StretchSpeed': 0.45}, 40),
        'Poster - Running Rows': ({'StyledText': 'RUNNING', 'Font': 'Rubik', 'Style': 'Black', 'Size': 0.25, 'LetterSpace': -0.03, 'Slant': 0.35, 'Rows': 3, 'RowGap': 0.22, 'InAnim': anim['Speed Streak'], 'OutAnim': anim['Speed Streak'], 'From': 2, 'To': 3,
            'By': 3, 'InTime': 0.6, 'OutTime': 0.4}, 40),
        'Poster - Color Bar': ({'StyledText': 'FULL SPEED\nAHEAD', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.18, 'Slant': 0.3, 'Angle': 5, 'LineSpace': 0.78, 'InAnim': anim['Behind a Line'], 'OutAnim': anim['Soft Fade'], 'By': 1, 'InTime': 0.8, 'OutTime': 0.35,
            'Strip': 1, 'StripTear': 0, 'StripTilt': 0, 'StripTex': 0, 'StripShade': 0, 'StripPad': 0.22, 'PaperR': 1, 'PaperG': 0.23, 'PaperB': 0.19, 'PaperBR': 0.1, 'PaperBG': 0.1, 'PaperBB': 0.12}, 40),
        # paper and ink
        'Paper - Torn Strip': ({'StyledText': 'The city that\nnever sleeps', 'Font': 'Suez One', 'Style': 'Regular', 'Size': 0.14, 'LineSpace': 0.95, 'ColorR': 0.1, 'ColorG': 0.09, 'ColorB': 0.09, 'InAnim': anim['Ink Soak'], 'OutAnim': anim['Soft Fade'], 'By': 1, 'InTime': 1,
            'OutTime': 0.3, 'Strip': 1, 'StripBoil': 5, 'StripPad': 0.38, 'Rough': 0.25, 'Wear': 0.35, 'Look': 2}, 40),
        'Paper - Cutouts': ({'StyledText': 'WHO TOOK\nTHE MAP?', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.18, 'LineSpace': 0.95, 'WordSpace': 0.45, 'InAnim': anim['Pop'], 'OutAnim': anim['Grow'], 'By': 1, 'InTime': 0.9, 'OutTime': 0.35,
            'Strip': 2, 'StripTilt': 0.75, 'StripPad': 0.26, 'StripTear': 0.35, 'PaperR': 0.75, 'PaperG': 0.14, 'PaperB': 0.1, 'PaperBR': 0.1, 'PaperBG': 0.1, 'PaperBB': 0.11, 'ColorR': 0.97, 'ColorG': 0.94, 'ColorB': 0.87, 'StripBoil': 4, 'Look': 2, 'Wear': 0.2, 'WearScale': 0.3}, 40),
        'Paper - Stamp': ({'StyledText': 'APPROVED', 'Font': 'Suez One', 'Style': 'Regular', 'Size': 0.18, 'LetterSpace': 0.05, 'Angle': 8, 'ColorR': 0.8, 'ColorG': 0.1, 'ColorB': 0.09, 'Frame': 2, 'InAnim': anim['Stamp'], 'OutAnim': anim['Soft Fade'], 'By': 3,
            'InTime': 0.45, 'OutTime': 0.3, 'Wear': 0.62, 'Rough': 0.3, 'RoughSpeed': 0}, 40),
        'Paper - Misprint': ({'StyledText': 'SECOND\nHAND NEWS', 'Font': 'Suez One', 'Style': 'Regular', 'Size': 0.19, 'Fit': 1, 'LineSpace': 0.8, 'ColorR': 0.95, 'ColorG': 0.91, 'ColorB': 0.82, 'Misprint': 0.28, 'Wear': 0.45, 'Rough': 0.2, 'RoughSpeed': 5,
            'InAnim': anim['Crumble'], 'OutAnim': anim['Crumble'], 'By': 3, 'InTime': 0.7, 'OutTime': 0.5, 'Look': 3}, 40),
        # both together
        'Poster on Paper': ({'StyledText': 'BIG\nNEWS', 'Font': 'Heebo Black', 'Style': 'Regular', 'Size': 0.3, 'Fit': 1, 'LineSpace': 0.75, 'Angle': -3, 'ColorR': 0.8, 'ColorG': 0.12, 'ColorB': 0.09, 'InAnim': anim['Push'], 'OutAnim': anim['Behind a Line'], 'To': 1, 'InTime': 0.9, 'OutTime': 0.4,
            'Strip': 3, 'StripPad': 0.3, 'StripTilt': 0, 'StripBoil': 5, 'Wear': 0.5, 'Rough': 0.25, 'Look': 2}, 40),
    })
    return P

def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'
def num(v): return ('%.6f' % v).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)

def controls():
    tmp = os.environ['SNAP_TMP']; out = os.path.join(tmp, 'controls.jsonl'); g = os.path.join(tmp, 'glyphs.lua')
    if not os.path.exists(g): subprocess.run([sys.executable, HERE + '/test/glyphs.py', g], check=True)
    shutil.copy(g, out + '.glyphs.lua')
    subprocess.run(render.LUA + [HERE + '/test/bench.lua', HERE, 'controls', out], check=True)
    return json.loads(open(out).readline())['controls']

def title(ctl, values, name):
    known = {c['id'] for c in ctl if 'id' in c}
    assert set(values) <= known, set(values) - known
    T = lambda n: '\t' * n
    # count what each fold-out section holds
    nests, cur = {}, None
    for c in ctl:
        if 'nest' in c: cur = None if c['nest'] == 'end' else c['nest']; nests.setdefault(cur, 0) if cur else None
        elif cur and c['id'] not in HIDDEN: nests[cur] += 1
    inst, labels, inputs, seen = [], [], [], set()
    for c in ctl:
        if 'nest' in c:
            if c['nest'] == 'end' or not nests[c['nest']]: continue
            o = 1 if c.get('open') else 0
            labels.append('%s = { LBLC_DropDownButton = true, LINKID_DataType = "Number", LBLC_NumInputs = %d, INP_Integer = false, INP_Passive = true, INP_External = false, INPID_InputControl = "LabelControl", INP_Default = %d, LINKS_Name = %s, },' % (c['nest'], nests[c['nest']], o, q(c['name'])))
            inst.append('%s = InstanceInput { SourceOp = "Sections", Source = "%s", Name = %s, Default = %d, },' % (c['nest'], c['nest'], q(c['name']), o))
            continue
        i = c['id']
        if i in HIDDEN: continue
        v = values.get(i, c['def'] if c['type'] == 'Number' else None)
        a = ['SourceOp = "%s"' % HOST, 'Source = "%s"' % i]
        first = c.get('grp') is None or c['grp'] not in seen
        if first: a.append('Name = ' + q(c['name']))
        if c.get('grp') is not None: seen.add(c['grp']); a.append('ControlGroup = %d' % c['grp'])
        if c['type'] == 'Number': a.append('Default = ' + num(v))
        if c['type'] == 'Point': a.append('DefaultX = 0.5, DefaultY = 0.5')
        inst.append('%s = InstanceInput { %s, },' % (i, ', '.join(a)))
        if c['type'] == 'Number': inputs.append('%s = Input { Value = %s, },' % (i, num(v)))
        elif c['type'] == 'Point': inputs.append('%s = Input { Value = { 0.5, 0.5 }, },' % i)
    text = {'StyledText': 'Your Text', 'Font': 'Helvetica Neue', 'Style': 'Bold'}
    text.update({k: values[k] for k in ('StyledText', 'Font', 'Style', 'AccFont', 'AccStyle', 'SmallFont', 'SmallStyle', 'WordTimes') if k in values})
    inputs = ['%s = Input { Value = %s, },' % (k, q(v)) for k, v in text.items()] + inputs
    op = ''.join(ch for ch in name if ch.isalnum())
    return '''{
	Tools = ordered() {
		%(op)s = MacroOperator {
			CtrlWZoom = false,
			Inputs = ordered() {
				%(inst)s
			},
			Outputs = {
				MainOutput1 = InstanceOutput { SourceOp = "%(host)s", Source = "Output", },
			},
			ViewInfo = GroupInfo { Pos = { 0, 0 }, },
			Tools = ordered() {
				Sections = Custom {
					CtrlWShown = false,
					Inputs = { },
					ViewInfo = OperatorInfo { Pos = { -110, 0 }, },
					UserControls = ordered() {
						%(labels)s
					},
				},
				%(host)s = Fuse.SnapType {
					CtrlWZoom = false,
					Inputs = {
						GlobalOut = Input { Value = 119, },
						Width = Input { Value = 1920, },
						Height = Input { Value = 1080, },
						UseFrameFormatSettings = Input { Value = 1, },
						ClipStart = Input { Value = 0, Expression = "comp.RenderStart", },
						ClipEnd = Input { Value = 119, Expression = "comp.RenderEnd", },
						%(inputs)s
					},
					ViewInfo = OperatorInfo { Pos = { 0, 0 }, },
				},
			},
		},
	},
	ActiveTool = "%(op)s",
}
''' % dict(op=op, host=HOST, inst=('\n' + T(4)).join(inst), labels=('\n' + T(6)).join(labels), inputs=('\n' + T(6)).join(inputs))

def lua(v): return q(v) if isinstance(v, str) else num(v)

def main():
    ctl = controls()
    anim = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    P = presets(anim)
    dist = os.path.join(HERE, 'dist'); shutil.rmtree(dist, ignore_errors=True); os.makedirs(dist + '/Titles'); os.makedirs(dist + '/Fuses')
    shutil.copy(HERE + '/src/SnapType.fuse', dist + '/Fuses/')
    for n, (v, _) in P.items():
        with open('%s/Titles/%s.setting' % (dist, n), 'w') as f: f.write(title(ctl, v, n))
    # thumbnails and a contact sheet come from the same presets
    jobs = os.path.join(os.environ['SNAP_TMP'], 'presets.lua')
    with open(jobs, 'w') as f:
        f.write('return {\n')
        for n, (v, t) in P.items():
            big = dict(v); big['Size'] = v['Size'] * (1.45 if n.startswith('Snap') else 1.1)
            f.write('{ id = %s, len = 120, w = 832, h = 464, frames = { %d }, v = { %s } },\n' % (q('icon ' + n), t, ', '.join('%s = %s' % (k, lua(x)) for k, x in big.items())))
            f.write('{ id = %s, len = 120, w = 640, h = 360, frames = { 3, 7, 12, 20, 50, 113 }, v = { %s } },\n' % (q(n), ', '.join('%s = %s' % (k, lua(x)) for k, x in v.items())))
        f.write('}\n')
    _, res = render.run(jobs, 'presets')
    for n in P:
        im = render.over(res.pop('icon ' + n)[0][1], (20, 21, 26))
        im.resize((104, 58), Image.LANCZOS).save('%s/Titles/%s.png' % (dist, n))
    render.sheet(res, os.path.join(os.environ['SNAP_TMP'], 'presets.png'), bg=(48, 52, 60), cell=320)
    print(len(P), 'titles built in', dist)
    import gallery
    gallery.main()
    if 'install' in sys.argv[1:]:
        os.makedirs(TITLES, exist_ok=True); os.makedirs(FUSION + '/Fuses', exist_ok=True)
        shutil.copy(dist + '/Fuses/SnapType.fuse', FUSION + '/Fuses/')
        for f in sorted(os.listdir(dist + '/Titles')): shutil.copy(dist + '/Titles/' + f, TITLES)
        os.makedirs(FUSION + '/Scripts/Utility', exist_ok=True)
        shutil.copy(HERE + '/gallery/Snap Type Gallery.lua', FUSION + '/Scripts/Utility/')
        shutil.copytree(dist + '/Snap Type', FUSION + '/Snap Type', dirs_exist_ok=True)
        print('installed. Restart DaVinci Resolve to load it.')

if __name__ == '__main__': main()
