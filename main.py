#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern — scene-locked animation formula.

Writes the formula text to MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only; deterministic: the same fixed string every run.
"""

import os

FORMULA = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern

CHARACTER LOCK — paste into every scene prompt, verbatim: "Milo, a small orange tabby, round face, big amber eyes, cream belly, short legs, red scarf." Same cat, design, proportions, all 30 scenes.

SOUND LOCK — every scene: rain bed -18 dB, lantern hum 220 Hz at -24 dB, soft piano, warm female narrator; nothing else.

SCENES — one template, 30 beats: 1-5 rainy street, Milo finds the lantern; 6-12 lantern lights, Milo follows the glow; 13-20 storm, lantern shelters him; 21-26 lantern dims, Milo guards the flame; 27-30 dawn, lantern glows, Milo is home.

WORKFLOW: 1 Midjourney v6 --ar 16:9 --style raw, seed 42 + character-ref. 2 Runway Gen-4 video, 24 fps, 5 s, motion 3. 3 ElevenLabs voice, stability 0.5. 4 Resolve: teal shadows, amber highlights, "Rain Glow" LUT. 5 QC: frame vs ref; reject drift >5%.

LOOK: cool blue rain vs warm amber lantern light; low close-ups, slow push-ins, rain on cobbles, same palette throughout."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(path)

if __name__ == "__main__":
    main()
