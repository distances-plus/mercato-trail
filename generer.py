#!/usr/bin/env python3
"""Régénère index.html depuis donnees.json (données embarquées)."""
import json, pathlib
base = pathlib.Path(__file__).parent
data = json.loads((base/"donnees.json").read_text(encoding="utf-8"))
tpl = (base/"template.html").read_text(encoding="utf-8")
html = tpl.replace("/*__DONNEES__*/", json.dumps(data, ensure_ascii=False))
(base/"index.html").write_text(html, encoding="utf-8")
print(f"index.html régénéré : {len(html)//1024} Ko, {len(data['mercato'])} mouvements officiels, maj {data['maj']}")
