# Snap Type

Animated text for DaVinci Resolve: 42 In and 42 Out animations that move letters, words, lines or the whole text.
Edit page: Effects > Titles > Ben Mazur > Snap Type (the main title and nine ready-made looks).

- `src/SnapType.fuse` is the whole plugin: controls, animations, layout (Hebrew included) and the GPU looks.
- `build.py` makes the titles and thumbnails from the controls in the plugin. The looks are the `presets` list.
- `test/` draws the real plugin code outside Resolve, so a change can be checked in seconds.

```
test/run.sh build.py install    # build and install, then restart Resolve
test/run.sh test/anims.py       # every animation
test/run.sh test/looks.py       # stroke, glow, curve, Hebrew, 9:16 ...
```
Pictures land in `$SNAP_TMP` (default `/tmp/snap-type-test`).

A new title or plugin shows up only after Resolve restarts. Changed plugin code is read again for every
clip Resolve opens, so reopening the project is enough. Titles already on a timeline keep their settings.

`test/live.fuse` is a development loader: it runs `src/SnapType.fuse` from disk on every frame and writes
errors to a log, because plugin errors are not visible from scripts. Fill in SRC and LOG, install it as
SnapType.fuse, and run `build.py install` afterwards to put the real plugin back.

Learned in Resolve 21.2: `Image:Blur` sees an empty picture after a GPU step (so the blur is a GPU kernel),
alpha in `ChannelStyle.Color` replaces what is underneath (use `Opacity`), softness 10 = sigma 6 px.

## The library

`library.py` holds the titles sorted by the kind of video: Captions, Drawn, Money, Crypto, News, Travel, Film, Clean, Sport.
The poster, paper and original titles are in `presets` in `build.py`.
In the text, `*word*` is a key word (its own color, font and size) and `~word~` is a small word, which can also have its own font and color.
The gallery window (`gallery/`, made by `gallery.py`) shows the styles moving: Workspace > Scripts > Snap Type Gallery.
Every new control is off by default, so titles already on a timeline look the same.

Fonts are not in this repository: `bash fonts/get.sh` downloads them.
Away from the Mac: `export SNAP_TMP=/tmp/snap` and run with `python3` (a separate SNAP_TMP for each run in parallel).
`test/samples.py OUT --frames 10,48` draws stills, without `--frames` it makes the clips. `test/mix.py new` mixes all controls.

The library uses free Google fonts that must be installed on the Mac: Anton, Inter Tight, Montserrat,
Rubik, Playfair Display, Frank Ruhl Libre, JetBrains Mono, Karantina, Suez One, Heebo, Gveret Levin. Only Rubik, Frank Ruhl Libre,
Karantina, Suez One, Heebo and Gveret Levin have Hebrew letters; the others borrow Hebrew from a system font.
Tried in Resolve 21.2.1: all titles except the pen drawings, Three Voices, Fade Behind, Badge and Three Steps.
