# -*- coding: utf-8 -*-
"""Alinea la estructura de index.html con la del sitio de Teoría Electromagnética (idempotente).
  1. Tarjetas en el formato TEM: etiqueta, título, descripción y «Abrir» (se retiran la línea de acción y las viñetas).
  2. La ruta sugerida pasa del encabezado a la sección de fundamentos, donde se aplica.
  3. Los subtemas del programa se pliegan en «Subtemas del programa» (el índice deja de ser un muro de chips).
  4. Las notas «Dónde se trabaja» usan el color de enlace del sitio.
Uso: python3 estructura_tem.py CARPETA"""
import sys, os, re
D = sys.argv[1]; ip = os.path.join(D, "index.html"); s = open(ip, encoding="utf-8").read()
# 1
s = re.sub(r'\n?[ \t]*<div class="ce">.*?</div>', "", s, flags=re.S)
s = re.sub(r'\n?[ \t]*<div class="cp">.*?</div>', "", s, flags=re.S)
# 2
m = re.search(r'\n?[ \t]*<div class="ruta">.*?</div>(?=\s*</header>)', s, flags=re.S)
if m:
    ruta = m.group(0).strip(); s = s.replace(m.group(0), "", 1)
    k = s.index('<div class="sk">Fundamentos'); g = s.index('<div class="grid">', k)
    s = s[:g] + ruta + "\n" + s[g:]
# 3
s = s.replace('<ul class="sub">', '<details class="subtemas"><summary>Subtemas del programa</summary><ul class="sub">')
s = re.sub(r'(<details class="subtemas"><summary>[^<]*</summary><ul class="sub">.*?</ul>)(?!</details>)', r'\1</details>', s, flags=re.S)
s = s.replace('<details class="subtemas"><summary>Subtemas del programa</summary><details class="subtemas"><summary>Subtemas del programa</summary>', '<details class="subtemas"><summary>Subtemas del programa</summary>')
# CSS
css = """<!-- estructura:css:inicio -->
<style>
  .nota a{color:var(--blue)} .nota a:hover{text-decoration:underline}
  details.subtemas{margin-top:10px;font-size:13.5px;color:var(--muted)}
  details.subtemas>summary{cursor:pointer;font-family:var(--mono,"IBM Plex Mono",monospace);font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--accent);list-style:none}
  details.subtemas>summary::-webkit-details-marker{display:none} details.subtemas>summary::before{content:"▸ ";} details.subtemas[open]>summary::before{content:"▾ ";}
  details.subtemas>ul.sub{margin-top:8px}
  .sect + .ruta, section > .ruta{margin:14px 0 4px}
</style>
<!-- estructura:css:fin -->"""
s = re.sub(r"<!-- estructura:css:inicio -->.*?<!-- estructura:css:fin -->\n?", "", s, flags=re.S)
s = s.replace("</head>", css + "\n</head>", 1)
open(ip, "w", encoding="utf-8").write(s); print("estructura alineada en", ip)
