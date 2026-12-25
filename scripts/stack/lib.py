import math, random
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pathlib import Path
HERE = Path(__file__).resolve().parent
W = 1000
n = lambda v: ("%.1f" % v).rstrip("0").rstrip(".") if v != 0 else "0"

class Font:
    def __init__(s, f):
        d = (HERE/"fonts"/f).read_bytes()
        s.tt = TTFont(HERE/"fonts"/f); s.gs = s.tt.getGlyphSet(); s.order = s.tt.getGlyphOrder()
        s.hb = hb.Font(hb.Face(d)); s.upm = s.tt["head"].unitsPerEm
    def shape(s, t):
        b = hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(s.hb, b); return b
    def width(s, t, size): return sum(p.x_advance for p in s.shape(t).glyph_positions)*size/s.upm
    def path(s, t, x, y, size, anchor="start", track=0):
        k = size/s.upm; b = s.shape(t)
        if anchor != "start":
            w = s.width(t, size)+track*(len(t)-1); x -= w/2 if anchor == "middle" else w
        pen = SVGPathPen(s.gs, ntos=lambda v: n(v))
        for i, p in zip(b.glyph_infos, b.glyph_positions):
            s.gs[s.order[i.codepoint]].draw(TransformPen(pen, (k,0,0,-k,x+p.x_offset*k,y-p.y_offset*k)))
            x += p.x_advance*k+track
        return pen.getCommands()
TITLE, BODY, MONO = Font("title.ttf"), Font("body.ttf"), Font("mono.ttf")
def title(t, x, y, size=66, fill="#fbe9cf", **k): return f'<path fill="{fill}" d="{TITLE.path(t,x,y,size,**k)}"/>'
def body(lines, x, y, size=27, fill="#f1dcc4", lead=1.38, **k):
    return "".join(f'<path fill="{fill}" d="{BODY.path(l,x,y+i*size*lead,size,**k)}"/>' for i,l in enumerate(lines))

def noise(seed):
    r = random.Random(seed); g = [r.random()*2-1 for _ in range(512)]
    def f(x):
        i = math.floor(x); t = x-i; t = t*t*(3-2*t); return g[i%512]*(1-t)+g[(i+1)%512]*t
    return f
def ridge(seed, base, amp, scale, octaves=4, rough=.5, shape=None, step=8, bottom=None):
    f = noise(seed); pts = []
    for x in range(-16, W+17, step):
        v = 0; a = 1; s = scale
        for _ in range(octaves): v += a*f(x/s+seed*7.3); a *= rough; s /= 2.1
        pts.append((x, base-amp*v-(shape(x) if shape else 0)))
    return pts
def area(pts, bottom): return "M"+" ".join(f"{n(x)},{n(y)}" for x,y in pts)+f"V{n(bottom)}H{n(pts[0][0])}Z"
def yat(pts, x):
    for (a,b),(c,d) in zip(pts, pts[1:]):
        if a <= x <= c: return b+(d-b)*(x-a)/(c-a)
    return pts[-1][1]
def blob(x, y, r): return f"M{n(x-r)},{n(y)}a{n(r)},{n(r)} 0 1 1 {n(2*r)},0a{n(r)},{n(r)} 0 1 1 {n(-2*r)},0"
def canopy(pts, seed, lo, hi, x0=-16, x1=1016, gap=.8):
    r = random.Random(seed); d = ""; q = r.uniform(lo, hi); need = 0
    for (a,b),(c,e) in zip(pts, pts[1:]):
        if c < x0 or a > x1: continue
        L_ = math.hypot(c-a, e-b); at = 0
        while need <= L_-at:
            at += need; t = at/L_; d += blob(a+(c-a)*t, b+(e-b)*t+q*.3, q); need = q*gap*r.uniform(.8,1.4); q = r.uniform(lo, hi)
        need -= L_-at
    return d
def palm(x, y, h, lean, seed, col, s=1):
    r = random.Random(seed); tx, ty = x+lean, y-h
    o = f'<path d="M{n(x)},{n(y)}Q{n(x+lean*.15)},{n(y-h*.6)} {n(tx)},{n(ty)}" fill="none" stroke="{col}" stroke-width="{n(5.5*s)}" stroke-linecap="round"/>'
    d = ""
    for a in (-168,-140,-108,-72,-38,-10,14,-192):
        L = r.uniform(44,60)*s; a += r.uniform(-7,7); c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
        ex, ey = tx+c*L, ty+q*L*.55+L*.5; mx, my = tx+c*L*.62, ty+q*L*.72-3*s
        d += f"M{n(tx)},{n(ty)}Q{n(mx)},{n(my-7*s)} {n(ex)},{n(ey)}Q{n(mx)},{n(my+7*s)} {n(tx)},{n(ty)}"
    return o+f'<path d="{d}" fill="{col}"/>'
def grad(i, y1, y2, stops, x1=0, x2=0):
    return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+"".join(
        f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else "")+"/>" for o,c,*a in stops)+"</linearGradient>"
def rad(i, cx, cy, r, stops):
    return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}">'+"".join(
        f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in stops)+"</radialGradient>"

def mono(t, x, y, size=20, fill="#cfd8f0", **k): return f'<path fill="{fill}" d="{MONO.path(t,x,y,size,**k)}"/>'
