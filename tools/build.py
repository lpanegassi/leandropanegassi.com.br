#!/usr/bin/env python3
"""Gera os arquivos derivados do site a partir das páginas e de data/*.json.

Rode na raiz do repositório antes de cada commit:  python3 tools/build.py

O que ele faz (é idempotente, pode rodar quantas vezes quiser):
- páginas de cada material em /materiais-ricos/<slug>/
- bloco de SEO no <head> de cada página (canonical, Open Graph, JSON-LD)
- breadcrumb visível, caixa de autor e link para o material nos posts
- sitemap.xml, feed.xml, llms.txt e llms-full.txt

Datas de publicação vêm só de data/posts-datas.json. Sem data, o campo não é gerado.
"""
import html
import json
import os
import re
import subprocess
from datetime import date, datetime, timezone
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

SITE = "https://leandropanegassi.com.br"
PERSON_ID = SITE + "/#person"
WEBSITE_ID = SITE + "/#website"
AUTOR = "Leandro Panegassi"
DESCRITOR = "Digital Analytics · Martech · CRO (Conversion Rate Optimization)"
BIO = ("Consultor, especialista e referência em Digital Analytics e Martech no Brasil. Há mais de "
       "15 anos ajudo empresas de médio e grande porte a estruturar dados e operações digitais "
       "para decidir melhor em marketing, produto e tecnologia.")
VERDE = "#19C37D"

esc = lambda s: html.escape(s, quote=True)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    old = read(p) if os.path.exists(p) else None
    if old != s:
        with open(p, "w", encoding="utf-8") as f:
            f.write(s)


def text(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def jsonld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + "</script>")


def put_block(s, name, content, where):
    """Troca o conteúdo entre <!--name--> e <!--/name-->, ou insere antes de `where`."""
    block = f"<!--{name}-->{content}<!--/{name}-->"
    pat = re.compile(rf"<!--{name}-->.*?<!--/{name}-->", re.S)
    if pat.search(s):
        return pat.sub(lambda m: block, s, count=1)
    i = s.find(where)
    assert i >= 0, (name, where)
    return s[:i] + block + s[i:]


def strip_head_seo(s):
    """Remove canonical, og, twitter e JSON-LD soltos (fora dos blocos gerados)."""
    head, body = s.split("</head>", 1)
    head = re.sub(r"<!--seo-->.*?<!--/seo-->", "", head, flags=re.S)
    head = re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:[^>]*>|<meta name="twitter:[^>]*>', "", head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
    return head + "</head>" + body


def git_lastmod(path):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path],
                             capture_output=True, text=True, check=True).stdout.strip()
        if out and not subprocess.run(["git", "diff", "--quiet", "HEAD", "--", path]).returncode:
            return out
    except subprocess.CalledProcessError:
        pass
    return date.today().isoformat()


def breadcrumb_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def breadcrumb_html(items):
    parts = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{esc(n)}</span>')
        else:
            parts.append(f'<a href="{u.replace(SITE, "")}">{esc(n)}</a>')
    return '<nav class="bc" aria-label="Trilha de navegação">' + '<span aria-hidden="true">/</span>'.join(parts) + "</nav>"


BC_CSS = (".bc{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font:500 12px 'IBM Plex Mono',monospace;"
          "letter-spacing:.08em;text-transform:uppercase;color:#A9B0BC;margin:0 0 18px}"
          ".bc a{color:#A9B0BC;text-decoration:none}.bc a:hover{color:#F3F0E8}"
          ".bc span[aria-current]{color:#F3F0E8;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}"
          "a:focus-visible{outline:2px solid #19C37D;outline-offset:3px}")


def ensure_css(s, css, key):
    if f"/*{key}*/" in s:
        s = re.sub(rf"/\*{key}\*/.*?/\*/{key}\*/", lambda m: f"/*{key}*/{css}/*/{key}*/", s, flags=re.S)
        return s
    i = s.find("</style>")
    return s[:i] + f"/*{key}*/{css}/*/{key}*/" + s[i:]


def seo_head(title, desc, url, image, og_type, graph):
    tags = (f'<link rel="canonical" href="{url}">'
            f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="pt_BR">'
            f'<meta property="og:site_name" content="{AUTOR}">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{image}">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<link rel="alternate" type="application/rss+xml" title="Blog | {AUTOR}" href="/feed.xml">')
    return tags + jsonld({"@context": "https://schema.org", "@graph": graph})


def person_ref():
    return {"@type": "Person", "@id": PERSON_ID, "name": AUTOR, "url": SITE + "/"}


# ---------------------------------------------------------------- dados
MATERIAIS = json.loads(read("data/materiais.json"))
GLOSSARIO = json.loads(read("data/glossario.json"))
DATAS = json.loads(read("data/posts-datas.json")) if os.path.exists("data/posts-datas.json") else {}
GEO = json.loads(read("data/posts-geo.json")) if os.path.exists("data/posts-geo.json") else {}

POSTS = []
for slug in sorted(os.listdir("blog")):
    p = f"blog/{slug}/index.html"
    if not os.path.isfile(p):
        continue
    s = read(p)
    art = re.search(r"<article>(.*?)</article>", s, re.S).group(1)
    POSTS.append({
        "slug": slug,
        "titulo": text(re.search(r"<h1[^>]*>(.*?)</h1>", art, re.S).group(1)),
        "lead": text(re.search(r'<p class="lead">(.*?)</p>', art, re.S).group(1)),
        "categoria": text(re.search(r'<div class="k">(.*?)</div>', art, re.S).group(1)),
        "meta_title": text(re.search(r"<title>(.*?)</title>", s).group(1)),
        "meta_desc": html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1)),
        "path": p,
    })
POST = {p["slug"]: p for p in POSTS}
MAT_DO_POST = {}
for m in MATERIAIS:
    for sl in m["posts"]:
        MAT_DO_POST.setdefault(sl, m)


def og_img(kind, slug):
    return f"{SITE}/og/{kind}-{slug}.jpg"


# ------------------------------------------------- páginas dos materiais
def build_material_pages():
    base = read("materiais-ricos/index.html")
    head = base.split("</head>")[0]
    header = re.search(r"<header>.*?</header>", base, re.S).group(0).replace(' class="on"', "")
    header = header.replace('<a href="/materiais-ricos/">', '<a class="on" href="/materiais-ricos/">')
    footer = re.search(r"<footer>.*?</footer>", base, re.S).group(0)
    dl_icon = re.search(r'<a class="dl"[^>]*>(<svg.*?</svg>)', base, re.S).group(1)
    css = (".mp{padding:56px 0 90px;display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:56px;align-items:start}"
           ".mp h1{font-size:clamp(34px,5vw,56px)}.mp .lead{color:#F3F0E8;font-size:21px;line-height:1.5;margin:22px 0 0}"
           ".mp p{color:#C9CDD3;font-size:17px;line-height:1.7}.mp h2{font:700 26px/1.2 'Space Grotesk';letter-spacing:-.02em;margin:44px 0 14px}"
           ".mp ol,.mp ul{padding-left:22px;color:#C9CDD3;font-size:17px;line-height:1.6}.mp li{margin:8px 0}"
           ".num{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px;list-style:none;padding:0!important}"
           ".num li{background:#171C24;border:1.5px solid #2A313C;border-radius:16px;padding:18px;margin:0}"
           ".num b{display:block;font:700 30px/1 'Space Grotesk';color:#19C37D;margin-bottom:8px}.num small{display:block;margin-top:10px;font:500 12px 'IBM Plex Mono';color:#A9B0BC}"
           ".side{position:sticky;top:24px}.side img{width:100%;height:auto;border-radius:18px;border:1.5px solid #2A313C;display:block}"
           ".side .dl{margin-top:18px;width:100%;justify-content:center}.side small{display:block;color:#A9B0BC;font-size:13px;margin-top:10px;text-align:center}"
           ".rp a{color:#F3F0E8}.rp a:hover{color:#19C37D}"
           "@media (max-width:860px){.mp{grid-template-columns:1fr}.side{position:static;max-width:360px}}")
    out = []
    for m in MATERIAIS:
        sl = m["slug"]
        url = f"{SITE}/materiais-ricos/{sl}/"
        pdf = f"/materiais-ricos/pdf/{sl}.pdf"
        size_kb = round(os.path.getsize(pdf[1:]) / 1024)
        title = f"{m.get('titulo_seo') or m['titulo'] + ' (PDF)'} | {AUTOR}"
        desc = f"{m['capitulo']} da série de Digital Analytics em PDF: {m['resumo']}"
        if len(desc) > 160:
            desc = desc.replace(" em PDF:", ":")
        crumbs = [("Início", SITE + "/"), ("Materiais ricos", SITE + "/materiais-ricos/"), (m["titulo"], url)]
        h = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head)
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h)
        h = re.sub(r'<meta name="claude:search"[^>]*>', "", h)
        h = ensure_css(h, css + BC_CSS, "gen")
        posts = [POST[p] for p in m["posts"] if p in POST]
        graph = [
            {"@type": "Article", "@id": url + "#article", "headline": m["titulo"], "description": desc,
             "image": og_img("material", sl), "inLanguage": "pt-BR", "url": url, "mainEntityOfPage": url,
             "author": person_ref(), "publisher": {"@id": PERSON_ID}, "isPartOf": {"@id": SITE + "/materiais-ricos/#collection"},
             "about": m["tema"],
             "encoding": {"@type": "MediaObject", "encodingFormat": "application/pdf", "contentUrl": SITE + pdf,
                          "name": m["titulo"], "contentSize": f"{size_kb} KB"}},
            breadcrumb_ld(crumbs),
        ]
        body = (f'<main><div class="w"><div style="padding-top:28px">{breadcrumb_html(crumbs)}</div>'
                f'<div class="mp" style="padding-top:8px"><article>'
                f'<div class="k">{esc(m["capitulo"])} · {m["slides"]} slides · PDF</div>'
                f'<h1>{esc(m["titulo"])}</h1>'
                f'<p class="lead">{esc(m["intro"][0])}</p>'
                + "".join(f"<p>{esc(x)}</p>" for x in m["intro"][1:])
                + '<h2>O que o material cobre</h2><ol>' + "".join(f"<li>{esc(t)}</li>" for t in m["topicos"]) + "</ol>"
                + '<h2>Números citados no material</h2><ul class="num">'
                + "".join(f'<li><b>{esc(n["valor"])}</b>{esc(n["texto"])}<small>Fonte: {esc(n["fonte"])}</small></li>' for n in m["numeros"])
                + "</ul>"
                + ('<h2>Leia também no blog</h2><ul class="rp">'
                   + "".join(f'<li><a href="/blog/{p["slug"]}/">{esc(p["titulo"])}</a></li>' for p in posts) + "</ul>" if posts else "")
                + f'</article><aside class="side" aria-label="Download">'
                f'<img src="/materiais-ricos/t/{sl}.webp" width="600" height="750" alt="Capa do material {esc(m["titulo"])}" fetchpriority="high">'
                f'<a class="dl" href="{pdf}" download aria-label="Baixar PDF completo: {esc(m["titulo"])}">{dl_icon}Baixar PDF completo</a>'
                f'<small>PDF · {m["slides"]} slides · {size_kb} KB</small></aside></div></div></main>')
        page = h + "</head><body>" + header + body + footer + "</body></html>"
        page = put_block(strip_head_seo(page), "seo",
                         seo_head(title, desc, url, og_img("material", sl), "article", graph), "</head>")
        write(f"materiais-ricos/{sl}/index.html", page)
        out.append(url)
    return out


# ------------------------------------------------------- listagens
def build_materials_index():
    p = "materiais-ricos/index.html"
    s = read(p)
    for m in MATERIAIS:
        sl = m["slug"]
        s = re.sub(rf'<a class="th" href="/materiais-ricos/pdf/{sl}\.pdf" download aria-label="Baixar ([^"]*)">',
                   lambda x: f'<a class="th" href="/materiais-ricos/{sl}/" aria-label="Ver o material {x.group(1)}">', s)
        s = s.replace(f"<h2>{esc(m['titulo'])}</h2>", f'<h2><a href="/materiais-ricos/{sl}/">{esc(m["titulo"])}</a></h2>')
    s = ensure_css(s, BC_CSS + ".b h2 a{color:inherit;text-decoration:none}.b h2 a:hover{color:#19C37D}", "gen")
    url = SITE + "/materiais-ricos/"
    crumbs = [("Início", SITE + "/"), ("Materiais ricos", url)]
    s = put_block(s, "bc", breadcrumb_html(crumbs), '<section class="h">')
    title = text(re.search(r"<title>(.*?)</title>", s).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    graph = [{"@type": "CollectionPage", "@id": url + "#collection", "url": url, "name": title, "description": desc,
              "inLanguage": "pt-BR", "isPartOf": {"@id": WEBSITE_ID}, "author": person_ref(),
              "hasPart": [{"@type": "Article", "@id": f"{SITE}/materiais-ricos/{m['slug']}/#article",
                           "headline": m["titulo"], "url": f"{SITE}/materiais-ricos/{m['slug']}/"} for m in MATERIAIS]},
             breadcrumb_ld(crumbs)]
    s = put_block(strip_head_seo(s), "seo", seo_head(title, desc, url, og_img("material", MATERIAIS[0]["slug"]), "website", graph), "</head>")
    write(p, s)


# ----------------------------------------------------------- /sobre/
def build_sobre_page():
    base = read("materiais-ricos/index.html")
    head = base.split("</head>")[0]
    header = re.search(r"<header>.*?</header>", base, re.S).group(0).replace(' class="on"', "")
    header = header.replace('<a href="/sobre/">', '<a class="on" href="/sobre/">')
    footer = re.search(r"<footer>.*?</footer>", base, re.S).group(0)
    mail_icon = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
                 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14"/>'
                 '<path d="M3 6l9 7 9-7"/></svg>')
    css = (".sp{padding:56px 0 90px;display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:start}"
           ".sp h1{font-size:clamp(34px,5vw,56px)}.sp .lead{color:#F3F0E8;font-size:21px;line-height:1.5;margin:22px 0 0}"
           ".sp p{color:#C9CDD3;font-size:17px;line-height:1.7}.sp h2{font:700 26px/1.2 'Space Grotesk';letter-spacing:-.02em;margin:44px 0 14px}"
           ".sp article a{color:#19C37D;text-decoration:none}.sp article a:hover{text-decoration:underline}"
           ".sp .side{position:sticky;top:24px;text-align:center}"
           ".sp .side img{width:100%;max-width:220px;height:auto;border-radius:50%;border:1.5px solid #2A313C;display:block;margin:0 auto}"
           ".sp .side .dl{margin-top:18px;width:100%;justify-content:center}.sp .side small{display:block;color:#A9B0BC;font-size:13px;margin-top:10px}"
           "@media (max-width:860px){.sp{grid-template-columns:1fr}.sp .side{position:static;max-width:280px;margin:0 auto}}")
    url = SITE + "/sobre/"
    title = "Sobre Leandro Panegassi | Digital Analytics e Martech"
    desc = ("Quem é Leandro Panegassi, consultor de Digital Analytics, Marketing Analytics e Martech no Brasil: "
            "trajetória, especialidades e a comunidade que fundei.")
    crumbs = [("Início", SITE + "/"), ("Sobre", url)]
    h = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h)
    h = re.sub(r'<meta name="claude:search"[^>]*>', "", h)
    h = ensure_css(h, css + BC_CSS, "gen")
    graph = [
        {"@type": "ProfilePage", "@id": url + "#profile", "url": url, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": WEBSITE_ID}, "mainEntity": {"@id": PERSON_ID}},
        breadcrumb_ld(crumbs),
    ]
    body = (f'<main><div class="w"><div style="padding-top:28px">{breadcrumb_html(crumbs)}</div>'
            f'<div class="sp" style="padding-top:8px"><article>'
            f'<div class="k">Sobre</div><h1>Sobre Leandro Panegassi</h1>'
            f'<p class="lead">Consultor de Digital Analytics, Marketing Analytics e Martech, há mais de 15 anos '
            f'ajudando empresas a decidir com dados em que confiam.</p>'
            f'<p>Comecei como desenvolvedor. A curiosidade por entender o que acontecia com o dado depois que o '
            f'código ia para produção me levou para analytics, primeiro medindo, depois perguntando por que o '
            f'número mudava, até virar a frente principal da minha carreira.</p>'
            f'<p>Passei por consultorias como CI&amp;T, Zoly e Gauge, criei áreas de Digital Analytics do zero em '
            f'um banco, numa HR tech e num grupo de varejo, e já formei mais de 400 profissionais em Google '
            f'Analytics e Google Tag Manager. Hoje lidero a área de Digital Analytics na Leega e toco a Tecla '
            f'Consulting, minha consultoria própria, com mais de 80 projetos entregues em bancos, seguradoras, '
            f'varejo, saúde e bens de consumo.</p>'
            f'<h2>Como atuo hoje</h2>'
            f'<p>No dia a dia, estruturo arquitetura de coleta web, app e server-side, resolvo atribuição e '
            f'incrementalidade de investimento em mídia, construo identidade e CDP (Customer Data Platform) para CRM, e ajudo lideranças a '
            f'decidir com Martech e IA sem perder controle do dado. O detalhe de cada frente está nas '
            f'<a href="/#especialidades">especialidades</a>, na home.</p>'
            f'<h2>Trajetória</h2>'
            f'<p>Empresa por empresa, cargo por cargo: a linha do tempo completa da minha carreira, de '
            f'desenvolvedor a Head de Digital Analytics, está na <a href="/#trajetoria">trajetória profissional</a>, '
            f'na home.</p>'
            f'<h2>Comunidade</h2>'
            f'<p>Em 2018 fundei a <a href="/#comunidade">Tecla Digital Analytics</a>, hoje com mais de 600 membros '
            f'ativos entre WhatsApp e Telegram: o maior grupo independente sobre o tema no Brasil, criado para '
            f'compartilhar conhecimento sem fins lucrativos. Também sou associado à Digital Analytics Association, '
            f'dos Estados Unidos, desde 2022.</p>'
            f'<h2>Fale comigo</h2>'
            f'<p>Para consultoria estratégica, projetos de Martech, treinamentos e palestras, me mande um e-mail.</p>'
            f'</article><aside class="side">'
            f'<img src="/img/leandro-panegassi.webp" width="600" height="600" alt="Foto de {AUTOR}" fetchpriority="high">'
            f'<a class="dl" href="mailto:leandro@tecla.consulting" aria-label="Enviar e-mail para leandro@tecla.consulting">'
            f'{mail_icon}Falar por e-mail</a><small>São Paulo, SP</small></aside></div></div></main>')
    page = h + "</head><body>" + header + body + footer + "</body></html>"
    page = put_block(strip_head_seo(page), "seo", seo_head(title, desc, url, SITE + "/og/home.jpg", "profile", graph), "</head>")
    write("sobre/index.html", page)


def build_glossario_page():
    base = read("materiais-ricos/index.html")
    head = base.split("</head>")[0]
    header = re.search(r"<header>.*?</header>", base, re.S).group(0).replace(' class="on"', "")
    header = header.replace('<a href="/glossario/">', '<a class="on" href="/glossario/">')
    footer = re.search(r"<footer>.*?</footer>", base, re.S).group(0)
    css = (".gp{padding:56px 0 90px;max-width:760px}.gp h1{font-size:clamp(34px,5vw,56px)}"
           ".gp .lead{color:#F3F0E8;font-size:21px;line-height:1.5;margin:22px 0 0}"
           ".gp article{border-top:1px solid #2A313C;margin-top:36px;padding-top:36px}"
           ".gp article:first-of-type{border-top:none;margin-top:44px;padding-top:0}"
           ".gp h2{font:700 24px/1.3 'Space Grotesk';letter-spacing:-.02em;margin:0 0 12px;scroll-margin-top:24px}"
           ".gp p{color:#C9CDD3;font-size:17px;line-height:1.7;margin:0 0 10px}"
           ".gp .rel{font-size:15px}.gp .rel a{color:#19C37D;text-decoration:none}.gp .rel a:hover{text-decoration:underline}"
           ".gp .idx{display:flex;flex-wrap:wrap;gap:8px 14px;list-style:none;padding:0;margin:26px 0 0}"
           ".gp .idx a{color:#A9B0BC;text-decoration:none;font:500 13px 'IBM Plex Mono',monospace}.gp .idx a:hover{color:#19C37D}")
    url = SITE + "/glossario/"
    title = "Glossário de Digital Analytics e Martech | Leandro Panegassi"
    desc = ("Glossário com definições diretas de Martech, CDP, data lake, data warehouse, Consent Mode, CRO e "
            "GTM server-side, com exemplos e posts relacionados.")
    crumbs = [("Início", SITE + "/"), ("Glossário", url)]
    h = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h)
    h = re.sub(r'<meta name="claude:search"[^>]*>', "", h)
    h = ensure_css(h, css + BC_CSS, "gen")
    faq = [{"@type": "Question", "name": g["termo"], "acceptedAnswer": {"@type": "Answer", "text": g["definicao"]}}
           for g in GLOSSARIO]
    graph = [
        {"@type": "FAQPage", "@id": url + "#faq", "url": url, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": WEBSITE_ID}, "author": person_ref(), "mainEntity": faq},
        breadcrumb_ld(crumbs),
    ]
    def rotulo(termo):
        t = termo.rstrip("?")
        for pref in ("O que é uma ", "O que é um ", "O que é "):
            if t.startswith(pref):
                return t[len(pref):]
        return t
    index = "".join(f'<li><a href="#{g["id"]}">{esc(rotulo(g["termo"]))}</a></li>' for g in GLOSSARIO)
    terms = "".join(
        f'<article id="{g["id"]}"><h2>{esc(g["termo"])}</h2><p>{esc(g["definicao"])}</p>'
        + (f'<p class="rel">Relacionado: <a href="{esc(g["relacionado"]["url"])}">{esc(g["relacionado"]["titulo"])}</a></p>'
           if g.get("relacionado") else "")
        + "</article>"
        for g in GLOSSARIO)
    body = (f'<main><div class="w"><div style="padding-top:28px">{breadcrumb_html(crumbs)}</div>'
            f'<div class="gp" style="padding-top:8px">'
            f'<div class="k">Glossário</div><h1>Glossário de Digital Analytics e Martech</h1>'
            f'<p class="lead">Definições diretas, sem rodeio, dos termos mais citados no blog e nos materiais '
            f'— incluindo siglas que se confundem com outra coisa em português.</p>'
            f'<ul class="idx">{index}</ul>{terms}</div></div></main>')
    page = h + "</head><body>" + header + body + footer + "</body></html>"
    page = put_block(strip_head_seo(page), "seo", seo_head(title, desc, url, SITE + "/og/home.jpg", "website", graph), "</head>")
    write("glossario/index.html", page)


def build_blog_index():
    p = "blog/index.html"
    s = read(p)
    url = SITE + "/blog/"
    crumbs = [("Início", SITE + "/"), ("Blog", url)]
    s = ensure_css(s, BC_CSS, "gen")
    s = put_block(s, "bc", breadcrumb_html(crumbs), '<section class="hero">')
    title = text(re.search(r"<title>(.*?)</title>", s).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    graph = [{"@type": "Blog", "@id": url + "#blog", "url": url, "name": title, "description": desc, "inLanguage": "pt-BR",
              "isPartOf": {"@id": WEBSITE_ID}, "author": person_ref(), "publisher": {"@id": PERSON_ID},
              "blogPost": [{"@type": "BlogPosting", "@id": f"{url}{x['slug']}/#post", "headline": x["titulo"],
                            "url": f"{url}{x['slug']}/"} for x in POSTS]},
             breadcrumb_ld(crumbs)]
    first = re.search(r'<a class="c" href="/blog/([^/]+)/"', s).group(1)
    s = put_block(strip_head_seo(s), "seo", seo_head(title, desc, url, og_img("post", first), "website", graph), "</head>")
    write(p, s)


# ------------------------------------------------------------ posts
def build_posts():
    for x in POSTS:
        s = read(x["path"])
        sl = x["slug"]
        url = f"{SITE}/blog/{sl}/"
        crumbs = [("Início", SITE + "/"), ("Blog", SITE + "/blog/"), (x["titulo"], url)]
        s = ensure_css(s, BC_CSS + (
            ".autor{display:flex;gap:18px;align-items:center;margin:48px 0 8px;padding:22px;border:1.5px solid #2A313C;border-radius:18px;background:#171C24}"
            ".autor img{width:72px;height:72px;border-radius:50%;object-fit:cover;flex:none}"
            ".autor p{margin:4px 0!important;font-size:15px!important;line-height:1.5!important;color:#A9B0BC!important}"
            ".autor strong{font:700 18px 'Space Grotesk';color:#F3F0E8}.autor a{color:#19C37D}"
            ".mat{margin:36px 0 0;padding:20px 22px;border-left:3px solid #19C37D;background:#171C24;border-radius:0 14px 14px 0}"
            ".mat p{margin:0!important;font-size:16px!important}.mat a{color:#19C37D;font-weight:600}"
            ".datas{font:500 12px 'IBM Plex Mono';letter-spacing:.06em;color:#A9B0BC;margin-top:6px}"
            ".rd{margin:30px 0 6px;padding:20px 24px;border-left:3px solid #19C37D;background:#171C24;border-radius:0 14px 14px 0}"
            ".rd small{display:block;font:500 12px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#19C37D;margin-bottom:8px}"
            ".rd p{margin:0!important;color:#F3F0E8!important}"
            ".fontes ul{padding-left:22px}.fontes li{font-size:16px!important;margin:8px 0!important}.fontes a{color:#19C37D}"), "gen")
        s = put_block(s, "bc", breadcrumb_html(crumbs), '<div class="k">')
        d = DATAS.get(sl, {})
        datas = ""
        if d.get("publicado"):
            datas = f'Publicado em <time datetime="{d["publicado"]}">{d["publicado"]}</time>'
            if d.get("atualizado") and d["atualizado"] != d["publicado"]:
                datas += f' · Atualizado em <time datetime="{d["atualizado"]}">{d["atualizado"]}</time>'
        s = put_block(s, "datas", f'<div class="datas">{datas}</div>' if datas else "", '<p class="lead">')
        g = GEO.get(sl, {})
        rd = (f'<div class="rd"><small>Resposta direta</small><p>{esc(g["resposta"])}</p></div>') if g.get("resposta") else ""
        if "<!--resposta-->" not in s:
            i = s.find('<div class="by">')
            j = s.find("</div>", i) + len("</div>")
            s = s[:j] + "<!--resposta--><!--/resposta-->" + s[j:]
        s = put_block(s, "resposta", rd, "")
        fontes = ("<section class=\"fontes\"><h2>Fontes</h2><ul>" + "".join(
            f'<li><a href="{esc(f["url"])}" rel="noopener">{esc(f["titulo"])}</a></li>' for f in g.get("fontes", []))
            + "</ul></section>") if g.get("fontes") else ""
        m = MAT_DO_POST.get(sl)
        mat = (f'<aside class="mat"><p>Material relacionado: <a href="/materiais-ricos/{m["slug"]}/">'
               f'{esc(m["titulo"])}</a>, {m["capitulo"].lower()} da série de Digital Analytics em PDF.</p></aside>') if m else ""
        autor = (f'<aside class="autor" aria-label="Sobre o autor"><img src="/img/leandro-panegassi.webp" width="72" height="72" '
                 f'alt="Foto de {AUTOR}" loading="lazy"><div><strong>{AUTOR}</strong><p>{DESCRITOR}</p><p>{esc(BIO)} '
                 f'<a href="/sobre/">Conheça a trajetória</a>.</p></div></aside>')
        s = put_block(s, "extra", fontes + mat + autor, '<a class="back"')
        post = {"@type": "BlogPosting", "@id": url + "#post", "headline": x["titulo"], "description": x["meta_desc"],
                "image": og_img("post", sl), "inLanguage": "pt-BR", "url": url, "mainEntityOfPage": url,
                "articleSection": x["categoria"], "author": person_ref(), "publisher": {"@id": PERSON_ID},
                "isPartOf": {"@id": SITE + "/blog/#blog"}}
        if d.get("publicado"):
            post["datePublished"] = d["publicado"]
            post["dateModified"] = d.get("atualizado", d["publicado"])
        if m:
            post["citation"] = {"@id": f"{SITE}/materiais-ricos/{m['slug']}/#article"}
        s = put_block(strip_head_seo(s), "seo",
                      seo_head(x["meta_title"], x["meta_desc"], url, og_img("post", sl), "article", [post, breadcrumb_ld(crumbs)]),
                      "</head>")
        write(x["path"], s)


# ------------------------------------------------------------- home
def build_home():
    p = "index.html"
    s = read(p)
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    graph = data["@graph"]
    ids = {SITE + "/#leandro": PERSON_ID, SITE + "/#site": WEBSITE_ID}

    def remap(o):
        if isinstance(o, dict):
            return {k: (ids.get(v, v) if k == "@id" and isinstance(v, str) else remap(v)) for k, v in o.items()}
        if isinstance(o, list):
            return [remap(v) for v in o]
        return o
    graph = [remap(n) for n in graph if n.get("@type") not in ("ProfessionalService", "BreadcrumbList")]
    for n in graph:
        if n.get("@type") == "WebSite":
            n["publisher"] = {"@id": PERSON_ID}
    graph.append({"@type": "ProfessionalService", "@id": SITE + "/#servicos", "name": f"{AUTOR}, consultoria em Digital Analytics",
                  "url": SITE + "/", "image": SITE + "/img/leandro-panegassi.jpg", "founder": {"@id": PERSON_ID},
                  "provider": {"@id": PERSON_ID}, "areaServed": {"@type": "Country", "name": "Brasil"},
                  "address": {"@type": "PostalAddress", "addressLocality": "São Paulo", "addressRegion": "SP", "addressCountry": "BR"},
                  "knowsLanguage": "pt-BR",
                  "serviceType": ["Consultoria em Digital Analytics", "Arquitetura de dados de marketing",
                                  "Projetos de Martech", "Treinamentos em Google Analytics e Google Tag Manager", "Palestras"]})
    graph.append(breadcrumb_ld([("Início", SITE + "/")]))
    data["@graph"] = graph
    new = m.group(1) + "\n" + json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/") + "\n" + m.group(3)
    s = s[:m.start()] + new + s[m.end():]
    if 'rel="alternate" type="application/rss+xml"' not in s:
        s = s.replace("</head>", f'<link rel="alternate" type="application/rss+xml" title="Blog | {AUTOR}" href="/feed.xml">\n</head>', 1)
    s = re.sub(r'<meta property="og:image" content="[^"]*">',
               f'<meta property="og:image" content="{SITE}/og/home.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">', s, count=1)
    s = re.sub(r'(<meta property="og:image:height" content="630">)(<meta property="og:image:width"[^>]*><meta property="og:image:height"[^>]*>)+', r"\1", s)
    write(p, s)


# ----------------------------------------------------- arquivos de IA
def build_sitemap(material_urls):
    urls = [("/", "index.html"), ("/blog/", "blog/index.html"), ("/materiais-ricos/", "materiais-ricos/index.html"),
            ("/sobre/", "sobre/index.html"), ("/glossario/", "glossario/index.html")]
    urls += [(f"/blog/{x['slug']}/", x["path"]) for x in POSTS]
    urls += [(f"/materiais-ricos/{m['slug']}/", f"materiais-ricos/{m['slug']}/index.html") for m in MATERIAIS]
    urls += [(f"/materiais-ricos/pdf/{m['slug']}.pdf", f"materiais-ricos/pdf/{m['slug']}.pdf") for m in MATERIAIS]
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    x += [f"  <url><loc>{SITE}{u}</loc><lastmod>{git_lastmod(f)}</lastmod></url>" for u, f in urls]
    x.append("</urlset>")
    write("sitemap.xml", "\n".join(x) + "\n")
    return [SITE + u for u, _ in urls]


def build_feed():
    now = format_datetime(datetime.now(timezone.utc))
    items = []
    for x in POSTS:
        url = f"{SITE}/blog/{x['slug']}/"
        d = DATAS.get(x["slug"], {})
        pub = ""
        if d.get("publicado"):
            pub = f"<pubDate>{format_datetime(datetime.fromisoformat(d['publicado']).replace(hour=12, tzinfo=timezone.utc))}</pubDate>"
        items.append(f"<item><title>{esc(x['titulo'])}</title><link>{url}</link><guid isPermaLink=\"true\">{url}</guid>"
                     f"<description>{esc(x['lead'])}</description><category>{esc(x['categoria'])}</category>{pub}</item>")
    feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>Blog | {AUTOR}</title><link>{SITE}/blog/</link>"
            f'<atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>'
            "<description>Análises sobre Digital Analytics, Martech, coleta server-side, privacidade e arquitetura de dados.</description>"
            f"<language>pt-BR</language><lastBuildDate>{now}</lastBuildDate>" + "".join(items) + "</channel></rss>\n")
    # lastBuildDate muda a cada build; só regrava se os itens mudaram
    if os.path.exists("feed.xml") and re.sub(r"<lastBuildDate>.*?</lastBuildDate>", "", read("feed.xml")) == re.sub(r"<lastBuildDate>.*?</lastBuildDate>", "", feed):
        return
    write("feed.xml", feed)


def post_markdown(x):
    s = read(x["path"])
    art = re.search(r"<article>(.*?)</article>", s, re.S).group(1)
    art = re.sub(r"<!--(bc|datas|extra)-->.*?<!--/\1-->", "", art, flags=re.S)
    art = re.sub(r'<div class="rd"><small>.*?</small><p>(.*?)</p></div>', lambda m: "\n<p><b>Resposta direta:</b> " + m.group(1) + "</p>\n", art, flags=re.S)
    art = re.sub(r'<a class="back".*?</a>', "", art, flags=re.S)
    art = re.sub(r'<div class="(k|by)">.*?</div>', "", art, flags=re.S)
    art = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda m: "\n# " + text(m.group(1)) + "\n", art, flags=re.S)
    art = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda m: "\n## " + text(m.group(1)) + "\n", art, flags=re.S)
    art = re.sub(r"<li>(.*?)</li>", lambda m: "- " + re.sub(r"<b>(.*?)</b>", r"**\1**", m.group(1)) + "\n", art, flags=re.S)
    art = re.sub(r"<p[^>]*>(.*?)</p>", lambda m: "\n" + m.group(1) + "\n", art, flags=re.S)
    art = re.sub(r"<b>(.*?)</b>", r"**\1**", art)
    md = text(re.sub(r"</?(ul|ol)>", "\n", art))
    fontes = GEO.get(x["slug"], {}).get("fontes", [])
    if fontes:
        md += "\n\n## Fontes\n\n" + "\n".join(f"- [{f['titulo']}]({f['url']})" for f in fontes)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def build_llms(home_text):
    L = [f"# {AUTOR}", "",
         f"> Site de {AUTOR}, consultor e estrategista de Digital Analytics, Marketing Analytics e Martech no Brasil "
         f"({DESCRITOR}). Biografia, blog e materiais em PDF sobre coleta, privacidade, arquitetura de dados, identidade e ativação.",
         "", home_text.strip(), "",
         "## Blog", "",
         f"- [Blog]({SITE}/blog/): análises sobre Digital Analytics, Martech, coleta server-side, privacidade e arquitetura de dados."]
    L += [f"- [{x['titulo']}]({SITE}/blog/{x['slug']}/): {x['lead']}" for x in POSTS]
    L += ["", "## Materiais ricos (PDF)", "",
          f"- [Materiais ricos]({SITE}/materiais-ricos/): série de Digital Analytics em quatro capítulos, com página de resumo e PDF de cada um."]
    for m in MATERIAIS:
        L.append(f"- [{m['titulo']}]({SITE}/materiais-ricos/{m['slug']}/): {m['resumo']} PDF: {SITE}/materiais-ricos/pdf/{m['slug']}.pdf")
    L += ["", "## Glossário", "",
          f"- [Glossário]({SITE}/glossario/): definições diretas de Martech, CDP, data lake, data warehouse, "
          "Consent Mode, CRO e GTM server-side."]
    L += [f"- {g['termo']} {g['definicao']}" for g in GLOSSARIO]
    L += ["", "## Contato", "", "Consultoria, treinamentos e palestras: leandro@tecla.consulting", ""]
    write("llms.txt", "\n".join(L))
    full = [f"# {AUTOR}: textos completos do blog", "", f"> Versão em Markdown dos posts de {SITE}/blog/.", ""]
    for x in POSTS:
        full += [f"---", "", f"URL: {SITE}/blog/{x['slug']}/", f"Categoria: {x['categoria']}", "", post_markdown(x), ""]
    write("llms-full.txt", "\n".join(full))


def home_sections_from_llms():
    """Mantém as seções de bio que já estavam no llms.txt (de "## Sobre" até antes do Blog)."""
    t = read("llms.txt")
    m = re.search(r"\n(## (?:Sobre|Página principal).*?)\n## Blog", t, re.S)
    return m.group(1) if m else ""


ICONS = ('<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48">'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">')


def add_icons():
    import glob
    for p in glob.glob("**/*.html", recursive=True):
        if p.startswith(("tools/", "data/", "google")):
            continue
        s = read(p)
        if "<!--icons-->" not in s:
            s = put_block(s, "icons", ICONS, "</head>")
            write(p, s)


def add_analytics():
    """GA4 (gtag.js) com Consent Mode v2: tudo negado até o visitante aceitar no banner (/consent.js).
    O ID fica em data/analytics.json; vazio = remove o GA4 de todas as páginas."""
    import glob
    ga = json.loads(read("data/analytics.json")).get("ga4", "").strip()
    assert not ga or re.fullmatch(r"G-[A-Z0-9]+", ga), ga
    head = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',"
            "analytics_storage:'denied',wait_for_update:500});"
            "try{if(localStorage.getItem('lp-consent')==='granted')gtag('consent','update',{analytics_storage:'granted'})}catch(e){}"
            f"gtag('js',new Date());gtag('config','{ga}');</script>"
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={ga}"></script>'
            '<script defer src="/consent.js"></script>')
    foot = '<span><a href="#cookies" data-lp-cookies>Preferências de cookies</a></span>'
    for p in glob.glob("**/*.html", recursive=True):
        if p.startswith(("tools/", "data/", "google")):
            continue
        s = orig = read(p)
        s = re.sub(r"<!--(ga4|gtm|gtmns|cookies)-->.*?<!--/\1-->", "", s, flags=re.S)
        if ga:
            s = put_block(s, "ga4", head, "</head>")
            s = put_block(s, "cookies", foot, "</div></footer>")
        if s != orig:
            write(p, s)


if __name__ == "__main__":
    home_txt = home_sections_from_llms()
    build_posts()
    build_blog_index()
    mats = build_material_pages()
    build_materials_index()
    build_sobre_page()
    build_glossario_page()
    build_home()
    build_feed()
    build_llms(home_txt)
    add_icons()
    add_analytics()
    urls = build_sitemap(mats)
    write("tools/urls.txt", "\n".join(urls) + "\n")
    print(f"ok: {len(POSTS)} posts, {len(MATERIAIS)} materiais, {len(GLOSSARIO)} termos no glossário, {len(urls)} URLs no sitemap")
