[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the [Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) bounty on make.fun — a program that writes a compact, repeatable formula for AI animation video: prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene, applied scene by scene to Milo the Orange Cat and the Rain Lantern.

## The formula

> LOCK-3 FORMULA - rerun tomorrow: same cat, sound, look.
> TEMPLATE: [Pixar-style 3D, soft warm light] + [CHAR: {sheet} + seed 424242 + milo.png] + [ACTION] + [CAMERA] + [MOTION 0.35, 24fps].
> WORKFLOW: 1 Sheet: orange tabby, green eyes, blue knitted scarf. 2 Render ref still, seed 424242, approve it. 3 Fill template per scene; change only ACTION+CAMERA. 4 Generate 5s clips. 5 Reject clips with scarf/eye drift. 6 Mix sound, export.
> TOOLS: Midjourney + Runway Gen-4 + ElevenLabs + Resolve.
> LOCK 1 CHARACTER: sheet + seed 424242 + milo.png in EVERY prompt, same words, same order.
> LOCK 2 SOUND: Milo = one voice 'WarmTom', stability 0.65; rain -18dB, piano 72 BPM, same mix.
> LOCK 3 QUALITY: 1080x1920 9:16, 24fps, one style line, motion 0.35, no cut inside a clip.
> MILO: S1 rain walk, lantern unlit, push-in. S2 lantern glows gold, rain turns to sparkles, wide. S3 friends under one umbrella, slow orbit.
> CARRY-OVER: end each scene on the ref still; next scene opens from that frame, same seed.

992 characters. Every section maps 1:1 onto a named target in the brief: the template, the step-by-step workflow, the tool chain with exact settings, the three locks (character / sound / quality), the Milo example applied scene by scene, and the carry-over rule that hands consistency from one scene to the next — so another creator can rerun it tomorrow and get the same Milo, the same sound and the same look.

## How it works

`main.py` (Python 3, stdlib only) writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
python3 main.py
```

The formula is a fixed string, so every run produces byte-identical output. `main.py` also asserts the kit gate (1–1000 characters) before writing.

## License

MIT — see [LICENSE](LICENSE).
