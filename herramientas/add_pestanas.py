# -*- coding: utf-8 -*-
"""Pestañas del navegador y vista previa (idempotente). Para todas las páginas HTML:
  - título de la pestaña con un patrón único: «<Título> · <Tipo> · Vibraciones» (índice: «Vibraciones: exploradores interactivos (ENES Juriquilla, UNAM)»);
  - rótulo de la cabecera «Vibraciones · Unidad N · tema X · Pilar K» (como «Teoría Electromagnética · Unidad 1 · tema 1.1»);
  - ícono (favicon SVG y PNG, apple-touch-icon, manifest), theme-color, og:image y twitter:card.
Uso: python3 add_pestanas.py CARPETA   (requiere favicon.svg, favicon-32.png, favicon-16.png, apple-touch-icon.png, og-image.png, site.webmanifest)"""
import json, os, re, sys, html
D = sys.argv[1]; esc = lambda t: html.escape(t, quote=True)
BASE = "https://elodiestrupiechonski.github.io/vibraciones-exploradores/"
T = json.load(open(os.path.join(D, "temario.json"), encoding="utf-8")); P = T["paginas"]
unidad = {}
for u in T["unidades"]:
    for f in u.get("paginas", []) + u.get("apoyo", []): unidad[f] = u["n"]
fund = set(T["fundamentos"]["paginas"]); proy = set(T["proyectos"]["paginas"]); repaso = set(T["repaso"]["paginas"])
def tipo(f):
    if f in proy: return "Herramienta de proyecto"
    if f in repaso: return "Autoevaluación"
    if f == "normas.html": return "Guía de consulta"
    if f == "tutorial_phyphox.html": return "Tutorial interactivo"
    return "Explorador interactivo"
def pilar(f):
    m = re.match(r"(Pilar \d+)", P[f]["corto"]); return m.group(1) if m else None
def rotulo(f):
    p = P[f]
    if f in fund: return "Vibraciones · Fundamentos · " + pilar(f)
    if f in proy: return "Vibraciones · Apoyo a los proyectos"
    if f in repaso: return "Vibraciones · Repaso · Unidades 1 a 8"
    n = unidad.get(f); partes = ["Vibraciones", f"Unidad {n}"]
    if p.get("tema"): partes.append(p["tema"])
    if pilar(f): partes.append(pilar(f))
    elif f == "tutorial_phyphox.html": partes.append("Tutorial")
    elif f == "normas.html": partes.append("Normas")
    return " · ".join(partes)
ICONOS = """<!-- pestanas:inicio -->
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#1F3864">
<meta property="og:image" content="%(b)sog-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Exploradores interactivos de Vibraciones, ENES Juriquilla, UNAM">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="%(b)sog-image.png">
<!-- pestanas:fin -->
""" % {"b": BASE}
cambios = 0
for f in sorted(x for x in os.listdir(D) if x.endswith(".html")):
    p = os.path.join(D, f); s = open(p, encoding="utf-8").read(); o = s
    titulo = "Vibraciones: exploradores interactivos (ENES Juriquilla, UNAM)" if f == "index.html" else f"{P[f]['titulo']} · {tipo(f)} · Vibraciones"
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{esc(titulo)}</title>", s, count=1, flags=re.S)
    if f != "index.html":
        s = re.sub(r'(<span class="hk">).*?(</span>)', lambda m: m.group(1) + esc(rotulo(f)) + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', lambda m: m.group(1) + esc(titulo) + m.group(2), s, count=1)
    else:
        s = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', lambda m: m.group(1) + esc(titulo) + m.group(2), s, count=1)
    s = re.sub(r"<!-- pestanas:inicio -->.*?<!-- pestanas:fin -->\n?", "", s, flags=re.S)
    assert s.count("</head>") == 1, f
    s = s.replace("</head>", ICONOS + "</head>", 1)
    if s != o: open(p, "w", encoding="utf-8").write(s); cambios += 1
print("pestañas: %d páginas actualizadas" % cambios)
