import os, render
if __name__ == '__main__':
    ctl, res = render.run(os.path.join(render.HERE, 'jobs_font.lua'), 'font')
    render.sheet(res, os.environ['SNAP_TMP'] + '/font.png', cell=480)
