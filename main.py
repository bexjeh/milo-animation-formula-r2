import os

ENTRY = '''MILO LOCKBOOK: one bible, five cards, one sound bed, one gate. BIBLE, repeat exactly in each scene: "Milo the ginger tabby: round cheeks, amber eyes, dark tipped tail, pale chest, soft cel coat." SCENES (bible + action + camera + light): 1 Wet street: Milo flicks rain off his coat; wide shot; grey blue evening. 2 Puddle alley: Milo follows his reflection; ground-level view; neon ripples. 3 The doorway: Milo spots a paper lantern; medium shot; warm amber glow. 4 Lighting: Milo nudges the lantern alight; slow zoom; rain hushes. 5 Glow home: Milo brings the lantern home; following shot; amber against blue. SOUND BED: lantern hum 98 Hz sine -30 LUFS, rain loop -17 LUFS, soft piano 66 BPM, one hushed voiceover. WORKFLOW: lock seed 11; Kling 2.5, 5 s clips, 24 fps, widescreen, CFG 7, low denoise; upscale 2x; color grade: slate-blue shadows, lantern gold highlights. GATE: before export each clip passes four checks: same bible, same grade, same hum, same 24 fps, or re-render.'''


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
