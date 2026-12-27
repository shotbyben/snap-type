import os, render
if __name__ == '__main__':
    ctl, res = render.run(os.path.join(render.HERE, 'jobs_looks.lua'), 'looks')
    v = {k: res.pop(k) for k in ['vertical 9:16']}
    render.sheet(res, os.environ['SNAP_TMP'] + '/looks.png', bg=(70, 74, 82), per_row=2, cell=250)
    render.sheet(v, os.environ['SNAP_TMP'] + '/vertical.png', bg=(70, 74, 82), cell=200)
