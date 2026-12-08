# Milo Animation Formula — Scene-Locked

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/sw897636-web/milo-animation-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/sw897636-web/milo-animation-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (Python 3.13, standard library only) writes one text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`): a 991-character
formula for AI animation video of **Milo the Orange Cat and the Rain Lantern**
that holds character, sound, and visual quality steady scene after scene.

## The formula

- **Character lock** — one fixed description of Milo pasted verbatim into
  every scene prompt, so the same cat, design, and proportions appear in all
  30 scenes.
- **Sound lock** — rain bed, lantern hum (220 Hz), soft piano, and a warm
  female narrator carried through every scene at fixed levels.
- **Scene-by-scene application** — one template applied across 30 beats, from
  the first rainy street to the lantern's glow at dawn.
- **Concrete workflow** — Midjourney v6, Runway Gen-4, ElevenLabs, and a
  DaVinci Resolve grade, each with named settings, plus a frame-vs-reference
  QC gate.
- **Look** — cool blue rain against warm amber lantern light, with matching
  camera language and palette from the first frame to the last.

## Run it

```sh
python3 main.py
# MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The output is deterministic: two runs into different directories produce
byte-identical `entry.txt` files. A static copy of the formula ships in
`entry.txt`; the program itself only ever writes to the output directory,
never into this repository.
