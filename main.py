#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern — scene-locked animation formula.

Writes the formula text to MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only; deterministic: the same fixed string every run.
"""

import os

FORMULA = """Milo the Orange Cat and the Rain Lantern

PROMPT (verbatim, all 30 scenes; fill [BEAT] [SHOT]):
"[BEAT], [SHOT]. Milo, small orange tabby, round face, big amber eyes, cream belly, short legs, red scarf; brass lantern; 3D storybook, blue rain, amber key light, 35mm" --ar 16:9 --style raw --seed 42 --cref milo.png --cw 100

SOUND (all 30): one rain loop -18 dB; lantern hum 220 Hz -24 dB, constant; piano 70 BPM -22 dB; one warm narrator; -16 LUFS.

WORKFLOW
1 Midjourney v6: 1 still/scene.
2 Runway Gen-4 image-to-video: 5 s, 24 fps, move per [SHOT].
3 ElevenLabs Multilingual v2: stability 0.5, similarity 0.75.
4 Resolve, one grade on all: teal shadows, amber highlights.
5 QC vs milo.png: redo if fur, eyes or scarf drift.

SCENES [BEAT: SHOT]
1-5 rainy alley, finds lantern: wide
6-12 lantern lit, follows: tracking
13-20 storm, lantern shields him: push-in
21-26 lantern dims, guards flame: close-up
27-30 dawn, lantern glows, home: pull-out"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(path)

if __name__ == "__main__":
    main()
