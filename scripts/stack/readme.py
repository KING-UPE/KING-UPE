"""python3 scripts/stack/readme.py   redraw assets/stack/ and rebuild README.md (needs: pip install uharfbuzz fonttools)"""
import stack, tower
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
stack.write(ROOT/"assets/stack")
T = lambda f, href, alt, w="100%": f'<a href="{href}"><img src="assets/stack/{f}.svg" width="{w}" align="top" alt="{alt}"></a>'
tiles = [
 T("1-desk","https://upendradasanayaka.com","Upendra Dasanayaka, software engineer from Sri Lanka, at his desk. Open the portfolio."),
 T("2-wakemeup","https://wakemeup.upendradasanayaka.com","App layer: WakeMeUp, an Android alarm that wakes you before your bus or train stop."),
 T("3-devdeck","https://king-upe.github.io/DevDeck/","Process layer: DevDeck, a desktop app that runs your projects and stops ghost processes."),
 T("4-flux","https://flux.upendradasanayaka.com","Network layer: FluX sends files straight from one device to another."),
 T("5a-sortflow","https://king-upe.github.io/SortFlow/","Algorithm layer: SortFlow shows quicksort, merge sort and heap sort step by step.","33.33%"),
 T("5b-goalgains","https://github.com/KING-UPE/GoalGains","GoalGains tracks calories and macros on Android.","33.33%"),
 T("5c-alphabetz","https://alphabatz.vercel.app","AlphaBetz rewrites your sentence in any English tense.","33.33%"),
 T("6-bluesignal","https://github.com/KING-UPE/Fish_Game","Engine layer: Blue Signal, a factory game in Unreal Engine 5. Two of five phases are playable."),
 T("7-ctf","https://tryhackme.com/p/KINGUPE","Silicon layer: Huntress CTF, all 65 challenges solved and 35th of 6,951 teams with team Zero_Day."),
]
(ROOT/"README.md").write_text(f'''<p>{"".join(tiles)}</p>

I'm **Upendra Dasanayaka**, a software engineer from Sri Lanka. I work as a full stack developer at W3S Solutions, and I'm in the final year of a BSc (Hons) in Computer Science.

[Portfolio](https://upendradasanayaka.com) | [LinkedIn](https://www.linkedin.com/in/upendra-dasanayaka/) | [DEV](https://dev.to/kingupe) | [YouTube](https://www.youtube.com/@upendra_dasanayaka) | [X](https://x.com/Upe_Dasanayaka) | [Email](mailto:upendrauniversity@gmail.com)

<details>
<summary><b>Open the Blue Signal tower in 3D</b> and turn it around with your mouse</summary>

```stl
{tower.stl()}
```

</details>

### How each project works

| Project | Built with | Read more |
|---|---|---|
| WakeMeUp | Kotlin, Jetpack Compose | [Website](https://wakemeup.upendradasanayaka.com), [notes](docs/wakemeup.md) |
| DevDeck | Rust, Tauri, JavaScript | [Code](https://github.com/KING-UPE/DevDeck), [notes](docs/devdeck.md) |
| FluX | Next.js, TypeScript, WebRTC | [Code](https://github.com/KING-UPE/FluX), [notes](docs/flux.md) |
| Blue Signal | Unreal Engine 5, C++ | [Code](https://github.com/KING-UPE/Fish_Game), [notes](docs/blue-signal.md) |
| SortFlow | JavaScript | [Code](https://github.com/KING-UPE/SortFlow), [notes](docs/sortflow.md) |
| GoalGains | Java, Firebase | [Code](https://github.com/KING-UPE/GoalGains), [notes](docs/goalgains.md) |
| AlphaBetz | React, Tailwind CSS | [Code](https://github.com/KING-UPE/AlphaBetz), [notes](docs/alphabetz.md) |

### Writing

- [Why I built an ultra-lightweight Rust and Tauri desktop command center](https://dev.to/kingupe/why-i-built-an-ultra-lightweight-rust-tauri-desktop-command-center-for-developers-4ijp)
- [How I built a zero-install P2P file transfer engine in the browser](https://dev.to/kingupe/how-i-built-a-zero-install-multi-gigabyte-p2p-file-transfer-engine-in-the-browser-with-webrtc--1doe)
''', encoding="utf-8")
