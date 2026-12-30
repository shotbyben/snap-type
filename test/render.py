"""Turns the drawing steps from bench.lua into pictures.
The GPU code inside SnapType.fuse is compiled for the CPU, so it is tested as written."""
import ctypes, json, math, os, re, subprocess, sys, hashlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np, skia
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
SHIM = r'''
#include <cmath>
#include <cstdint>
struct float2{float x,y;}; struct float3{float x,y,z;}; struct float4{float x,y,z,w;};
static inline float3 to_float3(float a,float b,float c){return {a,b,c};}
static inline float4 to_float4(float a,float b,float c,float d){return {a,b,c,d};}
#define __DEVICE__ static
#define __KERNEL__ static
#define __CONSTANTREF__ const
struct Tex{const float*p;int w,h;}; struct TexW{float*p;int w,h;};
#define __TEXTURE2D__ Tex
#define __TEXTURE2D_WRITE__ TexW
static thread_local int gx,gy;
#define DEFINE_KERNEL_ITERATORS_XY(x,y) int x=gx,y=gy;
#define _floor floorf
#define _fabs fabsf
#define _fmaxf fmaxf
#define _fminf fminf
#define _sqrtf sqrtf
#define _expf expf
#define _cosf cosf
#define _sinf sinf
static inline float _clampf(float v,float a,float b){return v<a?a:v>b?b:v;}
static inline float4 _tex2DVecN(Tex t,float u,float v,int){
 float x=u*t.w-0.5f,y=v*t.h-0.5f; int x0=(int)floorf(x),y0=(int)floorf(y); float fx=x-x0,fy=y-y0; float r[4]={0,0,0,0};
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){int a=x0+i,b=y0+j;a=a<0?0:a>=t.w?t.w-1:a;b=b<0?0:b>=t.h?t.h-1:b;float k=(i?fx:1-fx)*(j?fy:1-fy);for(int c=0;c<4;c++)r[c]+=k*t.p[(b*t.w+a)*4+c];}
 return {r[0],r[1],r[2],r[3]};}
static inline void _tex2DVec4Write(TexW t,int x,int y,float4 c){float*q=t.p+(y*t.w+x)*4;q[0]=c.x;q[1]=c.y;q[2]=c.z;q[3]=c.w;}
'''
def kernels():
    src = open(HERE + '/../src/SnapType.fuse').read()
    get = lambda n: re.search(n + r' = \[\[(.*?)\]\]', src, re.S).group(1)
    code = SHIM
    for n in ('Look', 'Soft', 'Mix', 'Back'):
        code += 'struct %sParams{%s};\n%s\n' % (n, get(n + 'Params'), get(n + 'Kernel'))
    code += '''
#define RUN(fn, call) for(gy=0;gy<d.h;gy++)for(gx=0;gx<d.w;gx++)fn call;
extern "C" void run(int which,void*p,Tex*t,TexW*o){TexW d=*o;
 if(which==0){RUN(LookKernel,((LookParams*)p,t[0],t[1],d))}
 if(which==1){RUN(SoftKernel,((SoftParams*)p,t[0],d))}
 if(which==2){RUN(MixKernel,((MixParams*)p,t[0],t[1],t[2],d))}
 if(which==3){RUN(BackKernel,((BackParams*)p,t[0],t[1],t[2],t[3],d))}}'''
    tag = hashlib.md5(code.encode()).hexdigest()[:10]
    lib = os.path.join(os.environ['SNAP_TMP'], 'k%s.dylib' % tag)
    if not os.path.exists(lib):
        open(lib + '.cpp', 'w').write(code)
        subprocess.run(['clang++', '-O2', '-std=c++17', '-shared', '-fPIC', '-Wall', '-Wno-unused', '-o', lib, lib + '.cpp'], check=True)
    return lib
LIB = None
# Resolve's own Lua on the Mac, LuaJIT anywhere else
FUSCRIPT = '/Applications/DaVinci Resolve/DaVinci Resolve.app/Contents/Libraries/Fusion/fuscript'
LUA = [FUSCRIPT, '-q', '-l', 'lua'] if os.path.exists(FUSCRIPT) else ['luajit']
def fp(a): return a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
class Tex(ctypes.Structure): _fields_ = [('p', ctypes.POINTER(ctypes.c_float)), ('w', ctypes.c_int), ('h', ctypes.c_int)]
def tex(a): return Tex(fp(a), a.shape[1], a.shape[0])
def frame(line):
    global LIB
    LIB = LIB or ctypes.CDLL(os.environ['SNAP_LIB'])
    d = json.loads(line); all = None
    for l in d['layers']:
        if not l['steps']: continue
        o = layer(dict(l, w=d['w'], h=d['h'], job=d['job'], t=d['t']))
        all = o if all is None else o + all * (1 - np.clip(o[..., 3:], 0, 1))
    return d['job'], d['t'], np.zeros((d['h'], d['w'], 4), np.float32) if all is None else all * d['fade']
def layer(d):
    w, h = d['w'], d['h']; im = {}
    blank = lambda i: np.zeros((d['dims'][i - 1][1], d['dims'][i - 1][0], 4), np.float32)
    for s in d['steps']:
        dst = s['dst']
        if s['op'] == 'draw':
            cur = im.setdefault(dst, blank(dst))
            path = skia.Path()
            for c in s['c']:
                path.moveTo(c[0] * w, c[1] * w)
                for i in range(2, len(c), 2): path.lineTo(c[i] * w, c[i + 1] * w)
                path.close()
            sf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.kAlpha_8_ColorType, skia.kPremul_AlphaType))
            pt = skia.Paint(AntiAlias=True)
            if s['outline']: pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(s['outline'] * w); pt.setStrokeJoin(skia.Paint.kRound_Join)
            if s['sx'] or s['sy']: pt.setImageFilter(skia.ImageFilters.Blur(max(s['sx'] * .6, .01), max(s['sy'] * .6, .01)))
            sf.getCanvas().drawPath(path, pt)
            m = np.zeros((h, w), np.uint8); sf.readPixels(sf.imageInfo(), m, w, 0, 0)
            r, g, b, a = s['col']; m = m.astype(np.float32)[..., None] / 255 * a
            im[dst] = np.concatenate([m * r, m * g, m * b, m], 2) + cur * (1 - m)
        else:
            raw = b''.join(np.array(v, np.int32 if t == 'int' else np.float32).tobytes() for t, v in s['p'])
            buf = ctypes.create_string_buffer(raw, len(raw)); o = blank(dst)
            src = [np.ascontiguousarray(im.get(i, blank(i))) for i in s['src']]
            LIB.run(['LookKernel', 'SoftKernel', 'MixKernel', 'BackKernel'].index(s['op']), buf, (Tex * len(src))(*[tex(x) for x in src]), ctypes.byref(tex(o))); im[dst] = o
    o = im.get(d['out'], blank(d['out']))[::-1]
    assert np.isfinite(o).all(), (d['job'], d['t'])
    return o
PHOTOS = {}
def part(name): p = name.split(':'); return p + ['0', '.5'][len(p) - 1:]
def photo(name, w, h, t):
    """a picture from SNAP_PHOTOS that drifts slowly, like handheld video. name = file[:darker 0..1[:side 0..1]]"""
    if name.startswith('video:'): return clip(name, w, h, t)
    file, dark, side = part(name)
    if not os.path.exists(os.path.join(os.environ.get('SNAP_PHOTOS', ''), file + '.jpg')):  # the sample photos are not in the repository
        return np.broadcast_to(np.linspace((120, 118, 124), (52, 50, 58), h, dtype=np.float32)[:, None], (h, w, 3)) * (1 - float(dark or 0))
    if file not in PHOTOS: PHOTOS[file] = Image.open(os.path.join(os.environ['SNAP_PHOTOS'], file + '.jpg')).convert('RGB')
    p = PHOTOS[file]; k = min(p.width / w, p.height / h) / (1.04 + t * .0009)
    x = w * k / 2 + (p.width - w * k) * float(side) + min(p.width * .008, (p.width - w * k) / 2) * math.sin(t * .021) * (1 if side == '.5' else 0)
    y = p.height / 2 + p.height * .004 * math.sin(t * .034 + 1)
    a = np.asarray(p.resize((w, h), Image.BILINEAR, (x - w * k / 2, y - h * k / 2, x + w * k / 2, y + h * k / 2)), np.float32)
    return a * (1 - float(dark or 0))
def clip(name, w, h, t):
    """frames of a real clip: video:NAME[:darker[:side 0..1]], pictures in SNAP_PHOTOS/video/NAME/0001.jpg"""
    file, dark, side = part(name[6:])
    p = os.path.join(os.environ.get('SNAP_PHOTOS', ''), 'video', file, '%04d.jpg' % (t + 1))
    if not os.path.exists(p): return photo('none:' + dark, w, h, t)
    p = Image.open(p); k = min(p.width / w, p.height / h); x, y = (p.width - w * k) * float(side), (p.height - h * k)  # the bottom of the clip stays in view
    return np.asarray(p.resize((w, h), Image.BILINEAR, (x, y, x + w * k, y + h * k)), np.float32) * (1 - float(dark or 0))
def over(o, bg, t=0):
    if isinstance(bg, str): bg = photo(bg, o.shape[1], o.shape[0], t)
    bg = np.array(bg, np.float32) / 255
    return Image.fromarray((np.clip(o[..., :3] + bg * (1 - np.clip(o[..., 3:], 0, 1)), 0, 1) * 255 + .5).astype(np.uint8))
def flat(a):
    # finished 8-bit frame, made inside the worker so long clips do not fill the memory
    line, bg = a; j, t, o = frame(line); return j, t, over(o, bg, t).tobytes()
def glyphs():
    out = os.path.join(os.environ['SNAP_TMP'], 'glyphs')
    if not os.path.exists(out): subprocess.run([sys.executable, HERE + '/glyphs.py', out], check=True)
def run(jobs, name, bg=None):
    tmp = os.environ['SNAP_TMP']; steps = os.path.join(tmp, name + '.jsonl')
    glyphs()
    r = subprocess.run(LUA + [HERE + '/bench.lua', os.path.dirname(HERE), jobs, steps], capture_output=True, text=True)
    if r.stdout.strip() or r.stderr.strip(): print(r.stdout[-3000:], r.stderr[-3000:])
    os.environ['SNAP_LIB'] = kernels()
    lines = open(steps).read().splitlines()
    ctl = json.loads(lines[0])['controls']; res = {}
    if bg: return ctl, stream(lines[1:], bg)
    with ProcessPoolExecutor(6) as ex:
        for j, t, o in ex.map(frame, lines[1:], chunksize=4): res.setdefault(j, []).append((t, o))
    return ctl, res
def stream(lines, bg):
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        yield from ex.map(flat, ((l, bg(json.loads(l[:l.index(',"')] + '}')['job'] if l.startswith('{"job') else json.loads(l)['job'])) for l in lines), chunksize=2)
def sheet(res, path, bg=(24, 24, 27), cell=240, cols=None, per_row=1):
    names = list(res); n = max(len(v) for v in res.values())
    h, w, _ = res[names[0]][0][1].shape; ch = round(cell * h / w); lab = 16
    rows = -(-len(names) // per_row)
    im = Image.new('RGB', ((cell + 2) * n * per_row, (ch + lab) * rows), (50, 50, 55)); dr = ImageDraw.Draw(im)
    for k, nm in enumerate(names):
        x0, y0 = (k % per_row) * (cell + 2) * n, (k // per_row) * (ch + lab)
        dr.text((x0 + 4, y0 + 2), nm, fill=(255, 220, 90))
        for i, (t, o) in enumerate(res[nm]): im.paste(over(o, bg).resize((cell, ch), Image.LANCZOS), (x0 + i * (cell + 2), y0 + lab))
    im.save(path); print(path, im.size)
