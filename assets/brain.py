import math
L=[("$","python leonardo.py --mode researcher --sleep 0","#e6edf3"),("[init]","florence ok, philadelphia ok, aalborg ok","#b4dcff"),("[data]","reading pure noise... found a face","#5aa2ee"),("[train]","step 1: depth flickers","#ffc76b"),("[train]","step 2: depth flickers less","#ffc76b"),("[warn]","coffee buffer low, refilling","#ff9a3c"),("[eval]","reviewer 2 is not convinced","#ff9a3c"),("[train]","resuming from checkpoint","#ffc76b")]
T=16; css=[];txt=[];t=.4
for i,(a,b,c) in enumerate(L):
    n=len(a)+1+len(b); d=n*.035; p0,p1=100*t/T,100*(t+d)/T; y=112+i*37; w=n*11.3+8
    css.append(f"@keyframes t{i}{{0%,{p0:.2f}%{{transform:scaleX(0)}}{p1:.2f}%,96%{{transform:scaleX(1)}}96.1%,100%{{transform:scaleX(0)}}}}#c{i} rect{{animation:t{i} {T}s steps({n}) infinite;transform-origin:40px 0}}")
    txt.append(f'<clipPath id="c{i}"><rect x="40" y="{y-26}" width="{w:.0f}" height="36"/></clipPath><text x="40" y="{y}" clip-path="url(#c{i})" textLength="{n*11.3:.0f}" xml:space="preserve"><tspan fill="{c}" font-weight="700">{a}</tspan><tspan fill="{"#e6edf3" if i==0 else "#b6c0cc"}"> {b}</tspan></text>'); t+=d+.75
X=[760,868,976,1072]; NL=[4,6,6,3]; C=["#2a62c4","#5aa2ee","#b4dcff","#ff9a3c"]; yy=lambda l,k:222+(k-(NL[l]-1)/2)*(52 if NL[l]<6 else 46)
e=[];p=[];q=0
for l in range(3):
    for a in range(NL[l]):
        for b in range(NL[l+1]):
            d=f"M{X[l]} {yy(l,a):.0f}L{X[l+1]} {yy(l+1,b):.0f}"; e.append(d); q+=1
            if (a*7+b*5+l*3)%4==0: p.append(f'<path d="{d}" stroke="{C[l]}" pathLength="1" class="p" style="animation-delay:{l*.55+((a*3+b)%5)*.31-6:.2f}s"/>')
n=[]
for l in range(4):
    for k in range(NL[l]): n.append(f'<circle cx="{X[l]}" cy="{yy(l,k):.0f}" r="11" fill="{C[l]}" class="n" style="animation-delay:{l*.55+k*.23-6:.2f}s"/>')
for k,s in enumerate(["noise","stereo","faces","coffee"]): n.append(f'<text x="{X[0]-22}" y="{yy(0,k)+6:.0f}" text-anchor="end" style="font-size:18px" fill="#919ba8">{s}</text>')
for k,s in enumerate(["depth","shape","papers"]): n.append(f'<text x="{X[3]+22}" y="{yy(3,k)+6:.0f}" style="font-size:18px" fill="#e6edf3">{s}</text>')
open("brain.svg","w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" role="img" aria-label="A terminal training Leonardo as if he were a model, next to a small neural network turning noise, stereo, faces and coffee into depth, shape and papers">
<style>text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;font-size:19px}}
.p{{stroke-width:3;stroke-linecap:round;stroke-dasharray:.16 1.2;animation:p 2.2s linear infinite}}@keyframes p{{from{{stroke-dashoffset:.16}}to{{stroke-dashoffset:-1.04}}}}
.n{{animation:n 2.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes n{{0%,100%{{transform:scale(.8);opacity:.6}}50%{{transform:scale(1.25);opacity:1}}}}
{"".join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="1200" height="420" rx="28" fill="#11161f"/><circle cx="46" cy="42" r="8" fill="#ff9a3c"/><circle cx="72" cy="42" r="8" fill="#ffc76b"/><circle cx="98" cy="42" r="8" fill="#b4dcff"/>
{"".join(txt)}<path d="{"".join(e)}" stroke="#2b3442" stroke-width="1.2" fill="none"/>{"".join(p)}{"".join(n)}</svg>''')
