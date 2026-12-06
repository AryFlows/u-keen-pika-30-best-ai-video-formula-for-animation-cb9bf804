import os

TEXT = """ANCHOR-3 LOCK — same Milo, every rerun.

LOCKS (paste verbatim):
1 CHARACTER: 3-pose ref sheet + "Milo, tiny orange tabby, big emerald eyes, cobalt scarf, Pixar-style 3D", seed 42137, ref weight 0.85, sheet on every scene.
2 SOUND: Voice Milo-01 (warm kitten, +2 pitch) for all meows; rain -18dB, piano 72BPM C-major, duck -6dB under voice.
3 QUALITY: 9:16 1080x1920, 24fps, motion 5/10, denoise 0.6, 2x upscale, 3200K warm key, one style.

CHAIN: last frame of each clip becomes next clip's first frame; seed +10/scene. Edit only the ACTION line.

SCENES (5s each):
S1 HOOK 0-2s: wet-whisker close-up, thunder crack, Milo eyes camera; push-in, rain walk, lantern dark.
S2: match-cut, lantern blooms gold, rain to glitter, 30° orbit, piano in.
S3: friends under one big umbrella, shared glow, pull-back; final frame mirrors S1, dry and smiling — loop.

Export H.264, -14 LUFS. Locks + chained frames carry Milo, voice and look across scenes, zero drift."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
