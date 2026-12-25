"""Draws the profile graphics in assets/ as self-contained themed SVGs.

python scripts/build.py          draw from the saved data
python scripts/build.py --fetch  first refresh data/ from the GitHub API

Everything is generated here so the profile stays cohesive, dependency-free
and auto-updates weekly through .github/workflows/charts.yml. Brand icons are
baked into data/icons.json (from simple-icons) so no network is needed to draw.
"""
import json, os, sys, urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OWNER = "KING-UPE"
# My own projects only: no client sites, store templates or forks.
REPOS = ["DevDeck", "FluX", "Fish_Game", "SortFlow", "AlphaBetz", "GoalGains",
         "MathWay", "santa-secret-cipher", "F1Analyzer"]
W = 840
ICONS = json.loads((ROOT / "data/icons.json").read_text())

# ---- palette (calm slate, soft desaturated accents) ----------------------
BG, BG_END = "#141a24", "#1b2230"
PANEL, LINE, TRACK = "#1a212e", "#2c3545", "#242d3c"
TEXT, MUTED, FAINT = "#e8ebf2", "#98a1b3", "#6c768c"
VIOLET, INDIGO, TEAL, AMBER, PINK, GREEN = (
    "#8f9cf2", "#7e8ce6", "#59c6b2", "#dcb579", "#c69ad6", "#7fcb9b")
ICON_FALLBACK = "#c9d2ea"   # for brand logos whose own colour is near-black
FONT = ("font-family=\"'Segoe UI',system-ui,-apple-system,"
        "Helvetica,Arial,sans-serif\"")


def fetch():
    totals = {}
    for repo in REPOS:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{OWNER}/{repo}/languages")
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(req, timeout=30) as res:
            for lang, size in json.load(res).items():
                totals[lang] = totals.get(lang, 0) + size
    if totals:
        (ROOT / "data/languages.json").write_text(
            json.dumps(totals, indent=2, sort_keys=True) + "\n")


# ---- svg helpers ---------------------------------------------------------
def esc(s):
    return escape(str(s))


def text(x, y, s, size=15, fill=TEXT, weight=400, anchor="start", spacing=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}"{sp}>{esc(s)}</text>')


def icon_color(hexv):
    h = hexv.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return hexv if (0.299 * r + 0.587 * g + 0.114 * b) >= 72 else ICON_FALLBACK


def icon(slug, left, cy, size=16):
    ic = ICONS[slug]
    sc = size / 24
    return (f'<g transform="translate({left:.1f},{cy - size/2:.1f}) '
            f'scale({sc:.4f})"><path d="{ic["d"]}" '
            f'fill="{icon_color(ic["hex"])}"/></g>')


def ichip(x, y, label, slug, h=30):
    w = 42 + len(label) * 7.7
    return (f'<g transform="translate({x},{y})">'
            f'<rect width="{w:.0f}" height="{h}" rx="{h/2}" fill="{TRACK}" '
            f'stroke="{LINE}"/>{icon(slug, 11, h/2, 16)}'
            f'{text(34, h/2 + 5, label, 13, TEXT, 500)}</g>'), w


def bar(x, y, width, share, fill, h=12):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{h}" rx="{h/2}" '
            f'fill="{TRACK}"/>'
            f'<rect x="{x}" y="{y}" width="{max(h, width*share):.1f}" '
            f'height="{h}" rx="{h/2}" fill="{fill}"/>')


def glow(cx, cy, rx, ry, grad, opacity, rad, dur, cw=True):
    sweep = 1 if cw else 0
    path = (f"M{-rad},0 A{rad},{rad*0.62:.0f} 0 0 {sweep} {rad},0 "
            f"A{rad},{rad*0.62:.0f} 0 0 {sweep} {-rad},0 Z")
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
            f'fill="url(#{grad})" opacity="{opacity}">'
            f'<animateMotion dur="{dur}s" repeatCount="indefinite" '
            f'calcMode="paced" path="{path}"/></ellipse>')


def glow_layer(h):
    """Subtle, slowly circulating ambient glow for a standard panel."""
    return (glow(705, h * 0.30, 150, 110, "glowV", 0.8, 20, 32, True)
            + glow(135, h * 0.82, 160, 110, "glowT", 0.7, 22, 36, False))


def defs():
    return (
        '<defs>'
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{BG}"/>'
        f'<stop offset="1" stop-color="{BG_END}"/></linearGradient>'
        f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{VIOLET}"/>'
        f'<stop offset="0.5" stop-color="{INDIGO}"/>'
        f'<stop offset="1" stop-color="{TEAL}"/></linearGradient>'
        f'<radialGradient id="glowV" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{VIOLET}" stop-opacity="0.20"/>'
        f'<stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="glowT" cx="0.5" cy="0.5" r="0.5">'
        f'<stop offset="0" stop-color="{TEAL}" stop-opacity="0.16"/>'
        f'<stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>'
        '<clipPath id="card"><rect x=".5" y=".5" width="%d" height="@H@" '
        'rx="16"/></clipPath></defs>' % (W - 1))


def save(name, height, label, body, glow_body=""):
    d = defs().replace("@H@", str(height - 1))
    clip = (f'<g clip-path="url(#card)">{glow_body}</g>') if glow_body else ""
    (ROOT / "assets" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" '
        f'width="{W}" height="{height}" role="img" aria-label="{esc(label)}" '
        f'{FONT}>{d}'
        f'<rect x=".5" y=".5" width="{W-1}" height="{height-1}" rx="16" '
        f'fill="url(#bg)" stroke="{LINE}"/>{clip}{"".join(body)}</svg>\n',
        encoding="utf-8")


def heading(title, subtitle=None, y=48):
    b = [text(32, y, title, 21, TEXT, 700),
         f'<rect x="32" y="{y+12}" width="54" height="3" rx="1.5" '
         f'fill="url(#accent)"/>']
    if subtitle:
        b.append(text(32, y + 34, subtitle, 13, MUTED))
    return b


# ---- widgets -------------------------------------------------------------
def hero():
    roles = ["Full-stack web \u2014 Next.js & React",
             "Desktop apps \u2014 Rust & Tauri",
             "Android \u2014 Kotlin & Java",
             "Capture the Flag player"]
    H, dur = 220, len(roles) * 3
    gb = (glow(720, 40, 195, 155, "glowV", 0.9, 26, 30, True)
          + glow(90, 210, 205, 155, "glowT", 0.85, 30, 30, False))
    b = []
    b.append(f'<text x="42" y="56" font-size="13" fill="{VIOLET}" '
             f'font-weight="700" letter-spacing="3">SOFTWARE ENGINEER'
             f'<tspan fill="{MUTED}" font-weight="600">   \u00b7   SRI LANKA'
             f'</tspan></text>')
    b.append(text(40, 104, "Upendra Dasanayaka", 44, TEXT, 800))
    b.append(f'<text x="44" y="146" font-size="19" fill="{INDIGO}" '
             f'font-weight="700">\u203a</text>')
    for i, r in enumerate(roles):
        op = "1" if i == 0 else "0"
        b.append(
            f'<text x="62" y="146" font-size="19" fill="{VIOLET}" '
            f'font-weight="600" opacity="{op}">{esc(r)}'
            f'<animate attributeName="opacity" values="0;1;1;0;0" '
            f'keyTimes="0;0.03;0.22;0.25;1" dur="{dur}s" begin="{i*3}s" '
            f'repeatCount="indefinite"/></text>')
    b.append('<rect x="42" y="166" width="300" height="5" rx="2.5" '
             'fill="url(#accent)"/>')
    b.append('<rect x="42" y="166" width="60" height="5" rx="2.5" '
             'fill="#ffffff" opacity="0.28"><animate attributeName="x" '
             'values="42;282;42" dur="4.5s" repeatCount="indefinite"/></rect>')
    chips = [("Next.js", "nextdotjs"), ("React", "react"),
             ("TypeScript", "typescript"), ("Rust", "rust"), ("Tauri", "tauri")]
    x = 42
    for name, slug in chips:
        g, w = ichip(x, 182, name, slug, 30)
        b.append(g)
        x += w + 8
    save("header.svg", H,
         "Upendra Dasanayaka, software engineer from Sri Lanka. Full-stack web "
         "with Next.js and React, desktop apps with Rust and Tauri, Android "
         "with Kotlin and Java, and Capture the Flag player.", b, gb)


def stats():
    cards = [("9", "projects built"), ("3", "products shipped"),
             ("Top 0.5%", "Huntress CTF"), ("9", "languages")]
    H, gap = 104, 16
    cw = (W - 32 - gap * (len(cards) - 1)) / len(cards)
    accents = [VIOLET, TEAL, AMBER, INDIGO]
    b = []
    for i, (num, lab) in enumerate(cards):
        x = 16 + i * (cw + gap)
        b.append(f'<rect x="{x:.1f}" y="18" width="{cw:.1f}" height="{H-36}" '
                 f'rx="12" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x:.1f}" y="18" width="{cw:.1f}" height="3" '
                 f'rx="1.5" fill="{accents[i]}"/>')
        cx = x + cw / 2
        b.append(text(cx, 56, num, 27, TEXT, 800, "middle"))
        b.append(text(cx, 78, lab, 13, MUTED, 500, "middle"))
    save("stats.svg", H,
         "9 projects built, 3 products shipped, top 0.5% at Huntress CTF, "
         "9 programming languages.", b, glow_layer(H))


def stack():
    groups = [
        ("Frontend", [("React", "react"), ("Next.js", "nextdotjs"),
                      ("TypeScript", "typescript"), ("Tailwind", "tailwindcss")]),
        ("Backend", [("Node.js", "nodedotjs"), ("PostgreSQL", "postgresql"),
                     ("Prisma", "prisma")]),
        ("Desktop", [("Rust", "rust"), ("Tauri", "tauri")]),
        ("Mobile", [("Android", "android"), ("Kotlin", "kotlin"),
                    ("Java", "openjdk")]),
        ("Security", [("TryHackMe", "tryhackme"), ("Linux", "linux"),
                      ("Wireshark", "wireshark")]),
        ("Tools", [("Git", "git"), ("Python", "python"), ("C++", "cplusplus"),
                   ("Figma", "figma")]),
    ]
    b = heading("Tech I build with")
    y = 86
    for label, items in groups:
        b.append(text(32, y + 20, label, 14, MUTED, 600))
        x = 150
        for name, slug in items:
            g, w = ichip(x, y, name, slug, 32)
            b.append(g)
            x += w + 8
        y += 46
    save("stack.svg", y + 6,
         "Tech stack: " + "; ".join(
             f"{g} \u2014 {', '.join(n for n, _ in it)}" for g, it in groups),
         b, glow_layer(y + 6))


def languages():
    data = json.loads((ROOT / "data/languages.json").read_text())
    total = sum(data.values())
    top = sorted(data.items(), key=lambda kv: -kv[1])[:8]
    biggest = top[0][1]
    b = heading("Languages I build with",
                f"Share of code across {len(REPOS)} of my own public projects")
    for i, (lang, size) in enumerate(top):
        y = 108 + i * 30
        pct = f"{size/total:.0%}" if size / total >= .01 else "<1%"
        b += [text(32, y + 11, lang, 14),
              bar(150, y, 590, size / biggest, "url(#accent)"),
              text(808, y + 11, pct, 14, TEXT, 600, "end")]
    H = 108 + len(top) * 30 + 12
    save("languages.svg", H,
         "Languages: " + ", ".join(f"{l} {s/total:.0%}" for l, s in top),
         b, glow_layer(H))


def status():
    rows = [("WakeMeUp", "Android app", "Released v2.3.0", 1, 1, TEAL),
            ("DevDeck", "Desktop app", "Released v1.1.2", 1, 1, TEAL),
            ("FluX", "Web app", "Live", 1, 1, TEAL),
            ("Blue Signal", "Game", "2 of 5 phases", 2, 5, AMBER)]
    b = heading("What I'm shipping")
    for i, (name, kind, state, done, parts, col) in enumerate(rows):
        y = 86 + i * 42
        b += [text(32, y + 11, name, 15, TEXT, 600),
              text(150, y + 11, kind, 13, MUTED)]
        gap, width = 6, 300
        w = (width - gap * (parts - 1)) / parts
        for p in range(parts):
            fill = col if p < done else TRACK
            b.append(f'<rect x="{280 + p*(w+gap):.1f}" y="{y}" width="{w:.1f}" '
                     f'height="12" rx="6" fill="{fill}"/>')
        b.append(text(808, y + 11, state, 14, TEXT, 600, "end"))
    H = 86 + len(rows) * 42 + 8
    save("status.svg", H,
         "; ".join(f"{r[0]}: {r[2]}" for r in rows), b, glow_layer(H))


def ctf():
    rows = [("Huntress CTF \u2014 challenges solved", "65 / 65", 1.0),
            ("Huntress CTF \u2014 global placement", "35th of 6,951", (6951-35)/6951),
            ("ALGOXPLORE 1.0 \u2014 reached the final", "Top 15 of 450+", 435/450)]
    b = heading("Capture the Flag", "Played with team Zero_Day")
    for i, (name, value, share) in enumerate(rows):
        y = 116 + i * 52
        b += [text(32, y, name, 14),
              text(808, y, value, 14, TEXT, 700, "end"),
              bar(32, y + 11, 776, share, TEAL)]
    H = 116 + len(rows) * 52 + 2
    save("ctf.svg", H,
         "; ".join(f"{n}: {v}" for n, v, _ in rows), b, glow_layer(H))


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    hero(); stats(); stack(); languages(); status(); ctf()
    print("wrote assets/: header, stats, stack, languages, status, ctf")
