"""Emit the entry text for the make.fun bounty
"Lock the Character, Lock the Look".

Writes the formula to /output/entry.txt, or to the path given as
argv[1] when one is provided. Standard library only, deterministic:
the same text every run.
"""

import os
import sys

ENTRY = """LOCK THE LOOK: 3 CARDS
Fill brackets once. Paste Card 1 verbatim every prompt; edit only Card 2.
1 CHARACTER (never retype)
"[Name], [age], [face shape, eyes, skin], [hair color/length/style], wearing [outfit, hex #______], [signature item]. Same face/hair/outfit every shot; no new clothes or hairstyle."
Save one hero image, face to camera. Reference every clip to it, never the last clip.
2 SHOT
"Card 1 + [place], [one action], [close-up/medium/wide, still/slow push-in], [soft window light], photorealistic, sharp focus, 9:16. No text, watermark or extra people."
One action per clip, 5-8s. Two actions is where faces melt.
3 SOUND + LIPS
Line first, 12 words max. Voice audio before video: same voice/settings, save the voice ID. Generate face-to-camera, mouth visible, then lip-sync to that audio. No head turns or hands over mouth while speaking.
REJECT: face/outfit changed? Delete, regenerate from hero image, cut scene words fighting Card 1. Describing drift harder worsens it.
"""


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
