"""Moving samples of the titles.  samples.py OUTDIR [--frames 8,20,45] [--shape tall|wide|both] [--only text]"""
import argparse, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import build, library, render
BG = {'Poster - Block': 'e43a28', 'Poster - Squeeze': '183cdc', 'Poster - Running Rows': '0e0e10', 'Poster - Color Bar': 'c4c8cc', 'Paper - Torn Strip': '344a4e',
      'Paper - Cutouts': 'cec4b0', 'Paper - Stamp': 'e8e2d4', 'Paper - Misprint': '1c424a', 'Poster on Paper': '1e1e21'}
SIZE = {'tall': (432, 768), 'wide': (768, 432)}
LEN = 84
def slug(n): return n.lower().replace(' - ', '-').replace(' ', '-')
def main():
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--frames'); a.add_argument('--shape', default='tall'); a.add_argument('--only', default=''); a = a.parse_args()
    os.makedirs(a.out, exist_ok=True)
    ctl = build.controls(); anim = {n: i for i, n in enumerate(next(c for c in ctl if c.get('id') == 'InAnim')['items'])}
    P = build.presets(anim); bg = dict(BG); bg.update({n: x[3] for n, x in library.library(anim).items()})
    fr = [int(x) for x in a.frames.split(',')] if a.frames else range(LEN)
    jobs = os.path.join(os.environ['SNAP_TMP'], 'samples%d.lua' % os.getpid())
    with open(jobs, 'w') as f:
        f.write('return {\n')
        for n in bg:
            if not any(x in n for x in a.only.split(',')): continue
            for s in (['tall', 'wide'] if a.shape == 'both' else [a.shape]):
                f.write('{ id = %s, len = %d, w = %d, h = %d, frames = { %s }, v = { %s } },\n' % (build.q(n + '|' + s), LEN, *SIZE[s], ','.join(map(str, fr)), ', '.join('%s = %s' % (k, build.lua(x)) for k, x in P[n][0].items())))
        f.write('}\n')
    color = lambda j: tuple(int(bg[j.split('|')[0]][i:i + 2], 16) for i in (0, 2, 4))
    _, res = render.run(jobs, 'samples%d' % os.getpid(), bg=color)
    p, cur = None, None
    for j, t, raw in res:
        n, s = j.split('|'); name = f'{a.out}/{slug(n)}-{s}'
        if t == 48 or a.frames: render.Image.frombytes('RGB', SIZE[s], raw).save(name + ('-%03d' % t if a.frames else '') + '.jpg', quality=88)
        if a.frames: continue
        if j != cur:
            if p: p.stdin.close(); p.wait()
            cur = j
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % SIZE[s], '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', name + '.mp4'], stdin=subprocess.PIPE)
        p.stdin.write(raw)
    if p: p.stdin.close(); p.wait()
if __name__ == '__main__': main()
