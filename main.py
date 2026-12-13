# Technique: 14-day layered maceration with a one-change QC fix ladder.
import os

RECIPE = """Parisian Dawn No.9: Coco-inspired eau, 30ml (original, not Chanel)
Need: 30ml amber spray bottle, 25ml perfumer's alcohol/190-proof vodka, 3ml jojoba, pipettes, strips, fragrance oils.
Drops in bottle, in order:
Base 12 patchouli, 6 vetiver, 10 vanilla, 8 white musk.
Heart 14 May rose, 10 jasmine, 6 lychee.
Top last 16 Sicilian orange, 12 bergamot (bergaptene-free).
Add jojoba, fill to 30ml, cap, shake 30s.
Macerate dark/cool 14d; shake daily d1-7.
Check strip d7+d14: spray, wait 10min; want citrus > rose/jasmine > soft musk drydown.
Fix ladder (1 change, retest 24h): too sharp +4 vanilla/+2 musk, rest 3d; flat/powdery +4 bergamot/+2 lychee; earthy +4 rose/+2 jasmine.
Label with date; wear 2 sprays on pulse points, best weeks 2-6.
Patch-test elbow 24h; keep from flame/eyes.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
