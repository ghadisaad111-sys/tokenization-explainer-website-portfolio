# Explainer video engine

A small, dependency-free way to make short animated explainer videos in a
browser, review them like a video, and render them to MP4.

`demo/index.html` is a working demo with invented content and a fictional
brand name. Open it in any browser. `demo/demo-1080p.mp4` is the same demo
rendered with `video/render.mjs` (34 seconds, 1080p, no audio).

![Demo player](screenshots/demo-player.jpg)

## How it works

**Stage.** Every scene sits on a fixed 1920x1080 stage. A `ResizeObserver`
scales the stage to the width of the player, so the layout is the same on a
phone and on a 4K screen.

**Timeline.** Each animation is one entry:

```js
// [element id, start (s), duration (s), from, to, easing]
add('h2', 5.3, .8, {o: 0, x: -60}, {o: 1, x: 0});        // heading slides in
add('bar1', 6.7, 1.2, {sx: 0}, {sx: 1}, 'io');            // progress bar fills
add('chart', 15.7, 1.6, {d: 1}, {d: 0}, 'io');            // line draws itself
```

Properties: opacity `o`, position `x`/`y`, scale `s`, rotation `r`, width
`w`, horizontal scale `sx`, stroke-dash offset `d` (line drawing) and SVG
circle position `px`/`py`. `render(t)` walks every element's entries and
computes its state at time `t`. Nothing depends on the previous frame, so the
player can jump to any moment.

**Player.** Play, pause, restart, a scrub bar with scene marks, scene buttons,
full screen, and keys (Space, R, left and right arrows). `window.__tl`
exposes `seek`, `play`, `pause` and the length `D` for scripts.

**Build.** `video/build.py` replaces icon placeholders with inline SVG (and, in
the real projects, images with base64 data), giving one HTML file that opens
from disk or a chat attachment without a server.

**Render.** `video/render.mjs` opens the page with `?render` (a bare 1920x1080
frame), seeks to each frame at 30 fps, screenshots it and pipes the PNGs into
ffmpeg. `--scale 2` gives 3840x2160.

```bash
python3 video/build.py                 # writes demo/index.html
npm i puppeteer-core
CHROME=/path/to/chrome node video/render.mjs demo/index.html            # 1080p
CHROME=/path/to/chrome node video/render.mjs demo/index.html --scale 2  # 4K
```

## Checks used on every video

- Load the page in headless Chromium and fail on any script error.
- Step through the whole timeline every 0.25 s and flag any visible text that
  runs past the frame edge.
- Look at frames from each scene, and at 2x for character art.
- Check that each line of text stays on screen long enough to read (at least
  about 4.5 seconds).
- For a looping homepage video: background motion that repeats exactly over
  the video length and a fade to the bare background at the end, so the loop
  has no jump.
