"""Añade a la presentación una diapositiva con 4 imágenes de cómo usar la app.

Las imágenes se generan con tools/generate_imagenes_presentacion.py.
El resto de diapositivas se conserva; solo se renumeran los pies de página.
"""

from pathlib import Path
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path(__file__).resolve().parent.parent
PPTX = BASE / "Documentos" / "Presentacion_GAME_GPS.pptx"
IMGS = BASE / "Documentos" / "imagenes_presentacion"

prs = Presentation(str(PPTX))
blank = prs.slide_layouts[0]

slides_originales = len(prs.slides)
slide = prs.slides.add_slide(blank)


def rect(x, y, w, h, color, radius_shape=MSO_SHAPE.RECTANGLE, line=None):
    sh = slide.shapes.add_shape(radius_shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = RGBColor.from_string(color)
    if line:
        sh.line.color.rgb = RGBColor.from_string(line)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    return sh


def texto(x, y, w, h, value, size, color, bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = value
    r.font.name = "Segoe UI"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = RGBColor.from_string(color)
    return box


# Mismo estilo visual que el resto de la presentación
rect(0, 0, 13.33, 7.5, "060A14")
rect(0, 0, 7.98, 0.09, "22D3EE")
rect(7.98, 0, 5.35, 0.09, "9B4DFF")
rect(0.87, 1.50, 0.05, 0.50, "2FE39A")
texto(0.87, 0.50, 11.48, 0.38, "CÓMO USAR LA APP", 13, "2FE39A", True)
texto(0.87, 0.87, 11.48, 0.82, "En 4 pasos, de la cuenta al destino", 34, "FFFFFF", True)
texto(0.87, 1.30, 11.48, 0.30,
      "Vistas ilustrativas basadas en los recursos reales del proyecto", 11, "6F849F")

pasos = [
    ("01_acceso.png", "1 · Inicia sesión", "22D3EE"),
    ("02_mapa.png", "2 · Explora el mapa", "2FE39A"),
    ("03_ruta.png", "3 · Busca y llega", "9B4DFF"),
    ("04_retos.png", "4 · Gana puntos", "2FE39A"),
]
w, h, y = 2.80, 4.356, 1.72
for i, (archivo, etiqueta, color) in enumerate(pasos):
    x = 0.87 + i * 2.94
    rect(x - 0.03, y - 0.03, w + 0.06, h + 0.06, "0E1626",
         MSO_SHAPE.ROUNDED_RECTANGLE, "224860")
    slide.shapes.add_picture(str(IMGS / archivo), Inches(x), Inches(y),
                             width=Inches(w), height=Inches(h))
    texto(x, 6.14, w, 0.34, etiqueta, 12, color, True, PP_ALIGN.CENTER)

rect(0.75, 6.73, 11.81, 0.01, "1E3A52")
texto(0.75, 6.84, 9.84, 0.33,
      "GAME GPS · presentación del proyecto · v0.1.0", 10, "6F849F")
texto(11.48, 6.84, 1.2, 0.33, f"{slides_originales + 1} / {slides_originales + 1}",
      10, "6F849F", align=PP_ALIGN.RIGHT)

# Colocar la diapositiva nueva después de la quinta (índice 5).
sld_id_lst = prs.slides._sldIdLst
nuevo = sld_id_lst[-1]
sld_id_lst.remove(nuevo)
sld_id_lst.insert(5, nuevo)

# Renumerar todos los pies de página.
total = len(prs.slides)
for indice, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if sh.name == "Numero" and sh.has_text_frame:
            p = sh.text_frame.paragraphs[0]
            if p.runs:
                p.runs[0].text = f"{indice} / {total}"
                for r in p.runs[1:]:
                    r.text = ""
        elif sh.has_text_frame and re.fullmatch(r"\d+ / \d+", sh.text_frame.text.strip()):
            p = sh.text_frame.paragraphs[0]
            if p.runs:
                p.runs[0].text = f"{indice} / {total}"
                for r in p.runs[1:]:
                    r.text = ""

prs.save(str(PPTX))
print(f"Presentación actualizada: {total} diapositivas")
