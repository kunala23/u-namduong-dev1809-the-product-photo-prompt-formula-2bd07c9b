"""Write the product-photo prompt formula entry deterministically."""

import os

ENTRY = (
    "FORMULA (swap only brackets): Square 1:1 studio e-commerce photo of "
    "[product + material/color], centered, filling 75% of frame, on [matte "
    "surface]; lighting: large softbox upper-left, bounce card right, soft "
    "shadow; background: seamless [white/pastel] sweep, no props; camera: "
    "[45-degree/eye-level/top-down], 85mm lens, f/8, tack-sharp; style: clean "
    "premium catalogue, true colors, photorealistic. No hands, text, logos, "
    "clutter, glare, distortion.\n"
    "EXAMPLE: Square 1:1 studio photo of a 350ml matte sage ceramic mug, centered, "
    "75% of frame, on matte white surface; softbox upper-left, bounce card "
    "right, soft shadow; seamless white sweep; 45-degree angle, 85mm, f/8, "
    "tack-sharp glaze; clean premium catalogue, true colors, photorealistic. "
    "No hands, text, logos, clutter, glare."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
