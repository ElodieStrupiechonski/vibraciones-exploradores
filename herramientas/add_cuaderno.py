# -*- coding: utf-8 -*-
"""Añade a index.html la sección «Para leer y practicar» con el PDF del cuaderno de bolsillo, con el mismo formato que
el «Librito de bolsillo» del sitio de Teoría Electromagnética (idempotente, bloque cuaderno:inicio/fin).
Uso: python3 add_cuaderno.py CARPETA"""
import sys, os, re
D = sys.argv[1]; ip = os.path.join(D, "index.html"); s = open(ip, encoding="utf-8").read()
PDF = "Vibraciones_cuaderno_de_bolsillo.pdf"
bloque = f"""<!-- cuaderno:inicio -->
  <section><div class="sect"><div class="sk">PARA LEER Y PRACTICAR</div><h2>Cuaderno de bolsillo</h2><p>Resumen del curso en 48 páginas (media carta): ideas esenciales de las ocho unidades, problemas resueltos con esquemas, problemas para practicar con las respuestas aparte, formulario y glosario con referencias cruzadas.</p></div>
<div class="grid">
<a class="card" href="{PDF}" target="_blank" rel="noopener">
      <div class="swatch" style="background:linear-gradient(90deg,#1F3864,#C1571B)"></div>
      <div class="u">PDF · versión digital</div>
      <div class="ct">Cuaderno con enlaces</div>
      <div class="cd">Términos, páginas y glosario con hipervínculos, y códigos QR que regresan a este portal. Tamaño media carta (140 × 216 mm).</div>
      <div class="chip">Abrir PDF →</div>
    </a>
</div></section>
<!-- cuaderno:fin -->"""
s = re.sub(r"<!-- cuaderno:css:inicio -->.*?<!-- cuaderno:css:fin -->\n?", "", s, flags=re.S)
s = re.sub(r"<!-- cuaderno:inicio -->.*?<!-- cuaderno:fin -->\n?", "", s, flags=re.S)
m = re.search(r"\n  <section><div class=\"sect\"><div class=\"sk\">Fundamentos", s)
assert m, "no se encontró la sección Fundamentos"
s = s[:m.start()] + "\n  " + bloque + "\n" + s[m.start():]
open(ip, "w", encoding="utf-8").write(s); print("cuaderno añadido a", ip)
