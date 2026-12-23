"""Community gradient descent. Usage: game.py state.json board.svg [player direction]. Prints a Markdown reply."""
import datetime, json, math, os, random, re, sys
N, DAILY = 15, 20
MOVES = {"up-left": (-1, 0), "down-right": (1, 0), "up-right": (0, -1), "down-left": (0, 1)}

def new_round(n, winners, moves):
    rng = random.Random(); start = [rng.randrange(2, N - 2), rng.randrange(2, N - 2)]
    goal = rng.choice([(i, j) for i in range(1, N - 1) for j in range(1, N - 1) if abs(i - start[0]) + abs(j - start[1]) >= 9])
    traps = [(rng.uniform(1, N - 2), rng.uniform(1, N - 2), rng.uniform(.3, .55), rng.uniform(1.2, 1.9)) for _ in range(5)]
    a, b = rng.uniform(0, 6), rng.uniform(0, 6)
    def f(i, j):
        z = 1.15 + .09 * math.sin(i * .9 + a) + .09 * math.cos(j * .8 + b) - 1.1 * math.exp(-((i - goal[0]) ** 2 + (j - goal[1]) ** 2) / 22)
        return z - sum(w * math.exp(-((i - x) ** 2 + (j - y) ** 2) / (2 * s * s)) for x, y, w, s in traps)
    h = [[f(i, j) for j in range(N)] for i in range(N)]
    h[goal[0]][goal[1]] = min(map(min, h)) - .12
    lo, hi = min(map(min, h)), max(map(max, h))
    return {"round": n, "h": [[round((v - lo) / (hi - lo), 3) for v in r] for r in h], "goal": list(goal), "path": [start],
            "last": None, "winners": winners, "moves": moves, "today": {}}

def play(s, who, way):
    """Returns the new state and the text of the reply."""
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", who) or way not in MOVES: return s, "I did not understand that move, so the ball stayed where it was."
    day = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    if s["today"].get("day") != day: s["today"] = {"day": day}
    if s["today"].get("@" + who, 0) >= DAILY: return s, f"That is {DAILY} moves today. Early stopping: come back tomorrow."
    i, j = s["path"][-1]; di, dj = MOVES[way]; i, j = i + di, j + dj
    if not (0 <= i < N and 0 <= j < N): return s, "That is the edge of the landscape. Try another direction."
    old = loss(s); s["today"]["@" + who] = s["today"].get("@" + who, 0) + 1
    s["path"].append([i, j]); s["last"] = who; s["moves"][who] = s["moves"].get(who, 0) + 1; new = loss(s)
    if [i, j] == s["goal"]:
        n, steps = s["round"], len(s["path"]) - 1; s = new_round(n + 1, s["winners"] + [{"round": n, "who": who, "steps": steps}], s["moves"]); s["last"] = who
        return s, f"**You found the global minimum!** Round {n} is over after {steps} steps, and your name goes on the board. A new landscape is ready."
    return s, f"Loss {old:.3f} → **{new:.3f}**, " + ("downhill. Keep going." if new < old else "uphill. Sometimes that is how you leave a local minimum.")

def loss(s): i, j = s["path"][-1]; return s["h"][i][j]

RAMP = [(255, 154, 60), (255, 199, 107), (255, 243, 220), (180, 220, 255), (90, 162, 238), (42, 98, 196)]   # low is warm
def ramp(u, k=1.0):
    u = min(max(u, 0), 1) * (len(RAMP) - 1); i = min(int(u), len(RAMP) - 2); f = u - i
    return "#%02x%02x%02x" % tuple(round((a + (b - a) * f) * k) for a, b in zip(RAMP[i], RAMP[i + 1]))

def draw(s):
    A, B, O, H = (25.5, 12.4), (-25.5, 12.4), (425, 152), 105
    seen = {(i + a, j + b) for i, j in s["path"] for a in (-1, 0, 1) for b in (-1, 0, 1)}
    def top(i, j, z): return O[0] + i * A[0] + j * B[0], O[1] + i * A[1] + j * B[1] - z
    def z(i, j): return 6 + H * s["h"][i][j] if (i, j) in seen else 0
    def quad(p, c, extra=""): return '<path d="M%sZ" fill="%s"%s/>' % ("L".join("%.1f %.1f" % q for q in p), c, extra)
    out = []
    for i in range(N):
        for j in range(N):
            h = z(i, j); t = [top(i, j, h), top(i + .93, j, h), top(i + .93, j + .93, h), top(i, j + .93, h)]
            if (i, j) in seen:
                c = lambda k: ramp(s["h"][i][j], k); d = [(x, y + h) for x, y in t]
                out.append(quad([t[3], t[2], d[2], d[3]], c(.6)) + quad([t[1], t[2], d[2], d[1]], c(.4)) + quad(t, c(1)))
            else: out.append(quad(t, "#182131", ' class="f" style="animation-delay:-%.1fs"' % ((i * 7 + j * 11) % 40 / 10)))
    c = [top(i + .46, j + .46, z(i, j) + 9) for i, j in s["path"]]; x, y = c[-1]
    trail = '<path d="M%s" class="t"/>' % "L".join("%.1f %.1f" % p for p in c[-14:]) if len(c) > 1 else ""
    hop = ""
    if len(c) > 1:
        (a, b), (p, q) = c[-2], c[-1]
        hop = f'<animateMotion dur="3.2s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;.22;1" path="M{a - x:.1f} {b - y:.1f}Q{(a - p) / 2:.1f} {min(b, q) - y - 46:.1f} 0 0"/>'
    ball = f'<g transform="translate({x:.1f} {y:.1f})"><g>{hop}<circle r="19" class="g"/><circle r="9" fill="#fff"/></g></g>'
    R = [f'<text x="800" y="100" class="k">loss</text><text x="800" y="158" class="v">{loss(s):.3f}</text>',
         f'<text x="985" y="100" class="k">step</text><text x="985" y="158" class="v">{len(s["path"]) - 1}</text>',
         f'<text x="800" y="200" class="k">last move: <tspan fill="#e6edf3">{s["last"] or "nobody yet"}</tspan></text>', '<text x="800" y="262" class="h">Found the minimum</text>']
    w = s["winners"][-4:][::-1]
    R += [f'<text x="800" y="{296 + 32 * k}" class="k"><tspan fill="#ffc76b">{e["who"]}</tspan>  round {e["round"]}, {e["steps"]} steps</text>' for k, e in enumerate(w)] or ['<text x="800" y="296" class="k">Nobody yet. Be the first.</text>']
    m = sorted(s["moves"].items(), key=lambda e: -e[1])[:3]
    if m: R.append('<text x="800" y="452" class="h">Most steps</text>' + "".join(f'<text x="800" y="{486 + 30 * k}" class="k"><tspan fill="#b4dcff">{a}</tspan>  {b}</text>' for k, (a, b) in enumerate(m)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 580" role="img" aria-label="Round {s["round"]}: the ball is at loss {loss(s):.3f} after {len(s["path"]) - 1} steps">
<style>text{{font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;white-space:pre}}
.k{{font-size:22px;fill:#919ba8}}.v{{font-size:52px;font-weight:750;fill:#e6edf3}}.h{{font-size:24px;font-weight:700;fill:#e6edf3}}
.f{{animation:f 4s ease-in-out infinite}}@keyframes f{{50%{{fill:#22304a}}}}
.t{{fill:none;stroke:#fff;stroke-width:2.5;stroke-dasharray:2 8;stroke-linecap:round;opacity:.8;animation:t 1s linear infinite}}@keyframes t{{to{{stroke-dashoffset:-10}}}}
.g{{fill:#fff;opacity:.2;animation:g 1.6s ease-in-out infinite}}@keyframes g{{50%{{r:27px;opacity:.07}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1200" height="580" rx="28" fill="#11161f"/><text x="48" y="76" font-size="40" font-weight="750" fill="#e6edf3">Round {s["round"]}</text>
{"".join(out)}{trail}{ball}{"".join(R)}</svg>'''

if __name__ == "__main__":
    f, svg = sys.argv[1:3]
    s = json.load(open(f)) if os.path.exists(f) else new_round(1, [], {})
    if len(sys.argv) == 5: s, msg = play(s, sys.argv[3], sys.argv[4]); print(msg)
    json.dump(s, open(f, "w")); open(svg, "w").write(draw(s))
