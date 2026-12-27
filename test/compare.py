"""Puts frames rendered in Resolve (ProRes 4444 with alpha) under the bench's own frames."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
def frames(mov, nums, w=640, h=360, clip=120):
    # ffmpeg refuses very long expressions, so pick by position inside each clip
    sel = '+'.join('eq(mod(n\\,%d)\\,%d)' % (clip, n) for n in sorted({n % clip for n in nums}))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mov, '-vf', "select='%s',scale=%d:%d:flags=area,format=rgba64le" % (sel, w, h), '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], capture_output=True)
    if raw.stderr: print(raw.stderr.decode()[-500:])
    a = np.frombuffer(raw.stdout, np.uint16).reshape(-1, h, w, 4).astype(np.float32) / 65535
    return dict(zip(sorted(nums), a))
