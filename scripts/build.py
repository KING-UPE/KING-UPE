"""Draws the charts in assets/.

python scripts/build.py          draw from the saved data
python scripts/build.py --fetch  first refresh data/languages.json from GitHub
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
BG, LINE, TEXT, MUTED, TRACK = "#0b1026", "#26305c", "#f1f3ff", "#a9b2d9", "#1d2650"
VIOLET, AMBER, TEAL = "#a78bfa", "#fbbf24", "#2dd4bf"
FONT = "font-family=\"'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif\""


def fetch():
    totals = {}
    for repo in REPOS:
        req = urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{repo}/languages")
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(req, timeout=30) as res:
            for lang, size in json.load(res).items():
                totals[lang] = totals.get(lang, 0) + size
    if totals:
        (ROOT / "data/languages.json").write_text(json.dumps(totals, indent=2, sort_keys=True) + "\n")


def text(x, y, s, size=15, fill=TEXT, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'


def save(name, height, label, body):
    (ROOT / "assets" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-label="{escape(label)}" {FONT}>'
        f'<rect x=".5" y=".5" width="{W-1}" height="{height-1}" rx="14" fill="{BG}" stroke="{LINE}"/>{"".join(body)}</svg>\n', encoding="utf-8")


def bar(x, y, width, share, color, h=12):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{h}" rx="{h/2}" fill="{TRACK}"/>'
            f'<rect x="{x}" y="{y}" width="{max(h, width*share):.1f}" height="{h}" rx="{h/2}" fill="{color}"/>')


def header():
    stops = [("SortFlow", 80), ("GoalGains", 216), ("FluX", 352), ("DevDeck", 488), ("WakeMeUp", 624), ("Blue Signal", 760)]
    b = [text(40, 76, "Upendra Dasanayaka", 42, TEXT, 700),
         text(40, 112, "Software engineer from Sri Lanka", 20, MUTED),
         f'<path d="M80 184H760" stroke="{VIOLET}" stroke-width="6" stroke-linecap="round"/>']
    for name, x in stops:
        last = name == "Blue Signal"
        b.append(f'<circle cx="{x}" cy="184" r="10" fill="{BG}" stroke="{AMBER if last else TEXT}" stroke-width="4"/>')
        b.append(text(x, 220, name, 15, TEXT, 600, "middle"))
    b.append(text(760, 240, "in development", 13, AMBER, 400, "middle"))
    save("header.svg", 264, "Upendra Dasanayaka, software engineer from Sri Lanka. Projects: " + ", ".join(s[0] for s in stops), b)


def languages():
    data = json.loads((ROOT / "data/languages.json").read_text())
    total = sum(data.values())
    top = sorted(data.items(), key=lambda kv: -kv[1])[:7]
    biggest = top[0][1]
    b = [text(32, 46, "Languages I build with", 21, TEXT, 700),
         text(32, 70, f"Share of code in {len(REPOS)} of my own public projects", 14, MUTED)]
    for i, (lang, size) in enumerate(top):
        y = 104 + i * 32
        b += [text(32, y + 11, lang, 15), bar(150, y, 580, size / biggest, VIOLET),
              text(808, y + 11, f"{size/total:.0%}" if size / total >= .01 else "<1%", 15, TEXT, 600, "end")]
    save("languages.svg", 104 + len(top) * 32 + 14, "Languages: " + ", ".join(f"{l} {s/total:.0%}" for l, s in top), b)


def ctf():
    rows = [("Huntress CTF: challenges solved", "65 of 65", 1),
            ("Huntress CTF: teams placed behind us", "35th of 6,951", (6951 - 35) / 6951),
            ("ALGOXPLORE 1.0: reached the final", "Top 15 of 450+", 435 / 450)]
    b = [text(32, 46, "Capture the Flag results", 21, TEXT, 700),
         text(32, 70, "Played with team Zero_Day", 14, MUTED)]
    for i, (name, value, share) in enumerate(rows):
        y = 112 + i * 54
        b += [text(32, y, name, 15), text(808, y, value, 15, TEXT, 700, "end"), bar(32, y + 11, 776, share, TEAL)]
    save("ctf.svg", 112 + len(rows) * 54 + 2, "; ".join(f"{n}: {v}" for n, v, _ in rows), b)


def status():
    rows = [("WakeMeUp", "Android app", "Released, v2.3.0", 1, 1),
            ("DevDeck", "Desktop app", "Released, v1.1.2", 1, 1),
            ("FluX", "Web app", "Live", 1, 1),
            ("Blue Signal", "Game", "2 of 5 phases playable", 2, 5)]
    b = [text(32, 46, "Project progress", 21, TEXT, 700)]
    for i, (name, kind, state, done, parts) in enumerate(rows):
        y = 84 + i * 42
        b += [text(32, y + 11, name, 15, TEXT, 600), text(146, y + 11, kind, 14, MUTED)]
        gap, width = 6, 330
        w = (width - gap * (parts - 1)) / parts
        for p in range(parts):
            b.append(f'<rect x="{262 + p*(w+gap):.1f}" y="{y}" width="{w:.1f}" height="12" rx="6" fill="{(TEAL if parts == 1 else AMBER) if p < done else TRACK}"/>')
        b.append(text(808, y + 11, state, 15, TEXT, 600, "end"))
    save("status.svg", 84 + len(rows) * 42 + 6, "; ".join(f"{r[0]}: {r[2]}" for r in rows), b)


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    header(); languages(); ctf(); status()
