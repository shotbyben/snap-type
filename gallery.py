"""Makes the files the gallery window reads: the list of styles, a picture of each and its moving preview,
and the small icons Resolve shows next to the titles.
  test/run.sh gallery.py          needs `build.py` to have run first"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/test']
import build, look, render, styles
OUT = HERE + '/dist/Snap Type'
W, H, STEP, LEN = 384, 216, 2, 84
PLAIN = styles.S('Plain text with every control. Start here to make your own.', [styles.layer('Your words', **{'text': build.PLAIN_VALUES['StyledText'], 'font': build.PLAIN_VALUES['Font'], 'style': build.PLAIN_VALUES['Style']}, size=.16, LetterSpace=-.03)], '26262b', 48)

def table(d): return '{ ' + ', '.join('%s = %s' % (k, build.lua(v)) for k, v in d.items()) + ' }'
def main():
    ctl = build.controls(); anim = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    S = styles.every(anim); L = build.names(S); L[build.PLAIN] = PLAIN; names = list(L); q = build.q
    # what a style sets when it is given to a title that is already there. The words and the place stay.
    keep = build.HIDDEN | {'StyledText', 'WordTimes', 'Center'}
    defaults = {c['id']: c['def'] for c in ctl if c.get('type') == 'Number' and c['id'] not in keep}
    defaults.update({'Font': 'Helvetica Neue', 'Style': 'Bold', 'AccFont': '', 'AccStyle': '', 'SmallFont': '', 'SmallStyle': ''})
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/pictures')
    with open(OUT + '/styles.lua', 'w') as f:
        f.write('return {\nfps = %d, frames = %d,\ndefaults = %s,\nstyles = {\n' % (24 / STEP, LEN // STEP, table(defaults)))
        for n in names:
            layers = L[n]['layers']
            texts = ['{ n = %d, label = %s, example = %s }' % (i, q(l['label']), q(l['StyledText'])) for i, l in enumerate(layers, 1) if l['StyledText'] and not l.get('follow')]
            # only a style made of one text can be given to a title that is already there
            values = ', values = ' + table({k: v for k, v in build.bare(layers[0], 0).items() if k not in keep}) if len(layers) == 1 else ''
            f.write('{ name = %s, title = %s, file = %s, about = %s, texts = { %s }%s },\n' % (q(n), q(n.split(' - ')[-1]), q(look.slug(n)), q(L[n]['about']), ', '.join(texts), values))
        f.write('},\ngroups = {\n')
        for g, short in build.groups(S).items(): f.write('{ name = %s, %s },\n' % (q(g), ', '.join(str(i) for i, n in enumerate(names, 1) if n.startswith(short + ' - ') or (short == 'Talking' and n == build.PLAIN))))
        f.write('},\n}\n')
    jobs = os.path.join(os.environ['SNAP_TMP'], 'gallery.lua')
    look.jobs(L, range(0, LEN, STEP), ['wide'], jobs, {'wide': (W, H)})
    for j, t, raw in render.run(jobs, 'gallery', bg=lambda j: look.back(L[j.split('|')[0]]['bg']))[1]:
        n = j.split('|')[0]; d = f'{OUT}/previews/{look.slug(n)}'; os.makedirs(d, exist_ok=True)
        im = render.Image.frombytes('RGB', (W, H), raw); im.save('%s/%02d.jpg' % (d, t // STEP), quality=82)
        if t == L[n]['frame'] // STEP * STEP:
            im.save(f'{OUT}/pictures/{look.slug(n)}.jpg', quality=88)
            im.resize((104, 58), render.Image.LANCZOS).save(f'{HERE}/dist/Titles/{n}.png')
    print(len(names), 'styles in the gallery')
if __name__ == '__main__': main()
