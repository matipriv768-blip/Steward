"""Prepara los iconos del estilo Resistencia a partir de las imagenes generadas con fondo magenta.

Cada imagen trae el icono dentro de un bloque oscuro sobre magenta liso. Este script quita el magenta,
recorta el bloque, lo deja centrado en 320x220 (el tamano de los demas iconos) y saca los tamanos chicos
(carpetas 160, 80 y 48), igual que arte/reducir_iconos.py.

Uso: python3 arte/iconos_resistencia.py carpeta_origen apps/lua/Steward/img/resistencia
La carpeta de origen trae un archivo por icono, con el nombre final (aviso.png, bandera_verde.jpg...).
"""
import os
import sys
from PIL import Image

NAMES = ['aviso', 'bandera_amarilla', 'bandera_amarilla_total', 'bandera_azul', 'bandera_blanca', 'bandera_cuadros',
         'bandera_negra', 'bandera_roja', 'bandera_verde', 'cumplida', 'descalificado', 'devolver', 'drive_through',
         'levantar', 'stop_and_go', 'tiempo']
BIG = (320, 220)
SMALL = [('160', (160, 110)), ('80', (80, 55)), ('48', (48, 33))]
EDGE = (12, 13, 16)   # color del bloque: se usa en el borde para que no quede un halo magenta


def recortar(path):
    im = Image.open(path).convert('RGB')
    px = im.load()
    w, h = im.size
    out = Image.new('RGBA', (w, h))
    po = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            # cuanto magenta tiene el punto; el rojo del bloque (poco azul) no cuenta
            m = min(r, b) - g if (r > 150 and b > 150) else 0
            a = 255 if m < 40 else (0 if m > 150 else int(255 * (150 - m) / 110))
            po[x, y] = (r, g, b, 255) if a == 255 else EDGE + (a,)
    box = out.getchannel('A').point(lambda v: 255 if v > 128 else 0).getbbox()
    return out.crop(box)


def encajar(icon, size):
    k = min((size[0] - 2) / icon.width, (size[1] - 2) / icon.height)
    nw, nh = max(1, round(icon.width * k)), max(1, round(icon.height * k))
    small = icon.convert('RGBa').resize((nw, nh), Image.LANCZOS).convert('RGBA')
    canvas = Image.new('RGBA', size, (0, 0, 0, 0))
    canvas.paste(small, ((size[0] - nw) // 2, (size[1] - nh) // 2))
    return canvas


def main(src, dst):
    files = {os.path.splitext(f)[0]: os.path.join(src, f) for f in os.listdir(src)}
    missing = [n for n in NAMES if n not in files]
    if missing:
        sys.exit('Faltan: ' + ', '.join(missing))
    for sub, _ in [('', None)] + SMALL:
        os.makedirs(os.path.join(dst, sub), exist_ok=True)
    for n in NAMES:
        icon = recortar(files[n])
        encajar(icon, BIG).save(os.path.join(dst, n + '.png'))
        for sub, size in SMALL:
            encajar(icon, size).save(os.path.join(dst, sub, n + '.png'))
        print('ok', n, icon.size)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
