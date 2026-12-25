"""The other README art: the two paths (how I work) and the link chips.

Panels and chips are drawn in the night palette on purpose, so one file reads
the same on GitHub's light and dark themes.

    python build_parts.py ../assets   (run via build.sh)
"""
import math
import os
import sys

from scene import DIM, DUSK, HOT, LAND, MOON, OCEAN, SODIUM, SPACE, rng
from textpath import GlyphBook, text_el


BOOK = None


def T(text, x, y, size, wght=600, wdth=100, tracking=0.0, anchor="start", fill=MOON):
    return BOOK.text(text, x, y, size, wght, wdth, tracking, anchor, f'fill="{fill}"', flush=anchor == "start")


PATHS = [
    ("How a change reaches production", "Observed end to end with the LGTM stack and ELK.", [
        ("Build", ["Jenkins, GitHub Actions"]),
        ("Verify", ["Image scan, provenance"]),
        ("Deliver", ["ArgoCD, Helm"]),
        ("Run", ["AKS, ACK, Terraform"]),
    ]),
    ("The data path, end to end", "Orchestrated with Airflow, observed with Prometheus, Grafana and ELK.", [
        ("Ingest", ["Kafka, Debezium CDC"]),
        ("Process", ["Spark, dbt"]),
        ("Store", ["Iceberg, BigQuery"]),
        ("Serve", ["Trino, ClickHouse"]),
    ]),
]

ALT_PATHS = (
    "Two paths I work on. How a change reaches production: Build with Jenkins and GitHub Actions, "
    "Verify with image scans and provenance, Deliver with ArgoCD and Helm, Run on AKS and ACK with "
    "Terraform; observed end to end with the LGTM stack and ELK. The data path, end to end: Ingest "
    "with Kafka and Debezium CDC, Process with Spark and dbt, Store in Iceberg and BigQuery, Serve "
    "with Trino and ClickHouse; orchestrated with Airflow, observed with Prometheus, Grafana and ELK.")


def town(x, y, seed, r=15, n=16, dot=3.0, last=False):
    """A station drawn as a small town at night: a few lit dots and a glow."""
    rand = rng(seed)
    pts = []
    tries = 0
    while len(pts) < n and tries < 400:
        tries += 1
        a = rand() * 2 * math.pi
        d = r * math.sqrt(rand()) * (0.35 + 0.65 * rand())
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * 0.85
        if all(math.hypot(px - qx, py - qy) > dot * 1.25 for qx, qy, _ in pts):
            pts.append((px, py, 1 - d / r))
    core = [p for p in pts if p[2] > 0.6]
    rest = [p for p in pts if p[2] <= 0.6]
    g = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.9:.0f}" fill="url(#glow)"/>']
    for op, group in ((0.55, [p for p in rest if p[2] < 0.3]), (0.85, [p for p in rest if p[2] >= 0.3])):
        if group:
            g.append(f'<path stroke="{SODIUM}" stroke-opacity="{op}" stroke-width="{dot}" stroke-linecap="round" d="'
                     + "".join(f"M{px:.1f} {py:.1f}h0" for px, py, _ in group) + '"/>')
    if core:
        g.append(f'<path stroke="{HOT}" stroke-width="{dot + 0.3:.1f}" stroke-linecap="round" d="'
                 + "".join(f"M{px:.1f} {py:.1f}h0" for px, py, _ in core) + '"/>')
    return "".join(g)


def defs(W, H, rx):
    return (f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{SODIUM}" stop-opacity=".32"/>'
            f'<stop offset=".4" stop-color="{SODIUM}" stop-opacity=".09"/><stop offset="1" stop-color="{SODIUM}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="pn"><rect width="{W}" height="{H}" rx="{rx}"/></clipPath></defs>')


def paths_desktop(variant):
    """dark: no panel, flush with the text column; light: a night panel."""
    global BOOK
    BOOK = GlyphBook()
    panel = variant == "light"
    W, H, rx = 1200, (600 if panel else 548), 20
    m = 64 if panel else 0
    top0 = 0 if panel else -26
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{ALT_PATHS}">',
         f"<title>{ALT_PATHS}</title>", defs(W, H, rx)]
    if panel:
        o.append(f'<g clip-path="url(#pn)"><rect width="{W}" height="{H}" fill="{SPACE}"/>')
    step = (W - 2 * m) / 4 + (4 if panel else 6)
    cols = [m + k * step for k in range(4)]
    for i, (title, note, stages) in enumerate(PATHS):
        top = top0 + (0 if i == 0 else 300)
        o.append(T(title, m, top + 76, 30, 650, 112, -0.01, fill=MOON)[0])
        y = top + 134
        dx = 16  # station sits just right of the column edge; its glow stays inside the art
        o.append(f'<path d="M{cols[0] + dx:.0f} {y}H{min(W - m, cols[-1] + dx + 200):.0f}" stroke="{SODIUM}" stroke-opacity=".42" stroke-width="1.5" stroke-dasharray="3 5"/>')
        for k, (stage, tools) in enumerate(stages):
            x = cols[k]
            o.append(town(x + dx, y, 31 + i * 17 + k * 5, r=16, n=17, dot=3.1))
            o.append(T(stage, x, y + 58, 26, 600, 100, fill=MOON)[0])
            o.append(T(tools[0], x, y + 90, 21, 450, 100, fill=DUSK)[0])
        o.append(T(note, m, top + 266, 19, 450, 100, fill=DIM)[0])
        if i == 0:
            o.append(f'<path d="M{m} {top + 300}H{W - m}" stroke="{LAND}" stroke-width="1"/>')
    if panel:
        o.append("</g>")
    o.append("</svg>")
    svg = "".join(o)
    return svg.replace("<defs>", "<defs>" + BOOK.defs(), 1)


def paths_mobile():
    global BOOK
    BOOK = GlyphBook()
    W, H, rx = 800, 1360, 28
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{ALT_PATHS}">',
         f"<title>{ALT_PATHS}</title>", defs(W, H, rx),
         f'<g clip-path="url(#pn)"><rect width="{W}" height="{H}" fill="{SPACE}"/>']
    for i, (title, note, stages) in enumerate(PATHS):
        top = 0 if i == 0 else 680
        o.append(T(title, 52, top + 86, 38, 650, 110, -0.01, fill=MOON)[0])
        x = 104
        ys = [top + 176 + k * 112 for k in range(4)]
        o.append(f'<path d="M{x} {ys[0]}V{ys[-1]}" stroke="{SODIUM}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="4 6"/>')
        for k, (stage, tools) in enumerate(stages):
            y = ys[k]
            o.append(town(x, y, 31 + i * 17 + k * 5, r=19, n=18, dot=3.8))
            o.append(T(stage, x + 62, y - 4, 34, 600, 100, fill=MOON)[0])
            o.append(T(" ".join(tools), x + 62, y + 36, 28, 450, 100, fill=DUSK)[0])
        # notes wrap on mobile
        words = note.split(" ")
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 40:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        for j, line in enumerate(lines):
            o.append(T(line, 52, top + 600 + j * 36, 26, 450, 100, fill=DIM)[0])
        if i == 0:
            o.append(f'<path d="M52 {top + 676}H{W - 52}" stroke="{LAND}" stroke-width="1.5"/>')
    o.append("</g></svg>")
    svg = "".join(o)
    return svg.replace("<defs>", "<defs>" + BOOK.defs(), 1)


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

    save("paths-dark.svg", paths_desktop("dark"))
    save("paths-light.svg", paths_desktop("light"))
    save("paths-mobile.svg", paths_mobile())
    for key, label, solid in CHIPS:
        svg, w = chip(label, solid)
        save(f"chip-{key}.svg", svg)
