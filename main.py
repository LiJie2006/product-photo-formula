"""Entry for the make.fun bounty "The Product Photo Prompt Formula" ($2)."""

import os

LINE = (
    'Formula: "[product] on [surface], [lighting] light from the [direction], '
    '[background color] seamless background, shot at [angle], '
    '[one prop that shows scale], ultra-clean e-commerce style, no text, no hands." '
    'Example: "Matte black water bottle on wet slate, soft window light from the left, '
    'charcoal seamless background, 45-degree angle, one ice cube beside it for scale, '
    'ultra-clean e-commerce style, no text, no hands."'
)


def main() -> None:
    """Print the entry line and write it to entry.txt when an output dir is set."""
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
