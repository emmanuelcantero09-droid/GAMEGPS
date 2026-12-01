"""Genera 4 capturas ilustrativas del flujo de GAME GPS para la presentación.

No son capturas reales del teléfono: son vistas dibujadas con los recursos
reales del proyecto (logo, skins y teselas de Medellín) para explicar cómo
se usa la app. Se guardan en Documentos/imagenes_presentacion/.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "Documentos" / "imagenes_presentacion"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 720, 1120
BG = (6, 10, 20)
PANEL = (14, 22, 38)
CYAN = (34, 211, 238)
VIOLET = (155, 77, 255)
GREEN = (47, 227, 154)
TEXT = (220, 233, 250)
MUTED = (111, 132, 159)

REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def rect(d, box, fill, radius=0, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def txt(d, xy, text, size, color, bold=False, anchor=None):
    d.text(xy, text, font=font(size, bold), fill=color, anchor=anchor)


def badge(d, box, n, label):
    rect(d, box, (9, 16, 30), radius=18, outline=(30, 60, 84), width=2)
    cx = box[0] + 30
    cy = box[1] + 34
    d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=GREEN)
    txt(d, (cx, cy), str(n), 25, BG, bold=True, anchor="mm")
    txt(d, (box[0] + 60, box[1] + 12), label, 25, TEXT, bold=True)


def base():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    rect(d, (0, 0, W, 7), CYAN)
    rect(d, (W // 2, 0, W, 7), VIOLET)
    txt(d, (34, 28), "GAME GPS", 21, TEXT, bold=True)
    txt(d, (W - 34, 30), "v0.1.0", 17, MUTED, anchor="ra")
    rect(d, (34, 62, W - 34, 63), (30, 58, 82))
    return img, d


def mapa_fondo():
    """Mosaico real de teselas OSM embebidas, teñido como el estilo de la app."""
    tiles = BASE / "assets" / "tiles"
    mosaico = Image.new("RGB", (768, 768))
    for ix, x in enumerate(range(19000, 19003)):
        for iy, y in enumerate(range(31628, 31631)):
            t = Image.open(tiles / f"16-{x}-{y}.png").convert("RGB")
            mosaico.paste(t, (ix * 256, iy * 256))
    mosaico = mosaico.crop((24, 24, 744, 744)).resize((W, 720), Image.LANCZOS)
    tinte = Image.new("RGB", (W, 720), (4, 12, 28))
    mosaico = Image.blend(mosaico, tinte, 0.42)
    return mosaico.filter(ImageFilter.SMOOTH)


def marco_mapa(img, d, search_text="Buscar un lugar..."):
    img.paste(mapa_fondo(), (0, 90))
    d = ImageDraw.Draw(img)
    rect(d, (0, 90, W, 96), (11, 24, 42))
    rect(d, (24, 112, W - 24, 172), PANEL, radius=20, outline=(34, 72, 96), width=2)
    d.ellipse((42, 130, 58, 146), fill=CYAN)
    txt(d, (72, 129), search_text, 22, TEXT)
    return d


def controles_laterales(d):
    for i, (letra, color) in enumerate([
        ("N", CYAN), ("S", VIOLET), ("G", CYAN), ("GV", GREEN)
    ]):
        y = 190 + i * 66
        rect(d, (W - 84, y, W - 24, y + 54), PANEL, radius=16,
             outline=(40, 74, 100), width=2)
        txt(d, (W - 54, y + 27), letra, 19 if i < 3 else 15, color, bold=True, anchor="mm")


# ---------------------------------------------------------------- 1 · Acceso
def imagen_login():
    img, d = base()
    d.rectangle((0, 90, W, H), fill=BG)
    for y in range(90, H, 48):
        rect(d, (0, y, W, y + 1), (10, 20, 36))

    rect(d, (250, 190, 470, 410), (10, 26, 44), radius=92, outline=CYAN, width=5)
    icono = Image.open(BASE / "assets" / "logo" / "app_icon.png").convert("RGBA")
    icono = icono.resize((168, 168), Image.LANCZOS)
    img.paste(icono, (276, 216), icono)
    d = ImageDraw.Draw(img)

    txt(d, (W // 2, 452), "GAME GPS", 54, TEXT, bold=True, anchor="mm")
    txt(d, (W // 2, 506), "Explora · Compite · Llega más lejos", 19, CYAN, anchor="mm")
    badge(d, (44, 556, 250, 606), 1, "Entra")

    for i, (label, valor) in enumerate([("Correo", "viajero@geoquest.local"),
                                        ("Contraseña", "••••••••")]):
        y = 630 + i * 116
        txt(d, (48, y), label, 19, MUTED, bold=True)
        rect(d, (44, y + 28, W - 44, y + 94), PANEL, radius=16,
             outline=(34, 72, 96), width=2)
        txt(d, (66, y + 50), valor, 21, TEXT)

    rect(d, (44, 874, W - 44, 942), CYAN, radius=20)
    txt(d, (W // 2, 908), "Iniciar sesión", 25, BG, bold=True, anchor="mm")
    rect(d, (44, 956, W - 44, 1024), PANEL, radius=20, outline=VIOLET, width=3)
    txt(d, (W // 2, 990), "Crear cuenta", 24, (200, 150, 255), bold=True, anchor="mm")
    txt(d, (W // 2, 1062), "Usar cuenta de demostración", 18, MUTED, anchor="mm")
    img.save(OUT / "01_acceso.png")


# ---------------------------------------------------------------- 2 · Mapa
def imagen_mapa():
    img, d = base()
    d = marco_mapa(img, d)
    # rastro real del recorrido
    puntos = [(90, 690), (170, 660), (250, 700), (330, 640), (410, 680), (500, 600)]
    d.line(puntos, fill=(10, 30, 52), width=20, joint="curve")
    d.line(puntos, fill=CYAN, width=10, joint="curve")
    # marcador de posición
    d.ellipse((424, 536, 524, 636), outline=CYAN, width=4)
    d.ellipse((452, 564, 496, 608), fill=CYAN)
    d.polygon([(474, 548), (486, 586), (474, 578), (462, 586)], fill=(255, 255, 255))
    txt(d, (474, 660), "Tú", 20, CYAN, bold=True, anchor="mm")

    rect(d, (24, 190, 246, 244), PANEL, radius=16, outline=(34, 72, 96), width=2)
    txt(d, (44, 205), "PUNTOS 320   TIENDA", 20, GREEN, bold=True)
    controles_laterales(d)
    rect(d, (24, 1004, 330, 1054), PANEL, radius=16, outline=(34, 72, 96), width=2)
    txt(d, (44, 1018), "GPS · Calles reales", 18, TEXT)
    badge(d, (24, 780, 320, 830), 2, "Explora el mapa")
    txt(d, (32, 1076), "Sin internet · sin clave · GPS cada 2 s", 16, MUTED)
    img.save(OUT / "02_mapa.png")


# ---------------------------------------------------------------- 3 · Ruta
def imagen_ruta():
    img, d = base()
    d = marco_mapa(img, d, "Parque Arví")
    ruta = [(110, 780), (190, 720), (250, 620), (350, 580), (430, 460), (540, 390)]
    d.line(ruta, fill=(8, 28, 50), width=24, joint="curve")
    d.line(ruta, fill=VIOLET, width=13, joint="curve")
    d.ellipse((92, 762, 128, 798), fill=CYAN, outline=(255, 255, 255), width=3)
    d.ellipse((522, 372, 558, 408), fill=(255, 90, 160), outline=(255, 255, 255), width=3)
    txt(d, (552, 390), "Parque Arví", 19, TEXT, bold=True)

    rect(d, (24, 178, 620, 228), PANEL, radius=16, outline=(34, 72, 96), width=2)
    txt(d, (42, 192), "Photon · buscando lugares reales", 18, CYAN)
    badge(d, (24, 244, 330, 294), 3, "Busca y llega")

    rect(d, (24, 690, W - 24, 1058), (10, 18, 32), radius=24,
         outline=(34, 72, 96), width=2)
    txt(d, (48, 714), "Ruta calculada con OSRM", 24, TEXT, bold=True)
    txt(d, (48, 758), "2,4 km  ·  18 min", 30, GREEN, bold=True)
    for i, (chip, col) in enumerate([("Coche", CYAN), ("A pie", GREEN), ("Bici", VIOLET)]):
        x = 48 + i * 116
        rect(d, (x, 816, x + 104, 860), PANEL, radius=14, outline=col, width=2)
        txt(d, (x + 52, 838), chip, 17, col, bold=True, anchor="mm")
    txt(d, (48, 884), "1 · Sigue por Carrera 57", 19, TEXT)
    txt(d, (48, 920), "2 · Gira a la derecha", 19, TEXT)
    rect(d, (48, 966, 300, 1018), PANEL, radius=14, outline=CYAN, width=2)
    txt(d, (174, 992), "Personalizar", 18, CYAN, bold=True, anchor="mm")
    img.save(OUT / "03_ruta.png")


# --------------------------------------------------------- 4 · Puntos y skins
def imagen_tienda():
    img, d = base()
    d.rectangle((0, 90, W, H), fill=BG)
    txt(d, (40, 118), "Tu partida", 26, MUTED, bold=True)
    rect(d, (36, 162, W - 36, 252), PANEL, radius=20, outline=GREEN, width=2)
    txt(d, (64, 190), "320 puntos", 34, GREEN, bold=True)
    txt(d, (64, 228), "Nivel Caballero · racha 3 días", 17, MUTED)

    rect(d, (36, 276, 348, 326), CYAN, radius=16)
    txt(d, (192, 301), "Tienda", 20, BG, bold=True, anchor="mm")
    rect(d, (360, 276, W - 36, 326), PANEL, radius=16, outline=(34, 72, 96), width=2)
    txt(d, (504, 301), "Retos", 20, TEXT, bold=True, anchor="mm")
    badge(d, (36, 348, 330, 398), 4, "Gana y personaliza")

    skins = ["dragon-head.png", "vintage-robot.png", "ninja-head.png", "battle-mech.png"]
    precios = ["120", "80", "150", "200"]
    for i, (archivo, precio) in enumerate(zip(skins, precios)):
        x = 36 + (i % 2) * 344
        y = 424 + (i // 2) * 190
        rect(d, (x, y, x + 324, y + 168), PANEL, radius=18,
             outline=(34, 72, 96), width=2)
        s = Image.open(BASE / "assets" / "tienda" / archivo).convert("RGBA")
        s.thumbnail((92, 92), Image.LANCZOS)
        img.paste(s, (x + 20, y + 28), s)
        txt(d, (x + 128, y + 34), ["Dragón", "Androide", "Ninja", "Mecha"][i],
            19, TEXT, bold=True)
        txt(d, (x + 128, y + 70), f"{precio} puntos", 18, GREEN)
        txt(d, (x + 128, y + 108), "Comprar", 16, CYAN)
    txt(d, (40, 816), "8 diseños en la tienda", 16, MUTED)

    txt(d, (40, 860), "Retos diarios", 23, TEXT, bold=True)
    retos = [("Caminar 500 m hoy", "320 / 500 m", 0.64, 20),
             ("Llegar a 1 destino hoy", "1 / 1", 1.0, 10),
             ("Buscar 3 lugares hoy", "2 / 3", 0.66, 10)]
    for i, (nombre, progreso, frac, pts) in enumerate(retos):
        y = 902 + i * 70
        txt(d, (40, y), nombre, 18, TEXT)
        txt(d, (W - 40, y), f"+{pts}", 18, GREEN, bold=True, anchor="ra")
        rect(d, (40, y + 30, W - 40, y + 42), (20, 36, 56), radius=6)
        rect(d, (40, y + 30, 40 + int((W - 80) * frac), y + 42), GREEN, radius=6)
        txt(d, (40, y + 48), progreso, 14, MUTED)
    img.save(OUT / "04_retos.png")


# ------------------------------------------------------- 5 · Personalizar
def imagen_personalizar():
    img, d = base()
    d = marco_mapa(img, d, "Parque Arví")
    ruta = [(90, 560), (210, 520), (300, 440), (420, 400)]
    d.line(ruta, fill=(8, 28, 50), width=22, joint="curve")
    d.line(ruta, fill=VIOLET, width=12, joint="curve")
    badge(d, (24, 200, 350, 250), 5, "Personaliza la ruta")

    rect(d, (24, 600, W - 24, 1052), (10, 18, 32), radius=24,
         outline=(34, 72, 96), width=2)
    txt(d, (48, 624), "Personalizar ruta", 26, TEXT, bold=True)

    txt(d, (48, 676), "Modo de viaje", 18, MUTED, bold=True)
    for i, (modo, col, activo) in enumerate([
        ("Coche", CYAN, True), ("A pie", GREEN, False), ("Bici", VIOLET, False)
    ]):
        x = 48 + i * 158
        rect(d, (x, 708, x + 146, 756), col if activo else PANEL,
             radius=14, outline=col, width=2)
        txt(d, (x + 73, 732), modo, 19, BG if activo else col, bold=True, anchor="mm")

    txt(d, (48, 782), "Color de la línea", 18, MUTED, bold=True)
    colores = [CYAN, GREEN, VIOLET, (255, 61, 113), (250, 204, 21)]
    for i, col in enumerate(colores):
        x = 48 + i * 62
        rect(d, (x, 818, x + 48, 856), col, radius=12,
             outline=(255, 255, 255) if i == 0 else None, width=3)
    txt(d, (390, 826), "→", 26, TEXT, anchor="lm")

    txt(d, (48, 882), "Grosor", 18, MUTED, bold=True)
    rect(d, (150, 900, W - 60, 908), (30, 54, 78), radius=4)
    rect(d, (150, 900, 400, 908), CYAN, radius=4)
    d.ellipse((386, 892, 414, 920), fill=(255, 255, 255), outline=CYAN, width=3)

    txt(d, (48, 940), "Idioma", 18, MUTED, bold=True)
    txt(d, (170, 940), "Español   |   English", 18, TEXT)
    txt(d, (48, 978), "Unidades", 18, MUTED, bold=True)
    txt(d, (190, 978), "metros   |   km", 18, TEXT)

    rect(d, (48, 1010, W - 48, 1064), CYAN, radius=16)
    txt(d, (W // 2, 1037), "Aplicar y recalcular", 20, BG, bold=True, anchor="mm")
    img.save(OUT / "05_personalizar.png")


# ------------------------------------------------------------ 6 · Estilos
def imagen_estilos():
    img, d = base()
    d = marco_mapa(img, d)
    capa = Image.new("RGBA", (W, H), (4, 9, 22, 110))
    img = Image.alpha_composite(img.convert("RGBA"), capa).convert("RGB")
    d = ImageDraw.Draw(img)
    txt(d, (34, 104), "Estilos del mapa", 26, TEXT, bold=True)

    estilos = [("Propio", MUTED), ("GPS", CYAN), ("Noche", VIOLET),
               ("Niebla", MUTED), ("Cristal", MUTED), ("Carmesí", MUTED)]
    x = 30
    for nombre, col in estilos:
        ancho = 22 + len(nombre) * 12
        rect(d, (x, 152, x + ancho, 196), PANEL, radius=14,
             outline=col, width=3 if nombre == "Noche" else 2)
        txt(d, (x + ancho // 2, 174), nombre, 15, col, bold=True, anchor="mm")
        x += ancho + 10

    # símbolos propios dibujados en Dart dentro de la app real
    for i, (letra, nombre) in enumerate([
        ("S", "Sanctuario"), ("M", "Manjar"), ("T", "Tesoro"), ("P", "Poción")
    ]):
        y = 250 + i * 118
        rect(d, (44, y, 88, y + 44), (10, 24, 42), radius=12, outline=CYAN, width=2)
        txt(d, (66, y + 22), letra, 20, CYAN, bold=True, anchor="mm")
        txt(d, (104, y + 22), nombre, 20, TEXT, anchor="lm")

    badge(d, (24, 740, 340, 790), 6, "Cambia el estilo")
    rect(d, (24, 930, W - 24, 1030), PANEL, radius=18,
         outline=(34, 72, 96), width=2)
    txt(d, (48, 954), "Tema noche y 4 paletas Hollow Knight", 20, TEXT, bold=True)
    txt(d, (48, 992), "Gratis · sin clave · sin Google Maps", 16, MUTED)
    img.save(OUT / "06_estilos.png")


# ------------------------------------------------------------ 7 · Llegada
def imagen_llegada():
    img, d = base()
    d = marco_mapa(img, d)
    ruta = [(60, 800), (160, 740), (250, 660), (350, 610), (430, 520), (520, 450)]
    d.line(ruta, fill=(8, 28, 50), width=22, joint="curve")
    d.line(ruta, fill=CYAN, width=11, joint="curve")
    for r in (110, 80, 52):
        d.ellipse((520 - r, 450 - r, 520 + r, 450 + r),
                  outline=CYAN if r == 52 else (34, 211, 238), width=4)
    d.ellipse((502, 432, 538, 468), fill=(255, 61, 113), outline=(255, 255, 255), width=3)

    rect(d, (100, 620, 620, 786), (9, 20, 36), radius=26, outline=GREEN, width=3)
    txt(d, (360, 674), "¡Llegaste!", 44, GREEN, bold=True, anchor="mm")
    txt(d, (360, 730), "+15 puntos por llegar", 22, TEXT, anchor="mm")
    badge(d, (24, 210, 350, 260), 7, "Cobra tu recompensa")

    rect(d, (24, 974, W - 24, 1058), PANEL, radius=18,
         outline=(34, 72, 96), width=2)
    txt(d, (48, 998), "Reto diario: llegar a 1 destino", 19, TEXT)
    txt(d, (48, 1030), "Completado · +10 puntos", 17, GREEN, bold=True)
    img.save(OUT / "07_llegada.png")


# --------------------------------------------------------- 8 · Skin propio
def imagen_skin():
    img, d = base()
    d.rectangle((0, 90, W, H), fill=BG)
    txt(d, (36, 118), "Inventario", 28, TEXT, bold=True)
    txt(d, (36, 158), "Elige cómo se ve tu marcador", 17, MUTED)
    badge(d, (36, 202, 360, 252), 8, "Pon tu propio skin")

    skins = [("dragon-head.png", "Dragón"), ("ninja-head.png", "Ninja"),
             ("vintage-robot.png", "Androide"), ("medusa-head.png", "Medusa")]
    for i, (archivo, nombre) in enumerate(skins):
        x = 36 + (i % 2) * 344
        y = 280 + (i // 2) * 190
        rect(d, (x, y, x + 324, y + 168), PANEL, radius=18,
             outline=CYAN if i == 0 else (34, 72, 96), width=3 if i == 0 else 2)
        s = Image.open(BASE / "assets" / "tienda" / archivo).convert("RGBA")
        s.thumbnail((90, 90), Image.LANCZOS)
        img.paste(s, (x + 20, y + 34), s)
        txt(d, (x + 126, y + 44), nombre, 20, TEXT, bold=True)
        txt(d, (x + 126, y + 84), "Equipado" if i == 0 else "Usar", 17,
            GREEN if i == 0 else CYAN)

    rect(d, (36, 684, W - 36, 932), (10, 18, 32), radius=22,
         outline=VIOLET, width=2)
    txt(d, (64, 710), "Tu diseño", 24, TEXT, bold=True)
    d.ellipse((64, 758, 172, 866), fill=(18, 40, 62), outline=VIOLET, width=4)
    txt(d, (118, 812), "TÚ", 24, VIOLET, bold=True, anchor="mm")
    txt(d, (196, 780), "Sube una imagen desde la galería", 18, TEXT)
    txt(d, (196, 814), "Se guarda solo en tu teléfono", 16, MUTED)
    rect(d, (64, 884, W - 64, 922), VIOLET, radius=14)
    txt(d, (W // 2, 903), "+  Agregar imagen", 19, (255, 255, 255),
        bold=True, anchor="mm")

    txt(d, (36, 980), "8 skins en la tienda + los que tú subas", 17, MUTED)
    txt(d, (36, 1020), "Puntos, skins y racha se guardan en el celular", 16, MUTED)
    img.save(OUT / "08_skin.png")


if __name__ == "__main__":
    imagen_login()
    imagen_mapa()
    imagen_ruta()
    imagen_tienda()
    imagen_personalizar()
    imagen_estilos()
    imagen_llegada()
    imagen_skin()
    for archivo in sorted(OUT.glob("*.png")):
        print(archivo.name, Image.open(archivo).size)
