"""Tiny ASCII renderer: luminance and colour grids in, character frames out."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"; CW, CH = 6, 12
SET = " .'`,:;-~_=+*!|/\\()<>^\"irlcvxzsoeaunXYZCUO0QdbkhwmMW8&B%$#@"
def atlas(cw=CW, ch=CH, chars=SET):
    S = 8; f = ImageFont.truetype(FONT, 100); w = f.getlength("M"); f = ImageFont.truetype(FONT, int(100 * cw * S / w)); a, d = f.getmetrics(); G = []
    for c in chars:
        im = Image.new("L", (cw * S, ch * S)); ImageDraw.Draw(im).text((0, (ch * S - a - d) / 2), c, 255, font=f); G.append(np.asarray(im.resize((cw, ch), Image.BOX), np.float32) / 255)
    return np.stack(G)
GLYPH = atlas(); COV = GLYPH.mean((1, 2)); _o = [SET.index(c) for c in " .'`,:;~+*=!ilcvxzsoeanuXYZCU0Qdbkhwm8&B%$#@MW"]
_o = sorted(_o, key=lambda i: COV[i]); RAMP_I = np.array(_o); RAMP_C = COV[RAMP_I] / COV[RAMP_I].max()
LUT = RAMP_I[np.array([np.argmin(np.abs(RAMP_C - v)) for v in np.linspace(0, 1, 256)])]
EDGE = np.array([SET.index(c) for c in "|/-\\"])
def chars(lum, edge=0.0, src=None):
    """lum in 0..1 per cell; strong gradients become strokes that follow the contour."""
    idx = LUT[np.clip(lum * 255, 0, 255).astype(int)]
    if edge:
        g = cv2.GaussianBlur((lum if src is None else src).astype(np.float32), (0, 0), .8); gx = cv2.Sobel(g, -1, 1, 0) / CW; gy = cv2.Sobel(g, -1, 0, 1) / CH
        m = np.hypot(gx, gy) * 6; a = (np.degrees(np.arctan2(gy, gx)) % 180 + 22.5) // 45 % 4; k = (m > edge) & (lum > .06); idx = np.where(k, EDGE[np.array([0, 1, 2, 3])[a.astype(int)]], idx)
    return idx
def paint(idx, rgb, bg):
    r, c = idx.shape; g = GLYPH[idx][..., None]; im = np.asarray(bg, np.float32) * (1 - g) + rgb[:, :, None, None, :] * g
    return Image.fromarray(np.clip(im.transpose(0, 2, 1, 3, 4).reshape(r * CH, c * CW, 3), 0, 255).astype(np.uint8))
