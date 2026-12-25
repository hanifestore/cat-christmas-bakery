# Nobody Saw The Gingerbread Cats

[![make.fun · u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/hanifestore/cat-christmas-bakery/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/hanifestore/cat-christmas-bakery/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

Entry for the make.fun bounty
[A Cat Secretly Running a Christmas Bakery](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
(slug `u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf`,
$2 total, 1 paid place, FREE entry, deadline 26 Dec 2026 16:05 WIB).

## The picture

One square 1024x1024 picture: a plump orange tabby in a
flour-dusted apron and tilted Santa hat stands on a stool in an
empty bakery at night, caught pulling a tray of gingerbread cats
from a glowing oven. Head turned to the viewer, wide guilty eyes.
Flour-dusted counters, a trail of flour pawprints across the
floor, empty stools, and a dark snowy window framed by garland
and fairy lights say the rest: nobody is around, and nobody was
supposed to see this.

## Run

```sh
python3 main.py
```

Writes `picture.png` (1024x1024 PNG, 802,147 bytes -- under the
1 MiB gate) to `/output/entry.png`. Set `ENTRY_OUTPUT` to write
somewhere else for local verification.

## How it works

`main.py` (Python 3, program/v1) writes the bundled `picture.png`
to `/output/entry.png` byte for byte (override with `ENTRY_OUTPUT`).
No network, no packages: standard library only, byte-identical on
every run. It self-checks the gate before writing -- PNG signature,
exactly 1024x1024, at most 1 MiB, IEND trailer -- then reads the
written file back and proves it matches the source byte for byte,
and prints the byte count and sha256.

## Design notes

- **Engine -- caught in the act**: not a posed baker portrait; the
  tray is halfway out of the oven and the cat has just noticed us.
- **The secret is the set**: empty stools, night snow outside the
  window, and flour pawprints leading to the stool -- the shop is
  closed and the evidence trail is on the floor.
- **Specific product**: the cookies are gingerbread cats, the
  baker's own signature, readable at a glance on the tray.
- **Warmth vs night**: golden oven light and garland lights inside
  against deep blue snow outside carry the holiday warmth.
- **Title**: the scene's most specific secret, not the brief title.

## License

MIT -- see `LICENSE`.
