"""Scene-Locked: The Milo Animation Formula.

Writes the winning formula text to /output/entry.txt.
Python 3.13, standard library only.
"""

import os
import sys

ENTRY = (
    "MILO FORMULA - THE RAIN LANTERN IS THE ONLY LIGHT. "
    "BIBLE (paste verbatim in every scene prompt): Milo, orange tabby kitten, "
    "white chest patch, green eyes, red collar, brass bell, body as tall as "
    "the lantern. Lantern: round paper, warm amber #FFB347 glow. Grade: "
    "teal-blue night #0E2A38, amber key light only. "
    "TEMPLATE: '[BIBLE] Scene N: [action], [lens], [camera], rain [density], "
    "sound: [cue].' "
    "SCENES: 1 rainy alley, 24mm wide, light rain, patter+thunder; "
    "2 finds lantern, 50mm close-up, bell jingle; "
    "3 lights it, 85mm macro, hum rises; "
    "4 follows glow, tracking shot, rain eases; "
    "5 shares light with a mouse, two-shot, music box; "
    "6 dawn, lantern fades, hum yields to birds. "
    "VOICE: none - story told in image and sound. "
    "CHAIN: Midjourney v6 --style raw --ar 16:9 --seed 7 stills; "
    "Runway Gen-4 image-to-video, motion 5, fixed camera; "
    "ElevenLabs: rain loop -18dB, hum 220Hz sine -24dB; "
    "DaVinci teal-amber LUT, grain 12. "
    "QC: freeze frames 1 and 6 - same cat, same glow, or re-roll with a new seed."
)


def main() -> int:
    # Gate self-check: the sealed scorer only accepts 1-1000 chars of
    # non-whitespace UTF-8 text, so fail loudly instead of writing junk.
    if not (1 <= len(ENTRY) <= 1000 and ENTRY.strip()):
        raise SystemExit("entry text fails the 1-1000 char gate")
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
