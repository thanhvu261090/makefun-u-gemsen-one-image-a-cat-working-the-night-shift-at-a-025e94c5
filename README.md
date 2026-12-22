[![make.fun · u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/thanhvu261090/makefun-u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/thanhvu261090/makefun-u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

# The 3 A.M. Shift

One square picture of a cat working the night shift as the cashier of a
convenience store: a veteran orange tabby in a teal uniform with a paw-print
name tag, half asleep behind the till at three o'clock, one paw on a coffee
cup and the other scanning a fish can for a tiny mouse customer who is
paying with a single coin. Shelves of snacks, a moonlit window and a wall
clock set the scene; there is no text in the picture.

## Run it

```sh
python3 main.py
```

`main.py` is standard-library only. It hand-draws the scene as a raster at
twice the final size, box-downsamples it, and writes a 1024x1024 PNG to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). The output is
deterministic and well under the 1 MiB cap.
