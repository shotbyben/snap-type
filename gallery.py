"""Makes the files the gallery window reads: the list of styles, a picture of each and its moving preview.
  test/run.sh gallery.py          needs `build.py` to have run first"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/test']
import build, library, render, samples
from PIL import ImageChops
OUT = HERE + '/dist/Snap Type'
W, H, STEP, LEN = 384, 216, 2, 84
ABOUT = {'Snap Type': 'Plain text with every control. Start here to make your own.', 'Snap Type - Torn Paper': 'Letters with torn paper edges.', 'Snap Type - Caption Pop': 'Bold yellow words that pop in.',
    'Snap Type - Neon': 'A neon tube that flickers on.', 'Snap Type - Light Sweep': 'A strip of light passes over the letters.', 'Snap Type - Soft Words': 'Soft words come into focus one by one.',
    'Snap Type - Hacked': 'Random signs turn into your words.', 'Snap Type - Liquid Gradient': 'Two colors flow through bouncy letters.', 'Snap Type - Big Hit': 'Hits the screen with a zoom.', 'Snap Type - Typewriter': 'Typed letter by letter.',
    'Poster - Block': 'Every line grows to the same width.', 'Poster - Squeeze': 'Letters push each other and trade width.', 'Poster - Running Rows': 'Outlined copies run past behind the word.', 'Poster - Color Bar': 'Slanted words roll up on flat bars.',
    'Paper - Torn Strip': 'Ink on strips of torn paper.', 'Paper - Cutouts': 'One paper scrap per word.', 'Paper - Stamp': 'Slams down and leaves patchy ink.', 'Paper - Misprint': 'Worn print with a second color out of place.', 'Poster on Paper': 'Huge worn letters on one torn sheet.'}
GROUPS = [('Talking', ['Captions']), ('Hand drawn', ['Drawn']), ('Money', ['Money', 'Crypto']), ('News', ['News']), ('Paper', ['Paper - ', 'Poster on']), ('Travel and film', ['Travel', 'Film']), ('Clients', ['Clean']), ('Sport and poster', ['Sport', 'Poster - ']), ('Basics', ['Snap Type'])]

def lua(v): return build.q(v) if isinstance(v, str) else build.num(v)
def table(d): return '{ ' + ', '.join('%s = %s' % (k, lua(v)) for k, v in d.items()) + ' }'

def closer(im):
    """small text is shown from nearby, so it can be read on the buttons"""
    box = ImageChops.difference(im, render.Image.new('RGB', im.size, im.getpixel((2, 2)))).convert('L').point(lambda v: 255 * (v > 24)).getbbox()
    if not box: return im
    w = min(W, max((box[2] - box[0]) * 1.2, (box[3] - box[1]) * 1.35 * W / H, W * 0.42))
    if box[2] - box[0] > 0.98 * W and box[3] - box[1] < 0.2 * H: w = W * 0.4  # a tape that runs across the picture
    h, cx, cy = w * H / W, (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    x, y = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    return im.resize((W, H), render.Image.LANCZOS, (x, y, x + w, y + h))

def main():
    ctl = build.controls(); anim = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    P, L = build.presets(anim), library.library(anim)
    names = [n for _, keys in GROUPS for n in P if any(n.startswith(k) for k in keys)]
    assert sorted(names) == sorted(P), set(P) ^ set(names)
    # what a style sets when it is given to a title that is already there. The words and the place stay.
    keep = build.HIDDEN | {'StyledText', 'WordTimes', 'Center'}
    defaults = {c['id']: c['def'] for c in ctl if c.get('type') == 'Number' and c['id'] not in keep}
    defaults.update({'Font': 'Helvetica Neue', 'Style': 'Bold', 'AccFont': '', 'AccStyle': '', 'SmallFont': '', 'SmallStyle': ''})
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/pictures')
    with open(OUT + '/styles.lua', 'w') as f:
        f.write('return {\nfps = %d, frames = %d,\ndefaults = %s,\nstyles = {\n' % (24 / STEP, LEN // STEP, table(defaults)))
        for n in names:
            f.write('{ name = %s, title = %s, file = %s, about = %s, values = %s },\n' % (build.q(n), build.q(n.split(' - ')[-1]), build.q(samples.slug(n)), build.q(L[n][0] if n in L else ABOUT[n]), table({k: v for k, v in P[n][0].items() if k not in keep})))
        f.write('},\ngroups = {\n')
        for g, keys in GROUPS: f.write('{ name = %s, %s },\n' % (build.q(g), ', '.join(str(names.index(n) + 1) for n in names if any(n.startswith(k) for k in keys))))
        f.write('},\n}\n')
    bg = dict(samples.BG); bg.update({n: x[3] for n, x in L.items()})
    jobs = os.path.join(os.environ['SNAP_TMP'], 'gallery.lua')
    with open(jobs, 'w') as f:
        f.write('return {\n' + ''.join('{ id = %s, len = %d, w = %d, h = %d, frames = { %s }, v = %s },\n' % (build.q(n), LEN, W, H, ','.join(map(str, range(0, LEN, STEP))), table(P[n][0])) for n in names) + '}\n')
    color = lambda n: tuple(int(bg.get(n, '26262b')[i:i + 2], 16) for i in (0, 2, 4))
    for n, t, raw in render.run(jobs, 'gallery', bg=color)[1]:
        d = f'{OUT}/previews/{samples.slug(n)}'; os.makedirs(d, exist_ok=True)
        im = render.Image.frombytes('RGB', (W, H), raw); im.save('%s/%02d.jpg' % (d, t // STEP), quality=82)
        if t == 48: closer(im).save(f'{OUT}/pictures/{samples.slug(n)}.jpg', quality=88)
if __name__ == '__main__': main()
