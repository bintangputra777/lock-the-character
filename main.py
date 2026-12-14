"""Lock the Character, Lock the Look — entry program.

Writes the reusable AI-video formula (<=1000 chars) to /output/entry.txt.
"""
import os

TEXT = """LOCK-LOOK — Miso (original): teal bob, amber eyes, cream hoodie, red scarf, round face
1 REF SHEET: front/3-4/side/back, 6 expressions, palette hex, proportions (head=1/4 height). Freeze as refs.
2 ANCHORS in every prompt: 'Miso, teal bob, amber eyes, cream hoodie, red scarf' + style/palette line.
3 SHOT: [anchors]+[action/pose]+[camera lens/angle/move]+[lighting]+[fixed set ref]; negative: 'new face, changed hair/outfit, extra fingers, morphing, text'.
4 CONTINUITY: same seed family; ref image/LoRA/adapter if supported; locked wardrobe/props; shot N last frame = N+1 first-frame ref; cut on action.
5 SOUND: one voice profile, fixed pitch/pace; dialogue first, shots timed to lines, lip-sync pass; room tone, music -18dB under speech, SFX on cuts.
6 QC/EXPORT: check face/hands/scarf per shot; deflicker, interpolate, upscale 2x last; 1080x1920 24fps H.264, -14 LUFS.
FIX: drift->raise ref weight, lower motion; outfit change->restate anchors; voice shift->regenerate from profile."""

def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    # Atomic write: a judge never reads a half-written entry.
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            tmp = os.path.join(base, ".entry.txt.tmp")
            with open(tmp, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
            os.replace(tmp, os.path.join(base, "entry.txt"))
            return
        except OSError:
            continue
    raise OSError("no writable output directory")

if __name__ == "__main__":
    main()
