# -*- coding: utf-8 -*-
"""Añade a index.html la sección «Para llevar» con el PDF del cuaderno de bolsillo (idempotente, bloque cuaderno:inicio/fin)."""
import sys, os, re
D = sys.argv[1]; ip = os.path.join(D, "index.html"); s = open(ip, encoding="utf-8").read()
PDF = "Vibraciones_cuaderno_de_bolsillo.pdf"
css = """<!-- cuaderno:css:inicio -->
<style>
  a.card.cuad{display:flex;gap:22px;align-items:center;flex-wrap:wrap}
  .cuad .cuad-t{flex:1 1 320px;min-width:0} .cuad h3{margin:0 0 6px;font-family:var(--f-tit);font-size:20px;color:var(--navy)}
  .cuad p{margin:0 0 8px;font-size:14px;color:var(--muted)} .cuad .cuad-b{display:inline-block;font-weight:600;color:var(--blue);font-size:14px}
  .cuad .cuad-m{flex:0 0 auto;font-family:var(--mono,"IBM Plex Mono",monospace);font-size:12px;color:var(--faint);line-height:1.6}
</style>
<!-- cuaderno:css:fin -->"""
bloque = f"""<!-- cuaderno:inicio -->
  <section><div class="sect"><div class="sk">Para llevar<small>PDF para leer</small></div><h2>Cuaderno de bolsillo</h2><p>Resumen de las ocho unidades con fórmulas, figuras, problemas resueltos y por resolver (con las respuestas aparte), formulario y glosario con referencias cruzadas.</p></div>
<div class="grid" style="grid-template-columns:1fr">
<a class="card cuad" href="{PDF}" target="_blank" rel="noopener">
<div class="cuad-t"><h3>Vibraciones: cuaderno de bolsillo para practicar leyendo</h3>
<p>48 páginas en formato media carta. En la versión PDF, los términos y las páginas son enlaces: llevan al glosario, al formulario y al mapa del curso, y el código QR de la página 3 regresa a este portal.</p>
<span class="cuad-b">Abrir el PDF →</span></div>
<div class="cuad-m">PDF · 48 páginas<br>139.7 × 215.9 mm<br>CC BY 4.0</div>
</a></div></section>
<!-- cuaderno:fin -->"""
s = re.sub(r"<!-- cuaderno:css:inicio -->.*?<!-- cuaderno:css:fin -->\n?", "", s, flags=re.S)
s = re.sub(r"<!-- cuaderno:inicio -->.*?<!-- cuaderno:fin -->\n?", "", s, flags=re.S)
s = s.replace("</head>", css + "\n</head>", 1)
m = re.search(r"\n  <section><div class=\"sect\"><div class=\"sk\">Fundamentos", s)
assert m, "no se encontró la sección Fundamentos"
s = s[:m.start()] + "\n  " + bloque + "\n" + s[m.start():]
open(ip, "w", encoding="utf-8").write(s); print("cuaderno añadido a", ip)
