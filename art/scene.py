"""Night-side globe pieces for the profile README SVGs."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# Night side palette (mirrors the portfolio's style.css / hero.js)
SPACE = "#0A1222"
OCEAN = "#0F1C33"
LAND = "#2A3B57"
MOON = "#E9EDF3"
TEXT = "#C9D1DE"
DUSK = "#A3B1C8"
DIM = "#8F9DB5"
SODIUM = "#FFB240"
HOT = "#FFECC8"
RIM = "#5C8CE6"
LAND_DOT = "#41577C"  # a touch above hero.js rgb(58, 78, 112): README art is seen smaller


def rng(seed):
    s = [seed & 0xFFFFFFFF]

    def nxt():
        s[0] = (s[0] * 1664525 + 1013904223) & 0xFFFFFFFF
        return s[0] / 4294967296

    return nxt


def load_land(name):
    """Land grids are written to .cache/ by gen_land.mjs (see build.sh)."""
    with open(os.path.join(HERE, ".cache", name)) as fh:
        return json.load(fh)


class Globe:
    def __init__(self, land, cx, cy, R, view):
        """view = (x0, y0, x1, y1) visible box in screen units."""
        self.L = land
        self.cx, self.cy, self.R = cx, cy, R
        self.view = view
        self.n = land["n"]
        self.step = land["step"]

    def to_screen(self, u):
        return self.cx + self.R * u[0], self.cy + self.R * u[1]

    def place(self, pid):
        return self.to_screen(self.L["places"][pid])

    def cell_xy(self, row, col):
        x = -1 + self.step / 2 + col * self.step
        y = -1 + self.step / 2 + row * self.step
        return self.cx + self.R * x, self.cy + self.R * y

    def land_path(self, margin=4):
        """One path of horizontal runs; dotted by stroke-dasharray."""
        x0, y0, x1, y1 = self.view
        sp = self.step * self.R
        parts = []
        for row, runs in enumerate(self.L["rows"]):
            if not runs:
                continue
            _, Y = self.cell_xy(row, 0)
            if Y < y0 - margin or Y > y1 + margin:
                continue
            for c0, c1 in runs:
                X0, _ = self.cell_xy(row, c0)
                X1, _ = self.cell_xy(row, c1)
                # clip to the view, staying on the grid
                if X1 < x0 - margin or X0 > x1 + margin:
                    continue
                if X0 < x0 - margin:
                    k = math.ceil((x0 - margin - X0) / sp)
                    X0 += k * sp
                if X1 > x1 + margin:
                    k = math.ceil((X1 - x1 - margin) / sp)
                    X1 -= k * sp
                if X1 < X0:
                    continue
                parts.append(f"M{X0:.1f} {Y:.1f}h{X1 - X0:.1f}")
        return "".join(parts), sp

    def land_cells_near(self, X, Y, radius):
        out = []
        sp = self.step * self.R
        r0 = int((Y - radius - self.cy) / self.R / self.step + self.n / 2) - 1
        r1 = int((Y + radius - self.cy) / self.R / self.step + self.n / 2) + 1
        for row in range(max(0, r0), min(self.n, r1 + 1)):
            for c0, c1 in self.L["rows"][row]:
                for col in range(c0, c1 + 1):
                    cx, cy = self.cell_xy(row, col)
                    d = math.hypot(cx - X, cy - Y)
                    if d <= radius:
                        out.append((cx, cy, d / radius))
        return out

    def graticule_path(self):
        parts = []
        x0, y0, x1, y1 = self.view
        for seg in self.L["grat"]:
            pts = [self.to_screen(p) for p in seg]
            # keep segments touching the view
            if all(p[1] < y0 - 20 or p[1] > y1 + 20 or p[0] < x0 - 20 or p[0] > x1 + 20 for p in pts):
                continue
            d = "M" + " ".join(f"{p[0]:.0f} {p[1]:.0f}" for p in pts[::3] + ([pts[-1]] if (len(pts) - 1) % 3 else []))
            parts.append(d)
        return "".join(parts)

    def arc_path(self, a, b, lift=0.55, n=48):
        """Great-circle arc lifted off the surface, in screen space."""
        ua = self.L["places"][a]
        ub = self.L["places"][b]
        # back to 3D unit sphere (z towards viewer)
        va = (ua[0], ua[1], math.sqrt(max(0, 1 - ua[0] ** 2 - ua[1] ** 2)))
        vb = (ub[0], ub[1], math.sqrt(max(0, 1 - ub[0] ** 2 - ub[1] ** 2)))
        om = math.acos(sum(p * q for p, q in zip(va, vb)))
        L = lift * om
        pts = []
        for i in range(n + 1):
            t = i / n
            ka = math.sin((1 - t) * om) / math.sin(om)
            kb = math.sin(t * om) / math.sin(om)
            v = [ka * p + kb * q for p, q in zip(va, vb)]
            s = 1 + L * math.sin(math.pi * t)
            pts.append((self.cx + self.R * v[0] * s, self.cy + self.R * v[1] * s))
        return "M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in pts), pts


def cluster_dots(globe, pid, radius, seed, satellites=4):
    """City lights around a place: a bright core plus a few satellite towns,
    jittered off the land grid so the cluster reads organic, not square."""
    X, Y = globe.place(pid)
    rand = rng(seed)
    sp = globe.step * globe.R
    blobs = [(X, Y, 0.30 * radius, 1.0)]
    for _ in range(satellites):
        a = rand() * 2 * math.pi
        dist = (0.38 + 0.5 * rand()) * radius
        blobs.append((X + math.cos(a) * dist, Y + math.sin(a) * dist * 0.8,
                      (0.10 + 0.08 * rand()) * radius, 0.5 + 0.35 * rand()))
    dots = []
    for cx, cy, _d in globe.land_cells_near(X, Y, radius * 1.15):
        b = 0.0
        for bx, by, sg, w in blobs:
            b += w * math.exp(-((cx - bx) ** 2 + (cy - by) ** 2) / (2 * sg * sg))
        b *= 0.7 + 0.6 * rand()
        if b < 0.14:
            continue
        jx = (rand() - 0.5) * 0.45 * sp
        jy = (rand() - 0.5) * 0.45 * sp
        dots.append((cx + jx, cy + jy, min(1.0, b), b > 1.0, 0))
    return (X, Y), dots


def stars(view, avoid, count, seed, rmax=1.15):
    """Sparse stars in the space region, outside the globe (avoid=(cx,cy,R))."""
    x0, y0, x1, y1 = view
    rand = rng(seed)
    out = []
    tries = 0
    while len(out) < count and tries < count * 40:
        tries += 1
        x = x0 + rand() * (x1 - x0)
        y = y0 + rand() * (y1 - y0)
        cx, cy, R = avoid
        if math.hypot(x - cx, y - cy) < R * 1.06:
            continue
        r = 0.5 + rand() * (rmax - 0.5)
        a = 0.18 + rand() * 0.42
        out.append((x, y, r, a))
    return out
