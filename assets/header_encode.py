import sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
mode,w,step,q,aq,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
bg={"dark":"#0b1117","light":"#ffffff"}[mode]; ks=[]; k=0.
while k<200: ks.append(int(k)); k+=step
def load(k):
    im=Image.open(f"f_{mode}/{k:04d}.png"); im.load()
    if aq<0: b=Image.new("RGB",im.size,bg); b.paste(im,(0,0),im); im=b
    return im.resize((w,round(420*w/1200)),Image.LANCZOS) if w!=1200 else im
with ThreadPoolExecutor(4) as e: fr=list(e.map(load,ks))
kw={} if aq<0 else {"alpha_quality":aq}
fr[0].save(out,save_all=True,append_images=fr[1:],duration=round(10000/len(ks)),loop=0,quality=q,method=4,**kw)
