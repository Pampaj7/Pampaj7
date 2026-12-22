import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.expanduser("~/github-profile/assets/"); W,H=1200,640; BG=(17,22,31); INK=(230,237,243); DIM=(145,155,168)
def font(sz,w=500):
    f=ImageFont.truetype("/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf",sz); f.set_variation_by_axes([100,w] if f.get_variation_axes()[0]["maximum"]<=200 else [w,100]); return f
def rounded(im,r):
    s=4; m=Image.new("L",(im.width*s,im.height*s)); ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r*s,255); im=im.convert("RGBA"); a=np.minimum(np.array(im)[...,3],np.array(m.resize(im.size,Image.LANCZOS))); im.putalpha(Image.fromarray(a)); return im
def save(c,n): rounded(c,28).save(R+n,quality=90,method=6)
def txt(d,x,y,parts,anchor="ls"):
    w=sum(d.textlength(t,font=f) for t,f,_ in parts); x=x-w/2 if anchor=="ms" else x
    for t,f,c in parts: d.text((x,y),t,font=f,fill=c,anchor="ls"); x+=d.textlength(t,font=f)
# TETHER: CREStereo column of the paper figure (2000x650), same frame before/after
q=Image.open("in/TETHER-drends_qualitative.png").convert("RGB"); k=2000/1500
def trim(b):
    im=np.array(q.crop([round(v*k) for v in b])).astype(int); d=np.abs(im-im[0,0]).max(2)>14
    ys=np.nonzero(d.mean(1)>.9)[0]; xs=np.nonzero(d.mean(0)>.9)[0]; im=im[ys.min()+3:ys.max()-2,xs.min()+3:xs.max()-2]
    g=((im.min(2)>120)&(im.max(2)-im.min(2)<26)); g=np.array(Image.fromarray((g*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)))>0
    im[g]=(44,51,63); return Image.fromarray(im.astype(np.uint8))
c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c)
for x,b,lab,mm,col in((40,(951,57,1181,239),"frozen network","25.6 mm",(255,176,72)),(615,(951,287,1181,469),"with TETHER","13.5 mm",(178,120,255))):
    p=trim(b).resize((545,436),Image.LANCZOS); c.paste(rounded(p,14).convert("RGB"),(x,40),rounded(p,14))
    txt(d,x,540,[(mm,font(50,750),INK)]); txt(d,x,588,[("depth error on this frame, "+lab,font(28),DIM)])
save(c,"tether-still.webp")
# FORMA: distance maps from the paper figure (1758x1149)
al=Image.open("in/FORMA-alignment.png").convert("RGB"); k=1758/1500
def cut(b,h):
    im=al.crop([round(v*k) for v in b]); a=np.array(im); m=Image.fromarray(np.where(a.min(2)>240,0,255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); im.putalpha(m); return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c); F=[(594,148,850,468),(600,572,844,860),(925,163,1156,452),(924,578,1156,854)]; hs=[345,311,312,298]
for (b,h,x,mm,win) in zip(F,hs,(165,433,765,1030),("10.08","5.02","2.08","2.19"),(0,1,1,0)):
    f=cut(b,h); c.paste(f,(x-f.width//2,415-h),f); txt(d,x,472,[("AB"[[0,1,0,1][(165,433,765,1030).index(x)]]+"  ",font(34,750),INK if win else DIM),(mm+" mm",font(34,750 if win else 450),INK if win else DIM)],"ms")
d.line((597,60,597,590),fill=(48,56,70),width=2)
for x,a,b in((302,"Keep size: ","B is closer"),(892,"Remove size: ","A is closer")): txt(d,x,565,[(a,font(36),DIM),(b,font(36,750),INK)],"ms")
save(c,"forma-still.webp")
s=Image.open("in/folio-releases-look-liquid-glass-light.webp").convert("RGB"); s=s.resize((W,round(W*s.height/s.width)),Image.LANCZOS).crop((0,0,W,H)); save(s,"folio-still.webp")
S=Image.new("RGB",(W+40,H*3+80),"#fff"); 
for i,n in enumerate(("tether","forma","folio")): im=Image.open(R+n+"-still.webp"); S.paste(im,(20,20+i*(H+20)),im)
S.resize((S.width*3//4,S.height*3//4)).save("cards.png")
