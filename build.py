"""Builds the Snap Type titles from the plugin's own control list and installs everything.

  test/run.sh build.py            build into dist/
  test/run.sh build.py install    build, then copy into DaVinci Resolve's user folders

The controls are read from src/SnapType.fuse, so a control added there shows up in the titles.
Restart Resolve after installing: it only reads plugins and titles when it starts.
"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'test'))
import render, styles
from PIL import Image

FUSION = os.path.expanduser('~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion')
TITLES = os.path.join(FUSION, 'Templates/Edit/Titles/Ben Mazur/Snap Type')
HIDDEN = {'ClipStart', 'ClipEnd'}
HOST = 'Letters'

# the plain title with every control; the designed titles are in styles/
PLAIN = 'Snap Type'
PLAIN_VALUES = {'StyledText': 'Your Text', 'Font': 'Hanken Grotesk', 'Style': 'ExtraBold', 'Size': 0.12, 'LetterSpace': -0.03}
SHORT = {'Creator': 'Creator', 'Studio': 'Studio', 'Talking videos': 'Talking', 'Clients and brands': 'Clients', 'Travel and film': 'Travel', 'Money and crypto': 'Money',
    'News and politics': 'News', 'Sport and street': 'Sport', 'Hand made': 'Hand made'}
def groups(L):
    """group -> the short name in front of its titles; a group of your own keeps its name"""
    return dict(SHORT, **{x['group']: x['group'] for x in L.values() if x['group'] not in SHORT})
def names(L): return {'%s - %s' % (s, n): x for g, s in groups(L).items() for n, x in L.items() if x['group'] == g}

def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'
def num(v): return ('%.6f' % v).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)

def controls():
    out = os.path.join(os.environ['SNAP_TMP'], 'controls%d.jsonl' % os.getpid())
    render.glyphs()
    subprocess.run(render.LUA + [HERE + '/test/bench.lua', HERE, 'controls', out], check=True)
    c = json.loads(open(out).readline())['controls']; os.remove(out)
    return c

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

# ---- titles made of several texts on top of each other
ALWAYS = ['Font', 'Style', 'Size', 'ColorR', 'ColorG', 'ColorB']
MOTION = ['OffX', 'OffY', 'InAnim', 'InTime', 'Delay']
def shown(l):
    """the controls of one layer that the title offers; the rest stay inside the Fusion page"""
    ids = list(ALWAYS) if l.get('StyledText') and not l.get('follow') else ALWAYS[3:] + ['MarkW', 'MarkSize']
    rgb = lambda k: [k + c for c in 'RGB']
    if '*' in l.get('StyledText', ''): ids += rgb('Acc') + ['AccSize']
    if '~' in l.get('StyledText', ''): ids += ['SmallSize'] + (rgb('Small') if l.get('SmallTint') else [])
    if l.get('Strip'): ids += rgb('Paper')
    if l.get('Marks') and l.get('StyledText'): ids += ['MarkW']
    if l.get('StrokeW'): ids += rgb('Stroke') + ['StrokeW']
    if l.get('Rows'): ids += rgb('Row')
    if l.get('GradOn'): ids += rgb('GradA') + rgb('GradB')
    return ids + [i for i in l.get('show', []) if i not in ids] + MOTION
def bare(l, fade):
    """the values of one layer. When the whole title fades as one picture, its texts do not leave on their own"""
    v = {k: x for k, x in l.items() if k not in ('label', 'show', 'follow')}
    return dict(v, Together=0, OutAnim=0) if fade else v
def layered(ctl, layers, name, fade=.35):
    C = {c['id']: c for c in ctl if 'id' in c}; T = lambda n: '\t' * n
    op = ''.join(ch for ch in name if ch.isalnum()); inst, labels, tools, more = [], [], [], []
    for n, l in enumerate(layers, 1):
        vals = bare(l, fade)
        assert set(vals) <= set(C), (name, set(vals) - set(C))
        lead = next((i for i, x in enumerate(layers, 1) if x['label'] == l['follow']), None) if l.get('follow') else None  # a drawing around another text copies its words, font and size
        assert lead or not l.get('follow'), (name, l.get('follow'))
        if vals.get('StyledText') and not lead:
            inst.append('T%dText = InstanceInput { SourceOp = "Text%d", Source = "StyledText", Name = %s, },' % (n, n, q(l['label'])))
        ids = shown(l); nums = [i for i in ids]
        labels.append('Nest%d = { LBLC_DropDownButton = true, LINKID_DataType = "Number", LBLC_NumInputs = %d, INP_Integer = false, INP_Passive = true, INP_External = false, INPID_InputControl = "LabelControl", INP_Default = 0, LINKS_Name = %s, },' % (n, len(nums), q(l['label'])))
        more.append('Nest%d = InstanceInput { SourceOp = "Sections", Source = "Nest%d", Name = %s, Default = 0, },' % (n, n, q(l['label'])))
        seen = set()
        for i in ids:
            c = C[i]; a = ['SourceOp = "Text%d"' % n, 'Source = "%s"' % i]
            if c.get('grp') is None or c['grp'] not in seen: a.append('Name = ' + q(c['name']))
            if c.get('grp') is not None: seen.add(c['grp']); a.append('ControlGroup = %d' % (n * 40 + c['grp']))
            if c['type'] == 'Number': a.append('Default = ' + num(vals.get(i, c['def'])))
            more.append('T%d%s = InstanceInput { %s, },' % (n, i, ', '.join(a)))
        text = {'StyledText': '', 'Font': 'Helvetica Neue', 'Style': 'Bold'}
        text.update({k: v for k, v in vals.items() if isinstance(v, str)})
        f = lambda k: ' Expression = "Text%d.%s%s",' % (lead, k, '' if k == 'Size' else '.Value') if lead and k in ('StyledText', 'Font', 'Style', 'Size') else ''
        inp = ['%s = Input { Value = %s,%s },' % (k, q(v), f(k)) for k, v in text.items()]
        inp += ['%s = Input { Value = %s,%s },' % (k, num(v), f(k)) for k, v in vals.items() if not isinstance(v, (str, tuple, list)) and v != C[k]['def']]
        inp += ['%s = Input { Value = { %s, %s }, },' % (k, *map(num, v)) for k, v in vals.items() if isinstance(v, (tuple, list))]
        tools.append('''Text%d = Fuse.SnapType {
					CtrlWZoom = false,
					Inputs = {
						GlobalOut = Input { Value = 119, },
						Width = Input { Value = 1920, },
						Height = Input { Value = 1080, },
						UseFrameFormatSettings = Input { Value = 1, },
						ClipStart = Input { Value = 0, Expression = "comp.RenderStart", },
						ClipEnd = Input { Value = 119, Expression = "comp.RenderEnd", },
						%s
					},
					ViewInfo = OperatorInfo { Pos = { %d, %d }, },
				},''' % (n, ('\n' + T(6)).join(inp), (n - 1) * 110, 66))
    last = 'Text1'
    for n in range(2, len(layers) + 1):
        tools.append('Join%d = Merge { CtrlWShown = false, Inputs = { Background = Input { SourceOp = "%s", Source = "Output", }, Foreground = Input { SourceOp = "Text%d", Source = "Output", }, PerformDepthMerge = Input { Value = 0, }, }, ViewInfo = OperatorInfo { Pos = { %d, 0 }, }, },' % (n, last, n, (n - 1) * 110))
        last = 'Join%d' % n
    tools.append('Place = Transform { CtrlWShown = false, Inputs = { Input = Input { SourceOp = "%s", Source = "Output", }, }, ViewInfo = OperatorInfo { Pos = { %d, 0 }, }, },' % (last, len(layers) * 110))
    # one fade for everything, so nothing shines through what lies on top of it
    tools.append('Fade = BrightnessContrast { CtrlWShown = false, Inputs = { Alpha = Input { Value = 1, }, ClipBlack = Input { Value = 0, }, ClipWhite = Input { Value = 0, }, Gain = Input { Value = 1, Expression = "iif(FadeOut <= 0, 1, max(0, min(1, (comp.RenderEnd - time) / (FadeOut * comp:GetPrefs(\\"Comp.FrameFormat.Rate\\")))))", }, FadeOut = Input { Value = %s, }, Input = Input { SourceOp = "Place", Source = "Output", }, }, ViewInfo = OperatorInfo { Pos = { %d, 0 }, }, UserControls = ordered() { FadeOut = { LINKS_Name = "Fade Out (seconds)", LINKID_DataType = "Number", INPID_InputControl = "SliderControl", INP_Default = 0.35, INP_MinScale = 0, INP_MaxScale = 2, }, }, },' % (num(float(fade)), len(layers) * 110 + 110))
    inst += ['Place%s = InstanceInput { SourceOp = "Place", Source = "%s", Name = "%s", %s },' % x for x in (('Center', 'Center', 'Position', 'DefaultX = 0.5, DefaultY = 0.5,'), ('Size', 'Size', 'Size of Everything', 'Default = 1, MaxScale = 3,'), ('Angle', 'Angle', 'Angle', 'Default = 0,'))]
    inst.append('FadeOut = InstanceInput { SourceOp = "Fade", Source = "FadeOut", Name = "Fade Out (seconds)", Default = %s, },' % num(float(fade)))
    return '''{
	Tools = ordered() {
		%s = MacroOperator {
			CtrlWZoom = false,
			Inputs = ordered() {
				%s
			},
			Outputs = {
				MainOutput1 = InstanceOutput { SourceOp = "Fade", Source = "Output", },
			},
			ViewInfo = GroupInfo { Pos = { 0, 0 }, },
			Tools = ordered() {
				Sections = Custom {
					CtrlWShown = false,
					Inputs = { },
					ViewInfo = OperatorInfo { Pos = { -110, 0 }, },
					UserControls = ordered() {
						%s
					},
				},
				%s
			},
		},
	},
	ActiveTool = "%s",
}
''' % (op, ('\n' + T(4)).join(inst + more), ('\n' + T(6)).join(labels), ('\n' + T(4)).join(tools), op)

def lua(v):
    if isinstance(v, (tuple, list)): return '{ X = %s, Y = %s }' % tuple(map(num, v))
    return q(v) if isinstance(v, str) else num(v)

def main():
    ctl = controls()
    anim = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    L = names(styles.every(anim))
    dist = os.path.join(HERE, 'dist'); shutil.rmtree(dist, ignore_errors=True); os.makedirs(dist + '/Titles'); os.makedirs(dist + '/Fuses')
    shutil.copy(HERE + '/src/SnapType.fuse', dist + '/Fuses/')
    out = {PLAIN: title(ctl, PLAIN_VALUES, PLAIN)}
    out.update({n: layered(ctl, x['layers'], n, x['fade']) for n, x in L.items()})
    for n, t in out.items():
        with open('%s/Titles/%s.setting' % (dist, n), 'w') as f: f.write(t)
    print(len(out), 'titles built in', dist)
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
