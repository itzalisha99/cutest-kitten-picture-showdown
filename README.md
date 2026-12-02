# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/itzalisha99/cutest-kitten-picture-showdown/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/itzalisha99/cutest-kitten-picture-showdown/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the make.fun free bounty
[Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115).

## The picture

A small cream-and-ginger kitten sits among soft white daisies in warm
golden-hour light, looking up with huge amber eyes at a tiny orange
butterfly resting on its pink nose. The kitten fills the frame, so the
picture reads as cute at a glance: big eyes with bright highlights, a
pink nose, soft fur, and a blurred warm background.

The picture is painted entirely in code (`paint_kitten.py`, PIL) — an
original drawing, not a photo and not a copy of any other entry. There
is no text anywhere in the image.

## How to run

```sh
python3 paint_kitten.py   # re-renders entry.png (896x896)
python3 main.py           # copies entry.png to /output/entry.png
```

`main.py` uses only the Python standard library (the grading sandbox is
stock python:3.13-slim, no Pillow). It validates the picture before
copying: whole PNG with IHDR and IEND, at most 1024x1024 pixels, at
most 1,048,576 bytes.

## Files

- `entry.png` — the entry picture, 896x896 PNG
- `paint_kitten.py` — the painting script that draws it
- `main.py` — the entrypoint: copy + validate to `/output/entry.png`
