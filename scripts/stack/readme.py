"""python3 scripts/stack/readme.py   redraw assets/stack/ and rebuild README.md (needs: pip install uharfbuzz fonttools)
assets/room/ is filmed from the portfolio's own three.js room; this script does not make it."""
import stack
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
stack.write(ROOT/"assets/stack")
T = lambda f, href, alt, w="100%": f'<a href="{href}"><img src="assets/stack/{f}.svg" width="{w}" align="top" alt="{alt}"></a>'
DOCS = "https://github.com/KING-UPE/KING-UPE/blob/main/docs/"
B, P = "14.285%", "16.66%"
tiles = [
 T("1-desk","https://upendradasanayaka.com","Upendra Dasanayaka, software engineer from Sri Lanka, at his desk. Open the portfolio."),
 T("1a-room","https://upendradasanayaka.com","Browser layer: my portfolio is a 3D room. Click to walk in."),
 T("1b-left","https://upendradasanayaka.com","","4%"),
 '<a href="https://upendradasanayaka.com"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/room/room.jpg"><source type="image/avif" srcset="assets/room/room.avif"><img src="assets/room/room.webp" width="88.18%" align="top" alt="A slow flight through the room: a neon sign that says I am Upendra, a desk with a monitor, keyboard and globe, a whiteboard with the career path, and a bookshelf where every book is a project."></picture></a>',
 T("1c-right","https://upendradasanayaka.com","","7.8%"),
 T("1d-foot","https://upendradasanayaka.com",""),
 T("2-wakemeup","https://wakemeup.upendradasanayaka.com","App layer: WakeMeUp, an Android alarm that wakes you before your bus or train stop."),
 T("3-devdeck","https://king-upe.github.io/DevDeck/","Process layer: DevDeck, a desktop app that runs your projects and stops ghost processes."),
 T("4-flux","https://flux.upendradasanayaka.com","Network layer: FluX sends files straight from one device to another."),
 T("5a-sortflow","https://king-upe.github.io/SortFlow/","Algorithm layer: SortFlow shows quicksort, merge sort and heap sort step by step.","33.33%"),
 T("5b-goalgains","https://github.com/KING-UPE/GoalGains","GoalGains tracks calories and macros on Android.","33.33%"),
 T("5c-alphabetz","https://alphabatz.vercel.app","AlphaBetz rewrites your sentence in any English tense.","33.33%"),
 T("6-bluesignal",DOCS+"blue-signal.md","Engine layer: Blue Signal, a factory game in Unity about building a tower to call home."),
 T("7-ctf","https://tryhackme.com/p/KINGUPE","Silicon layer: Huntress CTF, all 65 challenges solved and 35th of 6,951 teams with team Zero_Day."),
 T("8-tools","https://github.com/KING-UPE?tab=repositories","Built with: "+", ".join(stack.ICONS[k]["name"] for b in stack.BELT for k in b[0])+"."),
 T("9-docs","https://github.com/KING-UPE/KING-UPE/tree/main/docs","How it works: one book for each project."),
 T("9a-wakemeup",DOCS+"wakemeup.md","WakeMeUp notes: Kotlin and Jetpack Compose.",B),
 T("9b-devdeck",DOCS+"devdeck.md","DevDeck notes: Rust and Tauri.",B),
 T("9c-flux",DOCS+"flux.md","FluX notes: Next.js and WebRTC.",B),
 T("9d-bluesignal",DOCS+"blue-signal.md","Blue Signal notes: Unity.",B),
 T("9e-sortflow",DOCS+"sortflow.md","SortFlow notes: JavaScript and CSS.",B),
 T("9f-goalgains",DOCS+"goalgains.md","GoalGains notes: Java and Firebase.",B),
 T("9g-alphabetz",DOCS+"alphabetz.md","AlphaBetz notes: React and Vite.",B),
 T("10a-post","https://dev.to/kingupe/why-i-built-an-ultra-lightweight-rust-tauri-desktop-command-center-for-developers-4ijp","Post: Why I built an ultra-lightweight Rust and Tauri desktop command center.","50%"),
 T("10b-post","https://dev.to/kingupe/how-i-built-a-zero-install-multi-gigabyte-p2p-file-transfer-engine-in-the-browser-with-webrtc--1doe","Post: How I built a zero-install P2P file transfer engine in the browser.","50%"),
 T("11-ports","https://upendradasanayaka.com","Upendra Dasanayaka is a software engineer from Sri Lanka, a full stack developer at W3S Solutions and a final-year BSc (Hons) Computer Science student."),
 T("11a-portfolio","https://upendradasanayaka.com","Portfolio",P), T("11b-linkedin","https://www.linkedin.com/in/upendra-dasanayaka/","LinkedIn",P), T("11c-dev","https://dev.to/kingupe","DEV",P),
 T("11d-youtube","https://www.youtube.com/@upendra_dasanayaka","YouTube",P), T("11e-x","https://x.com/Upe_Dasanayaka","X",P), T("11f-email","mailto:upendrauniversity@gmail.com","Email",P),
]
(ROOT/"README.md").write_text(f'<p>{"".join(tiles)}</p>\n', encoding="utf-8")
