#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern — scene-locked animation formula.

Writes the formula text to MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only; deterministic: the same fixed string every run.
"""

import os

FORMULA = """Milo the Orange Cat and the Rain Lantern
PROMPT, verbatim, all 30; SHOT wide, close-up in 2,4,5,14,16,18,21-26,29:
"[BEAT], [SHOT]. Milo, small orange tabby, round face, big amber eyes, cream belly, short legs, red scarf; brass lantern; 3D storybook, blue rain, amber key, 35mm" --ar 16:9 --seed 42 --cref milo.png
SOUND, all 30: rain loop -18 dB; lantern hum 220 Hz -24 dB, constant; piano 70 BPM -22 dB; ElevenLabs Multilingual v2, same warm voice, stability 0.5, reads BEAT; -16 LUFS
WORKFLOW
1 Midjourney v6: milo.png = BEAT "front view", no --cref; then all 30
2 Runway Gen-4 from still: 5 s, 24 fps, slow push-in
3 Resolve: one teal/amber grade
4 QC vs milo.png; redo fur/eye/scarf drift
BEATS 1-30:
1 alley/shivers/sees lantern/sniffs it/it lights
6 warm glow/it drifts/follows/leaps puddle/roofs/bridge/river
13 storm/flinches/it lands/shielded/gale/hides/flood/stays dry
21 flame dims/curls up/blocks wind/near dark/purrs/flame holds
27 rain eases/dawn/gold glow/home"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(path)

if __name__ == "__main__":
    main()
