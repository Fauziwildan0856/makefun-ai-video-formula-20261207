"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3, stdlib only. The text is a fixed
string, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "LOCK-3 FORMULA - rerun tomorrow: same cat, sound, look.\n"
    "TEMPLATE: [Pixar-style 3D, soft warm light] + [CHAR: {sheet} + seed 424242 + milo.png] + [ACTION] + [CAMERA] + [MOTION 0.35, 24fps].\n"
    "WORKFLOW: 1 Sheet: orange tabby, green eyes, blue knitted scarf. 2 Render ref still, seed 424242, approve it. 3 Fill template per scene; change only ACTION+CAMERA. 4 Generate 5s clips. 5 Reject clips with scarf/eye drift. 6 Mix sound, export.\n"
    "TOOLS: Midjourney + Runway Gen-4 + ElevenLabs + Resolve.\n"
    "LOCK 1 CHARACTER: sheet + seed 424242 + milo.png in EVERY prompt, same words, same order.\n"
    "LOCK 2 SOUND: Milo = one voice 'WarmTom', stability 0.65; rain -18dB, piano 72 BPM, same mix.\n"
    "LOCK 3 QUALITY: 1080x1920 9:16, 24fps, one style line, motion 0.35, no cut inside a clip.\n"
    "MILO: S1 rain walk, lantern unlit, push-in. S2 lantern glows gold, rain turns to sparkles, wide. S3 friends under one umbrella, slow orbit.\n"
    "CARRY-OVER: end each scene on the ref still; next scene opens from that frame, same seed."
)

# Gate from the kit: entry.txt must be UTF-8 text of 1 to 1000 characters.
MAX_CHARS = 1000
assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
