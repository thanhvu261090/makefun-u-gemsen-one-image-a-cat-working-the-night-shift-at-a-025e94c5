[![make.fun · u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/thanhvu261090/makefun-u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/thanhvu261090/makefun-u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

# The 3 A.M. Shift

One image: a veteran orange tabby cat working the night shift at a
convenience store. Half-lidded eyes, teal uniform with a paw-print name
tag, one paw on a steaming coffee cup and the other scanning a fish can
on the red scanner plate. The wall clock says 3:00, the moon is up
outside the window, and the only customer is a tiny grey mouse on the
counter, holding up a gold coin with a cheese wedge beside it.

The picture is drawn entirely in code: `main.py` is a stdlib-only
hand-written rasterizer (rectangles, ellipses, polygons and thick lines
on a 2x supersampled canvas, box-downsampled) with its own PNG encoder
built on `zlib` and `struct`. No image libraries, no randomness, no text
in the picture - the same 1024x1024 `entry.png` comes out every run.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
# writes /output/entry.png (1024x1024)
```

`MAKEFUN_OUTPUT_DIR` defaults to `/output` when unset.

Details worth spotting: the till screen glows with a fish icon, the can
carries a barcode, and the cat's tired sideways glance is aimed straight
at its smallest customer.
