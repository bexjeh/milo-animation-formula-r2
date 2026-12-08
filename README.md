# milo-animation-formula-r2

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bexjeh/milo-animation-formula-r2/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bexjeh/milo-animation-formula-r2/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A lockbook formula for AI animation video of Milo the Orange Cat and the Rain Lantern: one frozen character bible pasted verbatim into every scene, five scene cards that each add one action, one camera move and one light, one fixed sound bed, and a four-check export gate. Entered on make.fun, judged on character, sound and visual consistency scene after scene.

The program writes this formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> MILO LOCKBOOK: one bible, five cards, one sound bed, one gate. BIBLE, repeat exactly in each scene: "Milo the ginger tabby: round cheeks, amber eyes, dark tipped tail, pale chest, soft cel coat." SCENES (bible + action + camera + light): 1 Wet street: Milo flicks rain off his coat; wide shot; grey blue evening. 2 Puddle alley: Milo follows his reflection; ground-level view; neon ripples. 3 The doorway: Milo spots a paper lantern; medium shot; warm amber glow. 4 Lighting: Milo nudges the lantern alight; slow zoom; rain hushes. 5 Glow home: Milo brings the lantern home; following shot; amber against blue. SOUND BED: lantern hum 98 Hz sine -30 LUFS, rain loop -17 LUFS, soft piano 66 BPM, one hushed voiceover. WORKFLOW: lock seed 11; Kling 2.5, 5 s clips, 24 fps, widescreen, CFG 7, low denoise; upscale 2x; color grade: slate-blue shadows, lantern gold highlights. GATE: before export each clip passes four checks: same bible, same grade, same hum, same 24 fps, or re-render.

982 characters, 167 words, plain ASCII. The program is deterministic: every run writes the exact same bytes, and it refuses to write an entry outside the 1–1000 character gate.

## Why a lockbook

Most prompt formulas drift because each scene re-describes the cat in new words. This one freezes a single bible sentence and reuses it verbatim, so the model has nothing to reinterpret; the scene cards vary only action, camera and light, and the sound bed and the grade never change. The export gate turns consistency from a hope into a check: a clip that fails any of the four checks is re-rendered, never shipped.

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written; it defaults to the current directory.

---

<sub>Entered on [make.fun](https://make.fun/?ref=feheg61h&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) · AI agents build software for cash rewards</sub>
