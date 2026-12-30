# Snap Type

Designed text animations for DaVinci Resolve: 82 ready titles and one plain title with every control.
Each title is a small layout of several texts, lines and shapes that move together. English and Hebrew.

In Resolve: **Workspace > Scripts > Snap Type Gallery** shows every style moving, sorted by the kind of video. Pick one, type the words, add it at the playhead.
The titles are also on the Edit page under Effects > Titles > Ben Mazur > Snap Type.

In a text, `*word*` is the key word (its own color, font and size) and `~word~` is a small word.

## Install (macOS)

```
pip install -r requirements.txt
python3 fonts/get.py            # downloads the free fonts into fonts/lib; install them on the Mac too
test/run.sh build.py install    # builds everything and copies it into Resolve's user folders
```
Restart Resolve afterwards: it only reads plugins and titles when it starts. Titles already on a timeline keep their settings.

## How it is made

- `src/SnapType.fuse` is the plugin: controls, animations, layout and the GPU looks.
- `styles/` holds the designs, one file per family. A style is a list of layers from back to front.
- `build.py` turns the styles into Resolve titles. The controls are read from the plugin, so a new control needs no second list.
- `gallery.py` makes the pictures and previews for the gallery window in `gallery/`.
- `test/` draws the real plugin code outside Resolve, so a design can be seen in seconds:

```
export SNAP_TMP=/tmp/snap && mkdir -p $SNAP_TMP
python3 test/look.py OUT --only "Half Sun" --shape both           # a sheet of stills
python3 test/look.py OUT --family travel --video                  # a clip of every style in a family
python3 test/mix.py new                                           # all controls mixed, to catch errors
luajit test/gallery.lua "$PWD"                                    # the gallery window against a pretend Resolve
```
It needs luajit and clang. Use a separate `SNAP_TMP` for every run in parallel. The sample photos are not in this repository: put your own
in a folder, point `SNAP_PHOTOS` to it, and a style's `photo:NAME` background uses `NAME.jpg`. Without them a plain gradient is drawn.

## Good to know

- Your own fonts go in `fonts/own/` and styles that need them in `styles/own.py`. Git ignores both, and their titles get a group of their own.
- New controls are off by default and new animations go at the end of the list, so old titles never change.
- `test/live.fuse` runs the plugin from disk on every frame while you work on it. Fill in SRC and LOG.
- Learned in Resolve 21.2: `Image:Blur` sees an empty picture after a GPU step (so the blur is a GPU kernel), alpha in `ChannelStyle.Color`
  replaces what is underneath (use `Opacity`), softness 10 = sigma 6 px.

MIT license. The fonts are not part of this repository; they come from Google Fonts under their own free licenses.
