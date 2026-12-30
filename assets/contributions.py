"""Contributions as an ASCII city at night: one tower per day. Usage: GITHUB_TOKEN=... contributions.py out.svg"""
import datetime, json, os, random, sys, urllib.request
Q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}'
req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q, "variables": {"u": "Pampaj7"}}).encode(),
                             {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
cal = json.load(urllib.request.urlopen(req, timeout=60))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [d for w in cal["weeks"] for d in w["contributionDays"]]; top = max(d["contributionCount"] for d in days) or 1
streak = run = 0
for d in days: run = run + 1 if d["contributionCount"] else 0; streak = max(streak, run)

CW, CH, COLS, ROWS, GROUND, SHOW, TALL = 10, 19, 116, 32, 28, 36, 19
rng = random.Random(days[-1]["date"]); grid = {}                    # (col, row) -> (char, class)
def put(x, y, s, c):
    for k, q in enumerate(s):
        if q != " " and 0 <= x + k < COLS and 0 <= y < ROWS: grid[x + k, y] = (q, c)
for _ in range(95): put(rng.randrange(2, COLS - 2), rng.randrange(1, GROUND - 6), rng.choice(".'.'`*+."), "s%d" % rng.randrange(3))
for x, y in [q for q in grid if q[1] < 4 and q[0] < 52 or q[1] < 9 and q[0] > COLS - 18]: del grid[x, y]
for k, l in enumerate(["  _..._  ", ".::'   `.", ":::     :", ":::     :", "`::.   .'", "  `':..' "]): put(COLS - 16, 2 + k, l, "m")
recent = days[-SHOW:]; hot = max(range(SHOW), key=lambda i: recent[i]["contributionCount"])
for i, d in enumerate(recent):
    n, x = d["contributionCount"], 4 + i * 3; h = 1 + round((TALL - 1) * (n / top) ** .5) if n else 0; day = datetime.date.fromisoformat(d["date"])
    if not h: put(x, GROUND - 1, "...", "g"); continue
    c = "h" if n >= .5 * top else "b" if n >= .12 * top else "a"
    for y in range(GROUND - h, GROUND):
        for k in range(3): grid.pop((x + k, y), None)
        put(x, y, "|", c); put(x + 2, y, "|", c); put(x + 1, y, *(("#", "w%d" % rng.randrange(4)) if rng.random() < .55 else (":", "o")))
    grid.pop((x + 1, GROUND - h - 1), None); put(x, GROUND - h - 1, ".-.", c)
    if i == hot: put(x + 1, GROUND - h - 2, "|", "h"); put(x + 1, GROUND - h - 3, "*", "r")
    if day.day == 1 or i == 0: put(x, GROUND + 1, f"{day:%b}", "t")
    elif day.weekday() == 0 and day.day > 2: put(x, GROUND + 1, str(day.day), "g")
put(1, GROUND, "=" * (COLS - 2), "g")
put(4, 1, f'{cal["totalContributions"]:,} contributions in the last year', "T"); put(4, 2, f"one tower per day, last {SHOW} days", "t")
put(4, ROWS - 2, f"tallest: {top}   longest streak: {streak} days", "t")
runs = []
for y in range(ROWS):
    x = 0
    while x < COLS:
        if (x, y) not in grid: x += 1; continue
        c = grid[x, y][1]; s = ""; x0 = x
        while (x, y) in grid and grid[x, y][1] == c or (c in "tT" and s and (x + 1, y) in grid and grid[x + 1, y][1] == c): s += grid.get((x, y), (" ",))[0]; x += 1
        e = s.replace("&", "&amp;").replace("<", "&lt;"); runs.append(f'<text x="{20 + x0 * CW}" y="{16 + y * CH}" class="{c}" textLength="{len(s) * CW}">{e}</text>')
open(sys.argv[1], "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {ROWS * CH + 12}" role="img" aria-label="{cal["totalContributions"]} contributions in the last year, drawn as an ASCII city at night with one tower per day">
<style>text{{font:700 16.6px ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono","Liberation Mono",monospace;white-space:pre}}
.g{{fill:#3a4a63}}.t{{fill:#919ba8}}.T{{fill:#e6edf3}}.m{{fill:#fff3dc}}.a{{fill:#2a62c4}}.b{{fill:#5aa2ee}}.h{{fill:#ffc76b}}.o{{fill:#22304a}}.r{{fill:#ff9a3c;animation:k 1.4s steps(1) infinite}}
.w0,.w1,.w2,.w3{{fill:#ffc76b;animation:k 7s steps(1) infinite}}.w1{{animation-duration:11s;animation-delay:-3s}}.w2{{animation-duration:9s;animation-delay:-6s}}.w3{{animation:none}}
.s0,.s1,.s2{{fill:#7f93b2;animation:k 3s ease-in-out infinite}}.s1{{animation-delay:-1s}}.s2{{animation-delay:-2s}}@keyframes k{{50%{{opacity:.15}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect width="1200" height="{ROWS * CH + 12}" rx="16" fill="#0d131d"/>{"".join(runs)}</svg>''')
