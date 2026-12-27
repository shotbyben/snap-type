"""Puts all the controls together, to catch errors.  mix.py [mix|new]"""
import os, sys, render
if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'mix'
    ctl, res = render.run(os.path.join(render.HERE, 'jobs_%s.lua' % name), name)
    render.sheet(res, os.environ['SNAP_TMP'] + '/%s.png' % name, bg=(70, 74, 82), per_row=3, cell=110)
