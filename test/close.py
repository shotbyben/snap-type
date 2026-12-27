import os, render
if __name__ == '__main__':
    ctl, res = render.run(os.path.join(render.HERE, 'jobs_close.lua'), 'close')
    render.sheet(res, os.environ['SNAP_TMP'] + '/close.png', bg=(24, 24, 27), per_row=2, cell=500)
