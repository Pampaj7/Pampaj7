"""Contribution calendar as an animated 3D landscape. Usage: GITHUB_TOKEN=... contributions.py out.svg"""
import json, os, sys, urllib.request
Q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date weekday}}}}}}'
req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q, "variables": {"u": "Pampaj7"}}).encode(),
                             {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
cal = json.load(urllib.request.urlopen(req, timeout=60))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = [w["contributionDays"] for w in cal["weeks"]]
days = [d for w in weeks for d in w]; top = max(d["contributionCount"] for d in days) or 1
streak = run = 0
for d in days:
    run = run + 1 if d["contributionCount"] else 0; streak = max(streak, run)

RAMP = [(28, 58, 130), (42, 98, 196), (90, 162, 238), (180, 220, 255), (255, 243, 220), (255, 199, 107), (255, 154, 60)]
def ramp(u, k=1.0):
    u = min(max(u, 0), 1) * (len(RAMP) - 1); i = min(int(u), len(RAMP) - 2); f = u - i
    return "#%02x%02x%02x" % tuple(round((a + (b - a) * f) * k) for a, b in zip(RAMP[i], RAMP[i + 1]))
WEEKS = 26
A, B, O = (36.5, 6.6), (-20.5, 14.5), (182, 226)
def height(c): return 3 if not c else 18 + 150 * (c / top) ** .5
def poly(pts, fill): return '<path d="M%sZ" fill="%s"/>' % ("L".join("%.1f %.1f" % p for p in pts), fill)

out, hops = [], []
for i, week in enumerate(weeks[-WEEKS:]):
    g, best = [], None
    for d in week:
        j, c = d["weekday"], d["contributionCount"]; h = height(c); u = (c / top) ** .5
        x, y = O[0] + i * A[0] + j * B[0], O[1] + i * A[1] + j * B[1]; s = .86
        p = [(x, y), (x + A[0] * s, y + A[1] * s), (x + (A[0] + B[0]) * s, y + (A[1] + B[1]) * s), (x + B[0] * s, y + B[1] * s)]
        t = [(a, b - h) for a, b in p]; col = (lambda k: ramp(.12 + .88 * u, k)) if c else (lambda k: ramp(0, .22 + .12 * k))
        g += [poly([p[3], p[2], t[2], t[3]], col(.62)), poly([p[1], p[2], t[2], t[1]], col(.42)), poly(t, col(1))]
        if c and (best is None or c > best[0]): best = (c, (t[0][0] + t[2][0]) / 2, (t[0][1] + t[2][1]) / 2)
    out.append('<g class="w" style="animation-delay:%.2fs,%.2fs"><title>%s</title>%s</g>' % (i * .05, i * .23 - 6, week[0]["date"], "".join(g)))
    if best: hops.append(best[1:])
path = ""
if hops:
    path = "M%.1f %.1f" % hops[0]
    for (x0, y0), (x1, y1) in zip(hops, hops[1:]): path += "Q%.1f %.1f %.1f %.1f" % ((x0 + x1) / 2, min(y0, y1) - 60 - (x1 - x0) * .3, x1, y1)
ball = f'''<path d="{path}" class="trail" pathLength="1"/><g class="ball"><circle r="17" fill="#ffffff" opacity=".16"/><circle r="7.5" fill="#fff"/>
<animateMotion dur="12s" repeatCount="indefinite" calcMode="paced" path="{path}"/></g>''' if len(hops) > 1 else ""
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 580" role="img" aria-label="{cal["totalContributions"]} contributions in the last year, drawn as a 3D landscape">
<style>
text{{font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
.w{{animation:drop .8s cubic-bezier(.2,1.5,.4,1) backwards,bob 6s ease-in-out infinite}}
.trail{{fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;opacity:.55;stroke-dasharray:.09 1;animation:run 12s linear infinite}}
@keyframes drop{{from{{transform:translateY(-190px);opacity:0}}}}
@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -7px}}}}
@keyframes run{{from{{stroke-dashoffset:.09}}to{{stroke-dashoffset:-.91}}}}
@media (prefers-reduced-motion:reduce){{.w{{animation:none}}.trail,.ball{{display:none}}}}
</style>
<rect width="1200" height="580" rx="28" fill="#11161f"/>
<text x="48" y="76" font-size="46" font-weight="750" fill="#e6edf3">{cal["totalContributions"]:,} contributions</text>
<text x="48" y="112" font-size="23" fill="#919ba8">in the last year. These are the latest {WEEKS} weeks, and an optimizer trying to climb them</text>
{"".join(out)}{ball}
<g font-size="23" fill="#919ba8"><text x="48" y="536">best day <tspan fill="#ffc76b" font-weight="700">{top}</tspan></text><text x="210" y="536">longest streak <tspan fill="#5aa2ee" font-weight="700">{streak} days</tspan></text></g>
</svg>'''
open(sys.argv[1], "w").write(svg)
