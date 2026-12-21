#!/usr/bin/env python3
"""Gera as imagens de compartilhamento (1200x630) em /og/. Requer Pillow.

    python3 tools/og.py
"""
import glob, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
W, H = 1200, 630
TINTA, SINAL, OSSO, NEVOA = (14, 17, 22), (25, 195, 125), (243, 240, 232), (169, 176, 188)
os.makedirs("og", exist_ok=True)


def font(size, wght=700):
    f = ImageFont.truetype("fonts/space-grotesk-latin.woff2", size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def save(im, name):
    im.convert("RGB").save(f"og/{name}.jpg", "JPEG", quality=86, optimize=True, progressive=True)


# posts: capa 1600x640 escalada para a largura e centralizada no fundo Tinta
for capa in glob.glob("blog/img/*-capa.jpg"):
    slug = os.path.basename(capa)[:-9]
    src = Image.open(capa).convert("RGB")
    src = src.resize((W, round(src.height * W / src.width)), Image.LANCZOS)
    im = Image.new("RGB", (W, H), TINTA)
    im.paste(src, (0, (H - src.height) // 2))
    save(im, f"post-{slug}")

# materiais: capa do PDF à esquerda, título à direita
import json
for m in json.load(open("data/materiais.json", encoding="utf-8")):
    im = Image.new("RGB", (W, H), TINTA)
    capa = Image.open(f"materiais-ricos/t/{m['slug']}.jpg").convert("RGB")
    ch = H - 80
    capa = capa.resize((round(capa.width * ch / capa.height), ch), Image.LANCZOS)
    im.paste(capa, (60, 40))
    d = ImageDraw.Draw(im)
    x = 60 + capa.width + 56
    d.text((x, 120), f"{m['capitulo'].upper()} · PDF", font=font(24, 500), fill=SINAL)
    words, lines, cur = m["titulo"].split(), [], ""
    f = font(50)
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > W - x - 60 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    for i, l in enumerate(lines):
        d.text((x, 175 + i * 60), l, font=f, fill=OSSO)
    d.text((x, H - 90), "Leandro Panegassi", font=font(26, 600), fill=OSSO)
    d.text((x, H - 58), "Digital Analytics · Martech · CRO", font=font(20, 500), fill=NEVOA)
    save(im, f"material-{m['slug']}")

# home: retrato à direita, nome e descritor à esquerda
im = Image.new("RGB", (W, H), TINTA)
foto = Image.open("img/leandro-panegassi.jpg").convert("RGB").resize((H, H), Image.LANCZOS)
im.paste(foto, (W - H, 0))
d = ImageDraw.Draw(im)
d.rectangle([W - H - 14, H - 120, W - H, H], fill=SINAL)
d.text((64, 150), "DIGITAL ANALYTICS · MARTECH · CRO", font=font(22, 500), fill=SINAL)
d.text((64, 200), "Leandro", font=font(86), fill=OSSO)
d.text((64, 290), "Panegassi", font=font(86), fill=OSSO)
d.text((64, 420), "O sinal dentro do dado.", font=font(30, 500), fill=NEVOA)
save(im, "home")
print("ok:", len(glob.glob("og/*.jpg")), "imagens")
