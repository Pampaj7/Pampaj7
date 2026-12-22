"""Animated project cards (reuses the static card helpers)."""
import os, re, math
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cards.py")).read(); exec(src[:src.index("c=Image.new")].replace("v*k)","v*2000/1500)")); exec(src[src.index("al=Image.open"):src.index("c=Image.new",src.index("al=Image.open"))].replace("v*k)","v*1758/1500)"))
FPS=15; COR=np.array(rounded(Image.new("RGB",(W,H)),28))[...,3]; HOT=(255,176,72); GRN=(122,184,250); PNK=(217,115,13)
ez=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0),1))
def out(fr,n,q=60):
    fs=[]
    for f in fr: f=f.convert("RGBA"); f.putalpha(Image.fromarray(COR)); fs.append(f.resize((1000,533),Image.LANCZOS))
    fs[0].save(R+n,save_all=True,append_images=fs[1:],duration=round(1000/FPS),loop=0,quality=q,method=4,allow_mixed=True); print(n,os.path.getsize(R+n)//1024,"K",len(fs))
# TETHER: a scan line sweeps between the frozen network and TETHER on the same frame
a,b=[trim(x).resize((680,544),Image.LANCZOS) for x in((951,57,1181,239),(951,287,1181,469))]
fr=[]; N=FPS*6
for i in range(N):
    t=i/N; u=ez((t-.10)/.32) if t<.55 else 1-ez((t-.62)/.30); X=round(680*u)
    p=a.copy(); p.paste(b.crop((0,0,X,544)),(0,0)); c=Image.new("RGB",(W,H),BG); m=rounded(p,16); c.paste(m.convert("RGB"),(48,48),m); d=ImageDraw.Draw(c)
    if 0<X<680:
        for w,k in((13,.18),(7,.4),(3,1)): 
            g=Image.new("L",(w,560),int(255*k)); c.paste(Image.new("RGB",g.size,(255,255,255)),(48+X-w//2,40),g)
    txt(d,48+22,48+44,[("+ TETHER" if u>.5 else "frozen network",font(30,700),(255,255,255))])
    for y,l,v,col,k in((170,"frozen network",25.6,HOT,1-u*.72),(370,"+ TETHER",13.5,GRN,.28+u*.72)):
        f=lambda z:tuple(round(B*(1-k)+z_*k) for B,z_ in zip(BG,z)); txt(d,780,y,[(f"{v} mm",font(66,750),f(INK))]); txt(d,780,y+42,[(l,font(30),f(DIM))])
        d.rounded_rectangle((780,y+66,1152,y+82),8,fill=(36,44,56)); d.rounded_rectangle((780,y+66,780+372*v/25.6,y+82),8,fill=f(col))
    txt(d,780,560,[("depth error on this frame",font(26),DIM)]); fr.append(c)
out(fr,"tether.webp")
# FORMA: distance between faces is the distance; toggling size changes who is closer
Rf=cut((44,385,252,641),270); A1,B1,A2,B2=[cut(x,300) for x in((594,148,850,468),(600,572,844,860),(925,163,1156,452),(924,578,1156,854))]
sc=lambda im,h:im.resize((round(im.width*h/im.height),round(h)),Image.LANCZOS); mix=lambda x,y,u:x if u<=0 else y if u>=1 else Image.blend(x,y.resize(x.size),u)
fr=[]; N=FPS*7
for i in range(N):
    t=i/N; u=ez((t-.30)/.16) if t<.7 else 1-ez((t-.82)/.16); c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c); cy=292
    da,db=10.08+(2.08-10.08)*u,5.02+(2.19-5.02)*u; pa,pb=228+20*da,228+20*db; xa,xb=600-pa+30,600+pb-0
    fa=sc(mix(A1,A2,u),318+(270-318)*u); fb=sc(mix(B1,B2,u),266+4*u); y=520
    for im,x in((Rf,600),(fa,xa),(fb,xb)): c.paste(im,(round(x-im.width/2),cy-im.height//2),im)
    txt(d,600,480,[("reference",font(28),DIM)],"ms")
    still=u in(0,1) or u<.02 or u>.98; win="B" if u<.5 else "A"
    for n,x,v in(("A",xa,da),("B",xb,db)):
        on=still and n==win; txt(d,x,488,[(n+"  ",font(36,750),GRN if on else INK),(f"{v:.2f} mm" if still else "",font(36,750 if on else 450),GRN if on else DIM)],"ms")
        if on:
            s=.5+.5*math.sin(i*.55); d.rounded_rectangle((x-62,508,x+62,550),21,fill=tuple(round(z*(.78+.22*s)) for z in GRN)); d.text((x,529),"closer",font=font(27,750),fill=BG,anchor="mm")
    for k,(l,x0) in enumerate((("keep size",430),("remove size",610))):
        on=(u>.5)==bool(k); d.rounded_rectangle((x0,572,x0+166,614),21,fill=PNK if on else (36,44,56)); d.text((x0+83,593),l,font=font(25,700 if on else 500),fill=(255,255,255) if on else DIM,anchor="mm")
    txt(d,600,68,[("Which face is closer to the reference?",font(38,700),INK)],"ms"); fr.append(c)
out(fr,"forma.webp")
# Folio: the handwritten page writes itself
s=Image.open("in/folio-releases-look-liquid-glass-light.webp").convert("RGB"); s=s.resize((W,round(W*s.height/s.width)),Image.LANCZOS).crop((0,0,W,H))
rows=[(190,262,412,775,9),(262,312,405,740,9),(312,344,415,705,8),(344,374,415,775,8),(374,456,412,850,13),(456,525,470,810,8),(525,590,412,590,6),(590,619,412,620,6),(619,640,412,640,4)]
arr=np.array(s); blank=arr.copy(); paper=np.median(arr[520:535,650:890],axis=(0,1)).astype(np.uint8)
for y0,y1,x0,x1,_ in rows: blank[y0:y1,392:890]=paper
tot=sum(r[4] for r in rows); hold,pre=26,4; fr=[]
for i in range(pre+tot+hold):
    k=i-pre; f=blank.copy(); pen=None
    for y0,y1,x0,x1,n in rows:
        u=min(max(k/n,0),1); xe=round(x0-8+(x1-x0+20)*u) if u<1 else 890; f[y0:y1,392:xe]=arr[y0:y1,392:xe] if u else f[y0:y1,392:xe]
        if 0<=k<n: pen=(xe,(y0+y1)//2+round(9*math.sin(i*2.1)))
        k-=n
    im=Image.fromarray(f)
    if pen:
        d=ImageDraw.Draw(im); x,y=pen; d.line((x,y,x+44,y-66),fill=(40,28,96),width=13); d.line((x+6,y-9,x+42,y-63),fill=(108,82,240),width=8); d.polygon([(x-1,y+2),(x+1,y-12),(x+11,y-7)],fill=(40,28,96))
    fr.append(im)
out(fr[-hold:]+fr[:-hold],"folio.webp",72)
S=Image.new("RGB",(2000,1599+40),"#fff")
for r_,n in enumerate(("tether","forma","folio")):
    im=Image.open(R+n+".webp")
    for q_,z in enumerate((.02,.36) if n!="folio" else (.02,.6)): im.seek(int(im.n_frames*z)); x=im.convert("RGBA"); S.paste(x,(q_*1000,r_*546),x)
S.resize((1400,1147)).save("anim.png")
