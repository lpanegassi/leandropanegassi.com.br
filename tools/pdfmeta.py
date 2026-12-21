#!/usr/bin/env python3
"""Preenche título, autor e assunto dos PDFs dos materiais. Requer pypdf.

    python3 tools/pdfmeta.py
"""
import json, os
from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
for m in json.load(open("data/materiais.json", encoding="utf-8")):
    p = f"materiais-ricos/pdf/{m['slug']}.pdf"
    r = PdfReader(p)
    meta = {"/Title": m["titulo"], "/Author": "Leandro Panegassi",
            "/Subject": m["resumo"], "/Keywords": f"Digital Analytics, Martech, {m['tema']}"}
    if all(r.metadata.get(k) == v for k, v in meta.items()):
        continue
    w = PdfWriter(clone_from=r)
    w.add_metadata({**{k: v for k, v in r.metadata.items()}, **meta})
    w.compress_identical_objects()
    with open(p, "wb") as f:
        w.write(f)
    print(p, os.path.getsize(p) // 1024, "KB")
