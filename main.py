import os

ENTRY = '''MILO LOCKBOOK: one bible, five cards, one sound bed, one gate. BIBLE, repeat exactly in each scene: "Milo the ginger tabby: round cheeks, amber eyes, soft cel coat, dark tipped tail, pale chest." SCENES (bible + move + lens + glow): 1 First rain: Milo flicks rain off his coat; wide shot; grey blue evening. 2 Rain alley: Milo follows his reflection; ground-level view; neon ripples. 3 The doorway: Milo notices a paper lantern; medium shot; honeyed glow. 4 Kindling: Milo taps the paper lantern alight; slow zoom; rain hushes. 5 Last walk: Milo brings the lantern home; following shot; amber against blue. SOUND BED: lantern hum 98 Hz sine -32 LUFS, rain loop -17 LUFS, soft piano 66 BPM, one hushed voiceover. WORKFLOW: lock seed 11; Kling 2.5, 6-second clips, 24 fps, widescreen, CFG 7, low denoise; upscale 2x; color grade: slate-blue darks, lantern gold sheen. GATE: before export each clip passes four checks: same bible, same grade, same hum, same 24 fps, or re-render.'''


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
