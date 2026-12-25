"""The link chips under the README intro.

Chips are drawn in the night palette on purpose, so one file reads the same
on GitHub's light and dark themes.

    python build_parts.py ../assets   (run via build.sh)
"""
import os
import sys

from scene import MOON, OCEAN, SODIUM, SPACE
from textpath import text_el


CHIPS = [
    ("portfolio", "Portfolio", True),
    ("linkedin", "LinkedIn", False),
    ("email", "Email", False),
    ("resume-devops", "DevOps résumé", False),
    ("resume-data", "Data résumé", False),
]


def chip(label, solid):
    size, h, padx = 15, 40, 18
    _, w = text_el(label, 0, 0, size, 600, 104, 0.0)
    W = round(w + padx * 2)
    fill = SODIUM if solid else OCEAN
    stroke = "none" if solid else "rgba(163,177,200,.34)"
    color = SPACE if solid else MOON
    el, _ = text_el(label, W / 2, 25.4, size, 600, 104, 0.0, "middle", f'fill="{color}"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{label}">'
            f"<title>{label}</title>"
            f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="8" fill="{fill}" stroke="{stroke}"/>{el}</svg>'), W


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)

    def save(name, svg):
        with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(svg)
        print(name, round(len(svg.encode()) / 1024, 1), "KB")

    for key, label, solid in CHIPS:
        svg, w = chip(label, solid)
        save(f"chip-{key}.svg", svg)
