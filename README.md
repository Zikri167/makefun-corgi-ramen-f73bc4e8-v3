# Corgi Astronaut Slurping Ramen in Zero Gravity

[![make.fun](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/Zikri167/makefun-corgi-ramen-f73bc4e8-v3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/Zikri167/makefun-corgi-ramen-f73bc4e8-v3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8): **Corgi Astronaut Slurping Ramen in Zero Gravity**.

## The scene

A chubby corgi in a glass helmet and white spacesuit tumbles slowly through
a warm cream cabin, one paw waving its pink beans, the other lifting a
curtain of curly noodles from a big red RAMEN cup with chopsticks. One long
noodle escapes all the way into its open, surprised mouth — the slurp.
Narutomaki spirals, halved eggs, green-onion rings, a spoon and
heart-shaped steam drift in zero gravity, a red tether curls behind, and
through the giant bolted porthole the blue-green curve of Earth fills the
window under the moon and stars.

## Technique

Pure Python 3 standard library — no external packages, assets, or network.
`main.py` is a small procedural illustration engine written for this entry:
a scanline rasterizer (spans, ellipses, polygons, thick strokes, smoothed
blobs, alpha blending, circular clipping for the porthole) with clean
brown outlines, deterministic placement, and a hand-written PNG encoder
using `zlib` and `struct`.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # optional custom output path
```

Output: a 1024x1024 PNG, well under 1 MiB.
