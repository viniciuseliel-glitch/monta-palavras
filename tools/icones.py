# Gera os ícones do app (PWA) em docs/icones/. Rodar: python tools/icones.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S = 1024
SAIDA = os.path.join(os.path.dirname(__file__), '..', 'docs', 'icones')
os.makedirs(SAIDA, exist_ok=True)

def fundo():
    im = Image.new('RGB', (S, S)); px = im.load()
    for y in range(S):
        for x in range(S):
            d = min((((x - S * .3) ** 2 + (y - S * .2) ** 2) ** .5) / (S * 1.1), 1)
            a, b = (92, 48, 190), (18, 10, 43)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * d) for i in range(3))
    return im.convert('RGBA')

def peca(im, x0, y0, w, cor, base, letra=None, fonte=None, cor_letra=(255, 255, 255)):
    sb = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sb).rounded_rectangle((x0, y0 + w * .1, x0 + w, y0 + w * 1.12), w * .18, fill=(0, 0, 0, 120))
    im.alpha_composite(sb.filter(ImageFilter.GaussianBlur(w * .06)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0 + w * .07, x0 + w, y0 + w * 1.07), w * .18, fill=base)
    d.rounded_rectangle((x0, y0, x0 + w, y0 + w), w * .18, fill=cor)
    if letra: d.text((x0 + w / 2, y0 + w / 2 + w * .02), letra, font=fonte, fill=cor_letra, anchor='mm')

def bola(im, cx, cy, r, letra, fonte):
    sb = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sb).ellipse((cx - r, cy - r + r * .2, cx + r, cy + r * 1.2), fill=(0, 0, 0, 130))
    im.alpha_composite(sb.filter(ImageFilter.GaussianBlur(r * .12)))
    d = ImageDraw.Draw(im)
    d.ellipse((cx - r, cy - r + r * .14, cx + r, cy + r * 1.14), fill=(179, 122, 0, 255))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 184, 0, 255))
    d.ellipse((cx - r * .78, cy - r * .86, cx + r * .5, cy + r * .2), fill=(255, 214, 90, 255))
    d.text((cx, cy + r * .04), letra, font=fonte, fill=(61, 42, 0), anchor='mm')

im = fundo()
# palavra montada no alto (peças brancas), letras redondas embaixo
BR, BR_B = (255, 255, 255, 255), (185, 168, 232, 255)
w = S * .16; gap = S * .025; x = (S - (4 * w + 3 * gap)) / 2
f = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(w * .6))
for i, l in enumerate('MONTA'[:4]):
    peca(im, x + i * (w + gap), S * .16, w, BR, BR_B, 'MAPA'[i], f, (42, 20, 96))
fb = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(S * .1))
pos = [(.2, .62), (.4, .56), (.6, .56), (.8, .62), (.3, .8), (.5, .76), (.7, .8)]
for (px_, py_), l in zip(pos, 'APMRAOS'):
    bola(im, S * px_, S * py_, S * .085, l, fb)
im = im.convert('RGB')
for n in (512, 192, 180, 96):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(SAIDA, f'icone-{n}.png'), optimize=True)
print('ok')
