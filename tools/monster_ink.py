"""Hand-drawn 2D creature toolkit (monster art v2, trial).

The look is a painted storybook sprite rather than a UI icon:
- organic hand-authored bezier silhouettes, asymmetric 3/4 poses
- tapered ink: every outline is thin on the lit upper-left edge and heavier on the lower-right
  (a crisp stroke plus a down-right offset copy of the silhouette), and detail lines are filled
  tapered shapes instead of uniform strokes
- cel shading: flat base colour, a hard-edged shadow band cut by the part's own shape shifted
  towards the light, and a few soft highlight shapes; no gradients
- fur, scales and veins as small tapered marks in a darker tone of the part, not in black

Only elements the frontend SVG validator allows are used (path, g, clipPath, defs).
"""
import math

INK = "#4a2430"


def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def taper(p0, p1, p2, p3, w, profile="mid", n=18):
    """Filled tapered stroke along a cubic bezier. profile: mid (thin-thick-thin) or start (thick to point)."""
    pts = [_bez(p0, p1, p2, p3, k / n) for k in range(n + 1)]
    left, right = [], []
    for k, (x, y) in enumerate(pts):
        a = pts[max(0, k - 1)]
        b = pts[min(n, k + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        t = k / n
        if profile == "start":
            hw = w / 2 * (1 - t) ** 0.85 + 0.15
        else:
            hw = w / 2 * math.sin(math.pi * t) ** 0.75 + 0.1
        left.append((x + nx * hw, y + ny * hw))
        right.append((x - nx * hw, y - ny * hw))
    poly = left + right[::-1]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"


def tq(x0, y0, cx, cy, x1, y1, w, profile="mid"):
    """Tapered quadratic-ish stroke: control point used twice as a cubic."""
    c1 = (x0 + (cx - x0) * 2 / 3, y0 + (cy - y0) * 2 / 3)
    c2 = (x1 + (cx - x1) * 2 / 3, y1 + (cy - y1) * 2 / 3)
    return taper((x0, y0), c1, c2, (x1, y1), w, profile)


def oval(cx, cy, rx, ry, rot=0):
    k = 0.5523
    pts = [(cx + rx, cy), (cx, cy + ry), (cx - rx, cy), (cx, cy - ry)]
    ctrl = [((cx + rx, cy + ry * k), (cx + rx * k, cy + ry)), ((cx - rx * k, cy + ry), (cx - rx, cy + ry * k)),
            ((cx - rx, cy - ry * k), (cx - rx * k, cy - ry)), ((cx + rx * k, cy - ry), (cx + rx, cy - ry * k))]

    def r(p):
        if not rot:
            return p
        a = math.radians(rot)
        x, y = p[0] - cx, p[1] - cy
        return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    d = f"M{r(pts[0])[0]:.1f},{r(pts[0])[1]:.1f}"
    for k in range(4):
        c1, c2 = r(ctrl[k][0]), r(ctrl[k][1])
        e = r(pts[(k + 1) % 4])
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {e[0]:.1f},{e[1]:.1f}"
    return d + " Z"


class Ink:
    def __init__(self, pid):
        self.pid, self.n, self.out = pid, 0, []

    def raw(self, s):
        self.out.append(s)

    def fill(self, d, col, op=None):
        o = f' fill-opacity="{op}"' if op is not None else ""
        self.out.append(f'<path d="{d}" fill="{col}"{o}/>')

    def shape(self, d, base, shade=None, light=None, cut=(9, 10), w=1.0, details=(), lights=(), shadow_d=None,
              outline=True):
        """One painted part: tapered ink outline, flat base, hard cel shadow, highlights, inner marks.

        cut: how far the part's own silhouette is shifted towards the light to carve the shadow band.
        details: (path, colour[, opacity]) marks clipped inside the part.
        lights: highlight paths painted in `light` (or (path, colour, opacity)).
        """
        self.n += 1
        cid = f"{self.pid}k{self.n}"
        if outline:
            self.out.append(f'<path d="{d}" fill="{INK}" transform="translate({2.0 * w:.1f} {2.8 * w:.1f})"/>'
                            f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="{3.4 * w:.1f}" stroke-linejoin="round"/>')
        inner = ""
        if shade:
            if shadow_d:
                inner += f'<path d="{shadow_d}" fill="{shade}"/>'
            else:
                inner += (f'<path d="{d}" fill="{shade}"/>'
                          f'<path d="{d}" fill="{base}" transform="translate({-cut[0]} {-cut[1]})"/>')
        for item in lights:
            p, col, op = (item + (None, None))[:3] if isinstance(item, tuple) else (item, None, None)
            inner += f'<path d="{p}" fill="{col or light}"' + (f' fill-opacity="{op}"' if op is not None else "") + "/>"
        for item in details:
            p, col = item[0], item[1]
            op = item[2] if len(item) > 2 else None
            inner += f'<path d="{p}" fill="{col}"' + (f' fill-opacity="{op}"' if op is not None else "") + "/>"
        self.out.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{d}" fill="{base}"/>'
                        f'<g clip-path="url(#{cid})">{inner}</g>')

    def eye(self, cx, cy, rx, ry, rot=0, iris="#3a2030", glint=True, lid=True, look=(0, 0)):
        """Glossy storybook eye in 3/4: dark tilted oval, big glint, small bounce light, a tapered upper lid."""
        self.out.append(f'<path d="{oval(cx, cy, rx + 1.6, ry + 1.6, rot)}" fill="{INK}"/>'
                        f'<path d="{oval(cx + look[0], cy + look[1], rx, ry, rot)}" fill="{iris}"/>')
        if glint:
            self.out.append(f'<path d="{oval(cx - rx * 0.32, cy - ry * 0.38, rx * 0.42, ry * 0.36, rot - 20)}" fill="#ffffff"/>'
                            f'<path d="{oval(cx + rx * 0.35, cy + ry * 0.42, rx * 0.16, ry * 0.13)}" fill="#ffffff" fill-opacity="0.75"/>')
        if lid:
            self.out.append(f'<path d="{tq(cx - rx * 1.25, cy - ry * 0.55, cx, cy - ry * 1.55, cx + rx * 1.15, cy - ry * 0.8, 3.4)}" fill="{INK}"/>')

    def svg(self):
        return "".join(self.out)


def ground(ink, cx, cy, rx, ry=None, op=0.14):
    ink.out.insert(0, f'<path d="{oval(cx, cy, rx, ry or rx * 0.13)}" fill="#3a1a24" fill-opacity="{op}"/>')


def fur(x, y, ang, ln, w=3.2):
    """A small tapered fur flick at (x, y) pointing at angle ang (degrees, 0 = right)."""
    a = math.radians(ang)
    ex, ey = x + ln * math.cos(a), y + ln * math.sin(a)
    cx, cy = (x + ex) / 2 - ln * 0.25 * math.sin(a), (y + ey) / 2 + ln * 0.25 * math.cos(a)
    return tq(x, y, cx, cy, ex, ey, w, "start")
