"""Packs the frames of header.py. Usage: header_encode.py frames_dir out_name dark|light"""
import sys, glob, os, numpy as np
from PIL import Image
src, out, mode = sys.argv[1:4]; BG = {"dark": (13, 17, 23), "light": (255, 255, 255)}[mode]
fr = [Image.open(f).convert("RGB") for f in sorted(glob.glob(src + "/*.png"))]; n = len(fr); h = fr[0].height
mix = Image.new("RGB", (fr[0].width, h * 5)); [mix.paste(fr[z * n // 5], (0, h * z)) for z in range(5)]; pal = mix.quantize(24, method=Image.Quantize.MAXCOVERAGE, dither=0); q = []
for f in fr: a = np.array(f.quantize(palette=pal, dither=0).convert("RGB")); a[np.abs(np.asarray(f).astype(int) - BG).max(2) < 6] = BG; q.append(Image.fromarray(a))
q[0].save(out + ".webp", save_all=True, append_images=q[1:], duration=round(10000 / n), loop=0, lossless=True, quality=80, method=5); q[0].save(out + "-still.webp", lossless=True); print(out, os.path.getsize(out + ".webp") // 1024, "K", n)
