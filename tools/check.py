#!/usr/bin/env python3
"""Testes de aceite estáticos do site (sem rede). Rode: python3 tools/check.py"""
import glob, html, json, os, re, sys
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://leandropanegassi.com.br"
fails, notes = [], []
pages = sorted(p for p in glob.glob("**/*.html", recursive=True) if not p.startswith(("tools/", "data/", "google")))


def local(u, base):
    u = u.split("#")[0].split("?")[0]
    if u.startswith(SITE):
        u = u[len(SITE):]
    if not u.startswith("/"):
        u = "/" + os.path.normpath(os.path.join(os.path.dirname(base), u))
    p = u.lstrip("/")
    return os.path.join(p, "index.html") if (p == "" or p.endswith("/") or os.path.isdir(p)) else p


for p in pages:
    s = open(p, encoding="utf-8").read()
    head = s.split("</head>")[0]
    is404 = p == "404.html"
    if 'lang="pt-BR"' not in s[:200]:
        fails.append(f"{p}: sem lang pt-BR")
    for tag, rx in [("title", r"<title>(.*?)</title>"), ("description", r'<meta name="description" content="([^"]*)"'),
                    ("canonical", r'<link rel="canonical" href="([^"]+)"'), ("og:image", r'<meta property="og:image" content="([^"]+)"')]:
        m = re.search(rx, head)
        if not m and not (is404 and tag != "title"):
            fails.append(f"{p}: sem {tag}")
        elif m and tag == "title":
            n = len(html.unescape(m.group(1)))
            if not 50 <= n <= 60 and not is404:
                notes.append(f"title fora de 50-60 ({n}): {p}")
        elif m and tag == "description":
            n = len(html.unescape(m.group(1)))
            if not 140 <= n <= 160:
                notes.append(f"description fora de 140-160 ({n}): {p}")
        elif m and tag in ("canonical", "og:image"):
            if not m.group(1).startswith(SITE):
                fails.append(f"{p}: {tag} não absoluto")
            elif not os.path.exists(local(m.group(1), p)):
                fails.append(f"{p}: {tag} aponta para arquivo inexistente {m.group(1)}")
    h1 = len(re.findall(r"<h1[\s>]", s))
    if h1 != 1:
        fails.append(f"{p}: {h1} h1")
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            data = json.loads(j)
            if re.search(r'"date(Published|Modified)"', j) and "blog/" in p:
                d = json.load(open("data/posts-datas.json"))
                if os.path.basename(os.path.dirname(p)) not in d:
                    fails.append(f"{p}: data no JSON-LD sem fonte em posts-datas.json")
        except json.JSONDecodeError as e:
            fails.append(f"{p}: JSON-LD inválido ({e})")
    for img in re.findall(r"<img [^>]*>", s):
        if not re.search(r'alt="[^"]+"', img):
            fails.append(f"{p}: imagem sem alt {img[:80]}")
        if "width=" not in img or "height=" not in img:
            fails.append(f"{p}: imagem sem width/height {img[:80]}")
    for u in re.findall(r'(?:href|src)="([^"]+)"', s):
        if u.startswith(("mailto:", "#", "data:", "http://", "https://")) and not u.startswith(SITE):
            continue
        if not os.path.exists(local(u, p)):
            fails.append(f"{p}: link quebrado {u}")
    if re.search(r'href="[^"]*\?[^"]*@', s):
        fails.append(f"{p}: dado pessoal em query string")

# sitemap
tree = ET.parse("sitemap.xml")
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locs = [e.text for e in tree.findall(".//s:loc", ns)]
for u in locs:
    if not u.startswith(SITE) or not os.path.exists(local(u, "index.html")):
        fails.append(f"sitemap: URL sem arquivo {u}")
public = {SITE + "/" + (os.path.dirname(p) + "/" if p.endswith("index.html") and os.path.dirname(p) else "") for p in pages if p != "404.html"}
for u in sorted(public - set(locs)):
    fails.append(f"sitemap: página fora do sitemap {u}")
for pdf in glob.glob("materiais-ricos/pdf/*.pdf"):
    if f"{SITE}/{pdf}" not in locs:
        fails.append(f"sitemap: PDF fora do sitemap {pdf}")
    if os.path.getsize(pdf) > 1024 * 1024:
        fails.append(f"{pdf}: acima de 1 MB")
robots = open("robots.txt").read()
if f"Sitemap: {SITE}/sitemap.xml" not in robots or re.search(r"Disallow:\s*/\S", robots):
    fails.append("robots.txt: sitemap ausente ou bloqueio indevido")
ET.parse("feed.xml")

print(f"{len(pages)} páginas, {len(locs)} URLs no sitemap")
print("\nFALHAS:" if fails else "\nFALHAS: nenhuma")
for f in fails:
    print(" -", f)
print("\nAVISOS (dependem do dono, não bloqueiam):" if notes else "")
for n in notes:
    print(" -", n)
sys.exit(1 if fails else 0)
