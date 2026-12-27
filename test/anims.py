import os, render
if __name__ == '__main__':
    ctl, res = render.run(os.path.join(render.HERE, 'jobs_anims.lua'), 'anims')
    render.sheet(res, os.environ['SNAP_TMP'] + '/anims.png', per_row=2, cell=150)
