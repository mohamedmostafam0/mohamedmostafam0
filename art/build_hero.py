"""Hero SVGs for the profile README: the night side, lit where the story is.

Same world as the portfolio's "Night side" hero: an orthographic globe at night,
land as dim dots, and sodium-amber lights only where a platform runs.
Three files: hero-dark (transparent, melts into GitHub's dark page),
hero-light (the same view as a night panel), hero-mobile (portrait, bigger type,
picked by the README's max-width source). The story plays once on load;
base styles are the final frame, so reduced motion shows it finished.

    python build_hero.py ../assets   (run via build.sh)
"""
import os
import sys

from scene import (DUSK, HOT, LAND_DOT, MOON, RIM, SODIUM, SPACE, TEXT, Globe,
                   cluster_dots, load_land, stars)
from textpath import GlyphBook

ALT = ("Mohamed Mostafa, DevOps Engineer at Velents AI. A night-side view of Earth from orbit: "
       "city lights mark Frankfurt, where the platform ran on AWS; a dashed arc carries 100+ "
       "services to Azure in Sweden, the prod and test clusters; and Riyadh is lit as the "
       "in-Kingdom deployment on Alibaba Cloud. White pips mark Cairo and Dubai.")

TOTAL = 5.6  # seconds of the one-time story


BOOK = None


def T(text, x, y, size, wght=600, wdth=100, tracking=0.0, anchor="start", fill=MOON, halo=None, cls="", flush=False):
    attrs = f'fill="{fill}"' + (f' class="{cls}"' if cls else "")
    return BOOK.text(text, x, y, size, wght, wdth, tracking, anchor, attrs,
                     halo=halo, halo_px=size * 0.2 if halo else 0, flush=flush)


def dots_paths(dots, color, width, boost=0.0):
    """Round-capped zero-length segments, one path per brightness bucket."""
    buckets = {}
    for x, y, b in dots:
        k = min(4, max(1, round(b * 4)))
        buckets.setdefault(k, []).append(f"M{x:.1f} {y:.1f}h0")
    return "".join(
        f'<path d="{"".join(segs)}" stroke="{color}" stroke-opacity="{min(1, k / 4 + boost):.2f}" '
        f'stroke-width="{width}" stroke-linecap="round"/>'
        for k, segs in sorted(buckets.items()))


def story_css():
    def p(t):
        return f"{min(100, max(0, t / TOTAL * 100)):.1f}%"

    css = f"""
.a{{animation-duration:{TOTAL}s;animation-timing-function:cubic-bezier(.16,1,.3,1);animation-fill-mode:both}}
.fra{{opacity:.26;animation-name:fra}}
@keyframes fra{{0%{{opacity:0}}{p(0.9)},{p(3.3)}{{opacity:1}}{p(4.1)},100%{{opacity:.26}}}}
.swe{{animation-name:swe}}
@keyframes swe{{0%,{p(2.0)}{{opacity:0}}{p(3.1)},100%{{opacity:1}}}}
.ruh{{animation-name:ruh}}
@keyframes ruh{{0%,{p(4.7)}{{opacity:0}}{p(5.5)},100%{{opacity:1}}}}
.arc{{opacity:0;stroke-dasharray:1;animation-name:arc}}
@keyframes arc{{0%,{p(1.0)}{{opacity:1;stroke-dashoffset:1}}{p(1.9)},{p(3.4)}{{opacity:1;stroke-dashoffset:0}}{p(4.0)},100%{{opacity:0;stroke-dashoffset:0}}}}
.ghost{{animation-name:ghost}}
@keyframes ghost{{0%,{p(3.4)}{{opacity:0}}{p(4.0)},100%{{opacity:1}}}}
.arcl{{animation-name:arcl}}
@keyframes arcl{{0%,{p(1.8)}{{opacity:0}}{p(2.3)},100%{{opacity:1}}}}
.flow{{opacity:0;animation:flow {TOTAL}s linear both,run 1.2s linear infinite}}
@keyframes flow{{0%,{p(1.4)}{{opacity:0}}{p(1.8)},{p(3.2)}{{opacity:1}}{p(3.7)},100%{{opacity:0}}}}
@keyframes run{{to{{stroke-dashoffset:-.1}}}}
.stamp{{opacity:0;transform-box:fill-box;transform-origin:center;animation-name:stamp}}
@keyframes stamp{{0%,{p(4.25)}{{opacity:0;transform:scale(6)}}{p(4.45)}{{opacity:.45}}{p(5.1)}{{opacity:.9;transform:scale(1)}}{p(5.7)},100%{{opacity:0;transform:scale(1)}}}}
.lf{{animation-name:lf}}
@keyframes lf{{0%,{p(0.4)}{{opacity:0}}{p(1.0)},100%{{opacity:1}}}}
.ls{{animation-name:ls}}
@keyframes ls{{0%,{p(2.5)}{{opacity:0}}{p(3.1)},100%{{opacity:1}}}}
.lr{{animation-name:lr}}
@keyframes lr{{0%,{p(5.0)}{{opacity:0}}{p(5.6)},100%{{opacity:1}}}}
.pulse{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pulse 4.2s cubic-bezier(.16,1,.3,1) {TOTAL}s 3 forwards}}
.pulse.d{{animation-delay:{TOTAL + 0.4}s}}
@keyframes pulse{{0%{{opacity:.6;transform:scale(.12)}}100%{{opacity:0;transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{.a,.flow,.pulse,.stamp{{animation:none!important}}}}
"""
    return "".join(line.strip() for line in css.splitlines())


LAYOUTS = {
    "desktop": dict(
        W=1200, H=680, land="land_48_8.json", globe=(1040, 780, 700),
        name=(64, 152, 232, 84), role=(64, 292, 29), lab=22, dot=2.6, sodium_w=3.2,
        cluster_r=46, pulse_r=58, stars=70, fade_b=(590, 680), fade_r=(1125, 1200), rx=20,
        labels=dict(
            fra=("end", -16, -6), swe=("start", 22, -3), ruh=("middle", -22, 46),
            cai=("end", -16, 7), dxb=("middle", 0, -18), arc=("end", -14, -12)),
    ),
    "mobile": dict(
        W=800, H=1120, land="land_48_8_m.json", globe=(565, 1262, 900),
        name=(52, 146, 246, 102), role=(54, 314, 37), lab=31, dot=3.6, sodium_w=4.2,
        cluster_r=60, pulse_r=74, stars=46, fade_b=(1040, 1120), fade_r=(760, 800), rx=28,
        labels=dict(
            fra=("start", -6, -26), swe=("start", 26, -4), ruh=("middle", -30, 60),
            cai=("end", -20, 10), dxb=("middle", 6, -24), arc=("end", -18, -10)),
    ),
}


def hero(variant):
    global BOOK
    BOOK = GlyphBook()
    L = LAYOUTS["mobile" if variant == "mobile" else "desktop"]
    panel = variant in ("light", "mobile")
    W, H = L["W"], L["H"]
    G = Globe(load_land(L["land"]), *L["globe"], (0, 0, W, H))
    cx, cy, R = G.cx, G.cy, G.R
    lab = L["lab"]
    note = round(lab * 0.86)

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{ALT}">',
         f"<title>{ALT}</title>",
         "<style>" + story_css() + "</style>",
         "<defs>"]
    o.append(f'<radialGradient id="atm" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{R * 1.10:.0f}">'
             f'<stop offset="{0.985 / 1.10:.3f}" stop-color="{RIM}" stop-opacity=".36"/>'
             f'<stop offset="{1.02 / 1.10:.3f}" stop-color="{RIM}" stop-opacity=".12"/>'
             f'<stop offset="1" stop-color="{RIM}" stop-opacity="0"/></radialGradient>')
    o.append(f'<radialGradient id="sea" gradientUnits="userSpaceOnUse" cx="{cx - R * 0.35:.0f}" cy="{cy - R * 0.55:.0f}" r="{R * 1.2:.0f}">'
             f'<stop offset="0" stop-color="#13233F"/><stop offset="1" stop-color="#0B162B"/></radialGradient>')
    o.append(f'<radialGradient id="limb" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{R}">'
             f'<stop offset=".55" stop-color="#fff"/><stop offset=".9" stop-color="#a0a0a0"/><stop offset="1" stop-color="#505050"/></radialGradient>')
    o.append(f'<mask id="lm" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#limb)"/></mask>')
    fb, fr = L["fade_b"], L["fade_r"]
    o.append(f'<linearGradient id="fb" gradientUnits="userSpaceOnUse" x1="0" y1="{fb[0]}" x2="0" y2="{fb[1]}"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>')
    o.append(f'<linearGradient id="fr" gradientUnits="userSpaceOnUse" x1="{fr[0]}" y1="0" x2="{fr[1]}" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>')
    o.append(f'<mask id="eb" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#fb)"/></mask>')
    o.append(f'<mask id="er" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#fr)"/></mask>')
    o.append(f'<clipPath id="disc"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
    o.append(f'<radialGradient id="glow"><stop offset="0" stop-color="{SODIUM}" stop-opacity=".38"/>'
             f'<stop offset=".35" stop-color="{SODIUM}" stop-opacity=".12"/><stop offset="1" stop-color="{SODIUM}" stop-opacity="0"/></radialGradient>')
    if panel:
        o.append(f'<clipPath id="pn"><rect width="{W}" height="{H}" rx="{L["rx"]}"/></clipPath>')
    o.append("</defs>")
    if panel:
        o.append(f'<g clip-path="url(#pn)"><rect width="{W}" height="{H}" fill="{SPACE}"/>')

    # stars, outside the globe only
    st = stars((10, 10, W - 10, H - 10), (cx, cy, R), L["stars"], 11)
    o.append(f'<g fill="{MOON}">' + "".join(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" opacity="{a:.2f}"/>' for x, y, r, a in st) + "</g>")

    # the globe, dissolving into the page at the bottom and right edges
    o.append('<g mask="url(#eb)"><g mask="url(#er)">')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 1.10:.0f}" fill="url(#atm)"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#sea)"/>')
    o.append(f'<path clip-path="url(#disc)" fill="none" stroke="#96AFD7" stroke-opacity=".07" d="{G.graticule_path()}"/>')
    lp, sp = G.land_path()
    o.append(f'<path mask="url(#lm)" fill="none" stroke="{LAND_DOT}" stroke-width="{L["dot"]}" stroke-linecap="round" '
             f'stroke-dasharray="0 {sp:.3f}" d="{lp}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 0.5}" fill="none" stroke="{RIM}" stroke-opacity=".4"/>')
    o.append("</g></g>")

    # the migration route: drawn once, then left as a dashed trace
    arc_d, arc_pts = G.arc_path("fra", "swe", lift=0.5)
    o.append(f'<path class="a ghost" d="{arc_d}" fill="none" stroke="{SODIUM}" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="3 5"/>')
    o.append(f'<path class="a arc" pathLength="1" d="{arc_d}" fill="none" stroke="{SODIUM}" stroke-opacity=".65" stroke-width="1.6"/>')

    # city lights
    for pid, seed in (("fra", 3), ("swe", 1), ("ruh", 2)):
        (X, Y), dots = cluster_dots(G, pid, L["cluster_r"], seed * 101 + 7)
        warm = [(x, y, b) for x, y, b, hot, _ in dots if not hot]
        hot = [(x, y, 1.0) for x, y, b, h, _ in dots if h]
        o.append(f'<g class="a {pid}"><circle cx="{X:.1f}" cy="{Y:.1f}" r="{L["cluster_r"] * 1.9:.0f}" fill="url(#glow)"/>'
                 + dots_paths(warm, SODIUM, L["sodium_w"]) + dots_paths(hot, HOT, L["sodium_w"] + 0.2) + "</g>")

    # services in flight along the route (during the story only)
    o.append(f'<path class="flow" pathLength="1" d="{arc_d}" fill="none" stroke="#FFF4DE" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="0 .05"/>')

    rx_, ry_ = G.place("ruh")
    sx, sy = G.place("swe")
    o.append(f'<circle class="a stamp" cx="{rx_:.1f}" cy="{ry_:.1f}" r="12" fill="none" stroke="{SODIUM}" stroke-width="1.5" vector-effect="non-scaling-stroke"/>')
    for (px, py), extra in (((sx, sy), ""), ((rx_, ry_), " d")):
        o.append(f'<circle class="pulse{extra}" cx="{px:.1f}" cy="{py:.1f}" r="{L["pulse_r"]}" fill="none" stroke="{SODIUM}" stroke-width="1.2" vector-effect="non-scaling-stroke"/>')

    # home: Cairo and Dubai
    pip = 4 if variant != "mobile" else 5.5
    for pid in ("cai", "dxb"):
        X, Y = G.place(pid)
        o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{pip}" fill="{MOON}"/>'
                 f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{pip * 2.3:.1f}" fill="none" stroke="{MOON}" stroke-opacity=".35"/>')

    # labels
    lb = L["labels"]

    def at(pid, key=None):
        X, Y = G.place(pid)
        a, dx, dy = lb[key or pid]
        return a, X + dx, Y + dy

    out = []
    a, x, y = at("fra")
    e, _ = T("AWS, Frankfurt", x, y, lab, 600, 100, anchor=a, fill=DUSK, halo=SPACE)
    out.append(f'<g class="a lf">{e}</g>')
    a, x, y = at("swe")
    e1, _ = T("Azure, Sweden", x, y, lab, 600, 100, anchor=a, fill=MOON, halo=SPACE)
    e2, _ = T("prod and test clusters", x, y + note + 7, note, 450, 100, anchor=a, fill=DUSK, halo=SPACE)
    out.append(f'<g class="a ls">{e1}{e2}</g>')
    a, x, y = at("ruh")
    e1, _ = T("Alibaba Cloud, Riyadh", x, y, lab, 600, 100, anchor=a, fill=MOON, halo=SPACE)
    e2, _ = T("in-Kingdom deployment", x, y + note + 8, note, 450, 100, anchor=a, fill=DUSK, halo=SPACE)
    out.append(f'<g class="a lr">{e1}{e2}</g>')
    a, x, y = at("cai")
    out.append(T("Cairo", x, y, note, 500, 100, anchor=a, fill=TEXT, halo=SPACE)[0])
    a, x, y = at("dxb")
    out.append(T("Dubai", x, y, note, 500, 100, anchor=a, fill=TEXT, halo=SPACE)[0])
    ax, ay = arc_pts[len(arc_pts) // 2]
    a, dx, dy = lb["arc"]
    e, _ = T("100+ services", ax + dx, ay + dy, note, 600, 100, anchor=a, fill=SODIUM, halo=SPACE)
    out.append(f'<g class="a arcl">{e}</g>')
    o.append("".join(out))

    # name and role: never animated, always there
    # On the dark page the art has no panel, so the name sits flush with the
    # README's text column; on a panel it keeps the panel's inset.
    nx, ny1, ny2, ns = L["name"]
    rxp, ryp, rs = L["role"]
    if variant == "dark":
        nx = rxp = 0
    o.append(T("Mohamed", nx, ny1, ns, 800, 125, -0.03, fill=MOON, flush=True)[0])
    o.append(T("Mostafa", nx, ny2, ns, 800, 125, -0.03, fill=MOON, flush=True)[0])
    o.append(T("DevOps Engineer at Velents AI", rxp, ryp, rs, 500, 110, -0.01, fill=MOON, flush=True)[0])

    if panel:
        o.append("</g>")
    o.append("</svg>")
    svg = "".join(o)
    return svg.replace("<defs>", "<defs>" + BOOK.defs(), 1)


if __name__ == "__main__":
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    for v in sys.argv[2:] or ["dark", "light", "mobile"]:
        svg = hero(v)
        name = f"hero-{v}.svg"
        with open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(svg)
        print(name, round(len(svg.encode()) / 1024, 1), "KB")
