"""A dense, reusable formula for keeping one animated character locked."""

import os

ENTRY = (
    "1 LOCK: Pip\u2014round teal fox, cream muzzle/belly, amber eyes, left-ear notch, "
    "rust scarf, stubby legs; palette teal/cream/rust. Sheet: front/side/back/6 expressions; "
    "paste verbatim in every prompt.\n"
    "2 SHOT: [LOCK]+[one action/emotion]+[place/props]+[lens/camera move]+warm key light, "
    "matte 3D storybook; negative: extra limbs, new clothes, text, morphing.\n"
    "3 CONTINUITY: fixed seed+reference image (strength 0.75; LoRA/adapter if supported), "
    "wardrobe/props/background plate; start from prior last frame, match eyeline/direction, "
    "cut on action.\n"
    "4 SOUND: one cloned voice\u2014bright childlike alto, slight lisp, 150wpm. Record dialogue "
    "first, animate to waveform, lip-sync close-ups; piano/room tone -18dB under voice, "
    "SFX on contact only.\n"
    "5 QC/EXPORT: verify face/scarf/notch per frame; denoise/deflicker, upscale 2x, "
    "interpolate 24fps; export 1080x1920 H.264, -14 LUFS.\n"
    "6 FIX: drift\u2192raise reference/LoRA, lower motion; stiff lips\u2192short lines, front "
    "angle; noisy background\u2192reuse plate + blur."
)


def main() -> None:
    assert len(ENTRY) <= 1000, f"over the 1000-character limit: {len(ENTRY)}"
    for anchor in ("LOCK", "SHOT", "CONTINUITY", "SOUND", "QC/EXPORT", "FIX"):
        assert anchor in ENTRY, f"missing section: {anchor}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
