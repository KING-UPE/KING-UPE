"""Draws the profile graphics in assets/ as self-contained themed SVGs.

python scripts/build.py          draw from the saved data
python scripts/build.py --fetch  first refresh data/ from the GitHub API

Everything is generated here so the profile stays cohesive, dependency-free
and auto-updates weekly through .github/workflows/charts.yml.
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

# ---- palette (calm slate, soft desaturated accents) ----------------------
BG, BG_END = "#141a24", "#1b2230"
PANEL, LINE, TRACK = "#1a212e", "#2c3545", "#242d3c"
TEXT, MUTED, FAINT = "#e8ebf2", "#98a1b3", "#6c768c"
VIOLET, INDIGO, TEAL, AMBER, PINK, GREEN = (
    "#8f9cf2", "#7e8ce6", "#59c6b2", "#dcb579", "#c69ad6", "#7fcb9b")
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


def text(x, y, s, size=15, fill=TEXT, weight=400, anchor="start", spacing=None,
         opacity=None, extra=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}"{sp}{op}{extra}>'
            f'{esc(s)}</text>')


def save(name, height, label, body, defs=""):
    (ROOT / "assets" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" '
        f'width="{W}" height="{height}" role="img" aria-label="{esc(label)}" '
        f'{FONT}>{defs}'
        f'<rect x=".5" y=".5" width="{W-1}" height="{height-1}" rx="16" '
        f'fill="url(#bg)" stroke="{LINE}"/>{"".join(body)}</svg>\n',
        encoding="utf-8")


def bg_defs(extra=""):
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
        f'{extra}</defs>')


def chip(x, y, label, color, w=None, h=28):
    w = w or (len(label) * 8.4 + 34)
    return (f'<g transform="translate({x},{y})">'
            f'<rect width="{w:.0f}" height="{h}" rx="{h/2}" fill="{TRACK}" '
            f'stroke="{LINE}"/>'
            f'<circle cx="17" cy="{h/2}" r="4" fill="{color}"/>'
            f'{text(30, h/2+5, label, 13, TEXT, 500)}</g>'), w


def bar(x, y, width, share, fill, h=12):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{h}" rx="{h/2}" '
            f'fill="{TRACK}"/>'
            f'<rect x="{x}" y="{y}" width="{max(h, width*share):.1f}" '
            f'height="{h}" rx="{h/2}" fill="{fill}"/>')


# ---- widgets -------------------------------------------------------------
def hero():
    roles = ["Full-stack web \u2014 Next.js & React",
             "Desktop apps \u2014 Rust & Tauri",
             "Android \u2014 Kotlin & Java",
             "Capture the Flag player"]
    H, dur = 220, len(roles) * 3
    b = []
    # glow blobs that circulate on a closed path at constant speed, so the
    # loop has no seam, with eased "breathing". SMIL animates on GitHub.
    EASE = ('calcMode="spline" keyTimes="0;0.5;1" '
            'keySplines="0.45 0 0.55 1;0.45 0 0.55 1"')
    b.append(f'<ellipse cx="720" cy="40" rx="190" ry="150" fill="url(#glowV)" '
             f'opacity="0.9">'
             f'<animateMotion dur="20s" repeatCount="indefinite" '
             f'calcMode="paced" path="M-46,0 A46,28 0 0 1 46,0 '
             f'A46,28 0 0 1 -46,0 Z"/>'
             f'<animate attributeName="rx" values="190;220;190" dur="10s" '
             f'repeatCount="indefinite" {EASE}/>'
             f'<animate attributeName="ry" values="150;174;150" dur="10s" '
             f'repeatCount="indefinite" {EASE}/>'
             f'<animate attributeName="opacity" values="0.8;1;0.8" dur="10s" '
             f'repeatCount="indefinite" {EASE}/></ellipse>'
             f'<ellipse cx="90" cy="210" rx="200" ry="150" fill="url(#glowT)" '
             f'opacity="0.85">'
             f'<animateMotion dur="20s" repeatCount="indefinite" '
             f'calcMode="paced" path="M52,0 A52,30 0 0 0 -52,0 '
             f'A52,30 0 0 0 52,0 Z"/>'
             f'<animate attributeName="rx" values="200;228;200" dur="20s" '
             f'repeatCount="indefinite" {EASE}/>'
             f'<animate attributeName="ry" values="150;176;150" dur="20s" '
             f'repeatCount="indefinite" {EASE}/>'
             f'<animate attributeName="opacity" values="0.7;0.95;0.7" dur="20s" '
             f'repeatCount="indefinite" {EASE}/></ellipse>')
    # kicker
    b.append(f'<text x="42" y="56" font-size="13" fill="{VIOLET}" '
             f'font-weight="700" letter-spacing="3">SOFTWARE ENGINEER'
             f'<tspan fill="{MUTED}" font-weight="600">   \u00b7   SRI LANKA'
             f'</tspan></text>')
    # name
    b.append(text(40, 104, "Upendra Dasanayaka", 44, TEXT, 800))
    # rotating role line (fades through, first role shown when static)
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
    # animated gradient underline with a travelling highlight
    b.append(f'<rect x="42" y="166" width="300" height="5" rx="2.5" '
             f'fill="url(#accent)"/>')
    b.append('<rect x="42" y="166" width="60" height="5" rx="2.5" '
             'fill="#ffffff" opacity="0.28"><animate attributeName="x" '
             'values="42;282;42" dur="4.5s" repeatCount="indefinite"/></rect>')
    # tech chips
    chips = [("Next.js", VIOLET), ("React", TEAL), ("TypeScript", INDIGO),
             ("Rust", AMBER), ("Tauri", PINK)]
    x = 42
    for name, c in chips:
        g, w = chip(x, 184, name, c)
        b.append(g)
        x += w + 8
    save("header.svg", H,
         "Upendra Dasanayaka, software engineer from Sri Lanka. "
         "Full-stack web with Next.js and React, desktop apps with Rust and "
         "Tauri, Android with Kotlin and Java, and Capture the Flag player.",
         b, bg_defs())


def stats():
    cards = [("9", "projects built"), ("3", "products shipped"),
             ("Top 0.5%", "Huntress CTF"), ("9", "languages")]
    H = 104
    gap = 16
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
         "9 programming languages.", b, bg_defs())


def stack():
    groups = [
        ("Frontend", [("React", TEAL), ("Next.js", VIOLET),
                       ("TypeScript", INDIGO), ("Tailwind", TEAL)]),
        ("Backend", [("Node.js", GREEN), ("PostgreSQL", INDIGO),
                     ("Prisma", VIOLET), ("REST APIs", MUTED)]),
        ("Desktop", [("Rust", AMBER), ("Tauri", PINK)]),
        ("Mobile", [("Kotlin", VIOLET), ("Java", AMBER)]),
        ("Security", [("Capture the Flag", TEAL), ("Linux", AMBER),
                      ("Networking", INDIGO)]),
        ("Tools", [("Git", AMBER), ("Python", INDIGO), ("C++", PINK)]),
    ]
    b = [text(32, 48, "Tech I build with", 21, TEXT, 700),
         f'<rect x="32" y="60" width="54" height="3" rx="1.5" '
         f'fill="url(#accent)"/>']
    y = 92
    for label, items in groups:
        b.append(text(32, y + 19, label, 14, MUTED, 600))
        x = 150
        for name, c in items:
            g, w = chip(x, y, name, c)
            b.append(g)
            x += w + 8
        y += 44
    save("stack.svg", y + 4,
         "Tech stack: " + "; ".join(
             f"{g} \u2014 {', '.join(n for n, _ in it)}" for g, it in groups),
         b, bg_defs())


def languages():
    data = json.loads((ROOT / "data/languages.json").read_text())
    total = sum(data.values())
    top = sorted(data.items(), key=lambda kv: -kv[1])[:8]
    biggest = top[0][1]
    b = [text(32, 48, "Languages I build with", 21, TEXT, 700),
         f'<rect x="32" y="60" width="54" height="3" rx="1.5" '
         f'fill="url(#accent)"/>',
         text(32, 82, f"Share of code across {len(REPOS)} of my own public "
              f"projects", 13, MUTED)]
    for i, (lang, size) in enumerate(top):
        y = 108 + i * 30
        pct = f"{size/total:.0%}" if size / total >= .01 else "<1%"
        b += [text(32, y + 11, lang, 14),
              bar(150, y, 590, size / biggest, "url(#accent)"),
              text(808, y + 11, pct, 14, TEXT, 600, "end")]
    save("languages.svg", 108 + len(top) * 30 + 12,
         "Languages: " + ", ".join(f"{l} {s/total:.0%}" for l, s in top),
         b, bg_defs())


def status():
    rows = [("WakeMeUp", "Android app", "Released v2.3.0", 1, 1, TEAL),
            ("DevDeck", "Desktop app", "Released v1.1.2", 1, 1, TEAL),
            ("FluX", "Web app", "Live", 1, 1, TEAL),
            ("Blue Signal", "Game", "2 of 5 phases", 2, 5, AMBER)]
    b = [text(32, 48, "What I'm shipping", 21, TEXT, 700),
         f'<rect x="32" y="60" width="54" height="3" rx="1.5" '
         f'fill="url(#accent)"/>']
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
    save("status.svg", 86 + len(rows) * 42 + 8,
         "; ".join(f"{r[0]}: {r[2]}" for r in rows), b, bg_defs())


def ctf():
    rows = [("Huntress CTF \u2014 challenges solved", "65 / 65", 1.0),
            ("Huntress CTF \u2014 global placement", "35th of 6,951", (6951-35)/6951),
            ("ALGOXPLORE 1.0 \u2014 reached the final", "Top 15 of 450+", 435/450)]
    b = [text(32, 48, "Capture the Flag", 21, TEXT, 700),
         f'<rect x="32" y="60" width="54" height="3" rx="1.5" '
         f'fill="url(#accent)"/>',
         text(32, 82, "Played with team Zero_Day", 13, MUTED)]
    for i, (name, value, share) in enumerate(rows):
        y = 116 + i * 52
        b += [text(32, y, name, 14),
              text(808, y, value, 14, TEXT, 700, "end"),
              bar(32, y + 11, 776, share, TEAL)]
    save("ctf.svg", 116 + len(rows) * 52 + 2,
         "; ".join(f"{n}: {v}" for n, v, _ in rows), b, bg_defs())


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    hero(); stats(); stack(); languages(); status(); ctf()
    print("wrote assets/: header, stats, stack, languages, status, ctf")
