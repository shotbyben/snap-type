"""Looks at the styles.  look.py OUTDIR [--only name,name] [--family file] [--frames 6,12,20,50,78] [--shape tall|wide|both] [--video]
Writes one contact sheet (sheet.jpg) or, with --video, an mp4 per style."""
import argparse, importlib, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import build, render, styles
from PIL import Image, ImageDraw
SIZE = {'tall': (540, 960), 'wide': (1280, 720)} if os.environ.get('SNAP_BIG') else {'tall': (432, 768), 'wide': (768, 432)}
if os.environ.get('SNAP_WIDE'): SIZE['wide'] = tuple(int(x) for x in os.environ['SNAP_WIDE'].split('x'))
def slug(n): return ''.join(c if c.isalnum() else '-' for c in n.lower()).replace('--', '-').strip('-')
def table(d): return '{ ' + ', '.join('%s = %s' % (k, build.lua(v)) for k, v in d.items()) + ' }'
def back(b): return b[6:] if b.startswith('photo:') else b if b.startswith('video:') else tuple(int(b[i:i + 2], 16) for i in (0, 2, 4))
def jobs(L, frames, shapes, path, size=SIZE):
    with open(path, 'w') as f:
        f.write('return {\n')
        for n, x in L.items():
            for s in shapes: f.write('{ id = %s, fade = %s, len = %d, w = %d, h = %d, frames = { %s }, layers = { %s } },\n' % (build.q(n + '|' + s), x['fade'], x['length'], *size[s], ','.join(map(str, frames or range(x['length']))), ', '.join(table(build.bare(l, x['fade'])) for l in x['layers'])))
        f.write('}\n')
def video(path, size, rate=24):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % size, '-r', str(rate), '-i', '-', '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
def main():
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--only', default=''); a.add_argument('--family'); a.add_argument('--frames', default='5,10,18,50,79'); a.add_argument('--shape', default='tall'); a.add_argument('--video', action='store_true'); a = a.parse_args()
    os.makedirs(a.out, exist_ok=True); ctl = build.controls()
    A = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    L = importlib.import_module('styles.' + a.family).styles(A) if a.family else styles.every(A)
    L = {n: x for n, x in L.items() if any(k.lower() in n.lower() for k in a.only.split(','))}
    if not L: sys.exit('no style matches')
    for n, x in L.items(): build.layered(ctl, x['layers'], n, x['fade'])
    shapes = ['tall', 'wide'] if a.shape == 'both' else [a.shape]; fr = None if a.video else [int(x) for x in a.frames.split(',')]
    path = os.path.join(os.environ['SNAP_TMP'], 'look%d.lua' % os.getpid()); jobs(L, fr, shapes, path)
    res = render.run(path, 'look%d' % os.getpid(), bg=lambda j: back(L[j.split('|')[0]]['bg']))[1]
    if a.video:
        p, cur = None, None
        for j, t, raw in res:
            n, s = j.split('|'); name = f'{a.out}/{slug(n)}-{s}'
            if t == L[n]['frame']: Image.frombytes('RGB', SIZE[s], raw).save(name + '.jpg', quality=88)
            if j != cur:
                if p: p.stdin.close(); p.wait()
                cur, p = j, video(name + '.mp4', SIZE[s])
            p.stdin.write(raw)
        p.stdin.close(); p.wait(); print(len(L), 'styles in', a.out)
    else:
        cells = {}
        for j, t, raw in res: cells.setdefault(j, []).append(Image.frombytes('RGB', SIZE[j.split('|')[1]], raw))
        # tall styles: two per row, frames side by side
        for s in shapes:
            c = [(j, v) for j, v in cells.items() if j.endswith(s)]; w, h = (216, 384) if s == 'tall' else (320, 180); per = 2 if len(c) > 1 and s == 'tall' and len(fr) <= 5 else 1; n = len(fr)
            im = Image.new('RGB', (per * (n * (w + 3) + 10), -(-len(c) // per) * (h + 18)), (20, 20, 22)); d = ImageDraw.Draw(im)
            for k, (j, v) in enumerate(c):
                x, y = (k % per) * (n * (w + 3) + 10), k // per * (h + 18); d.text((x + 3, y + 3), j, fill=(255, 220, 90))
                for i, q in enumerate(v): im.paste(q.resize((w, h), Image.LANCZOS), (x + i * (w + 3), y + 16))
            out = '%s/sheet-%s.jpg' % (a.out, s); im.save(out, quality=90); print(out, im.size)
    os.remove(path); os.remove(os.path.join(os.environ['SNAP_TMP'], 'look%d.jsonl' % os.getpid()))
if __name__ == '__main__': main()
