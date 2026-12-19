#!/usr/bin/env python3
"""Coloca las ilustraciones de Dot en la presentación del webinar.

Uso, desde la carpeta webinars/reingenieria-aprendizaje/:

    python3 integrar_imagenes.py

Por cada imagen que exista en imagenes/ con el nombre de la tabla IMAGENES,
sustituye el recuadro punteado DOT-NN por la imagen, en index.html y en
contenido.json. No cambia nada más del diseño. Se puede correr varias veces:
los espacios ya integrados se saltan y los que aún no tienen imagen quedan
como recuadro.
"""
import json
import re
import struct
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent

# Código: (archivo en imagenes/, texto alternativo en español)
IMAGENES = {
    "DOT-01": ("DOT-01-momentos-portada.png", "Grupo de docentes universitarios cruza un puente entre dos bloques, rodeado de hojas y notas."),
    "DOT-02": ("DOT-02-andragogia-profesora-guia.png", "Profesora guía a un grupo de estudiantes adultos que comparten ideas alrededor de una mesa."),
    "DOT-03": ("DOT-03-heutagogia-estudiante-autonomo.png", "Estudiante trabaja por su cuenta con laptop y libros mientras el profesor queda disponible al fondo."),
    "DOT-04": ("DOT-04-profesora-explicando-al-frente.png", "Profesora explica un esquema en el pizarrón frente al grupo."),
    "DOT-05": ("DOT-05-profesor-motivando-estudiante.png", "Profesor anima con entusiasmo a un estudiante."),
    "DOT-06": ("DOT-06-profesora-facilitando-equipo.png", "Profesora sentada con un equipo de estudiantes, como una participante más."),
    "DOT-07": ("DOT-07-estudiante-trabajo-autonomo.png", "Estudiante trabaja con autonomía mientras el profesor observa al fondo."),
    "DOT-08": ("DOT-08-profesora-inicio-clase.png", "Profesora lanza una pregunta intrigante al inicio de la clase."),
    "DOT-09": ("DOT-09-desarrollo-clase-equipos.png", "Estudiantes trabajan en equipos mientras el profesor orienta a uno de ellos."),
    "DOT-10": ("DOT-10-estudiante-reflexion-cierre.png", "Estudiante escribe una breve reflexión al final de la clase."),
    "DOT-11": ("DOT-11-profesor-pregunta-detonadora.png", "Profesor lanza una pregunta al grupo y los estudiantes responden en sus celulares."),
    "DOT-12": ("DOT-12-profesora-junto-pantalla.png", "Profesora de pie junto a una pantalla, señalando su contenido."),
    "DOT-13": ("DOT-13-estrategias-cierre-semaforo.png", "Estudiantes en semicírculo levantan tarjetas verdes, amarillas y rojas."),
}

PATRON = re.compile(
    r'<figure class="dot-slot" data-dot="(DOT-\d{2})"[^>]*?style="([^"]*)"[^>]*>.*?</figure>',
    re.S,
)


def medida(estilo, propiedad, defecto):
    m = re.search(r"(?:^|;)\s*%s\s*:\s*([^;]+)" % propiedad, estilo)
    return m.group(1).strip() if m else defecto


def revisar_png(ruta):
    """Devuelve una advertencia si el archivo no es PNG o no trae transparencia."""
    datos = ruta.read_bytes()
    if datos[:8] != b"\x89PNG\r\n\x1a\n":
        return "no es un PNG"
    ancho, alto, _, tipo_color = struct.unpack(">IIBB", datos[16:26])
    if tipo_color not in (4, 6) and b"tRNS" not in datos[:4096]:
        return "no tiene canal de transparencia"
    if max(ancho, alto) < 1600:
        return "mide %dx%d px; se pidieron al menos 1600 px en el lado largo" % (ancho, alto)
    return None


def sustituir(texto, integrados):
    def cambio(m):
        codigo, estilo = m.group(1), m.group(2)
        archivo, alt = IMAGENES[codigo]
        if not (CARPETA / "imagenes" / archivo).exists():
            return m.group(0)
        integrados.add(codigo)
        ancho = medida(estilo, "width", "100%")
        alto = medida(estilo, "height", "300px")
        alt = alt.replace('"', "&quot;")
        return (
            f'<figure class="dot-img" data-dot="{codigo}" style="margin:0;width:{ancho};height:{alto};'
            f'display:flex;align-items:center;justify-content:center">'
            f'<img src="imagenes/{archivo}" alt="{alt}" '
            f'style="max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block">'
            f'</figure>'
        )

    return PATRON.sub(cambio, texto)


def recorrer(valor, integrados):
    if isinstance(valor, str):
        return sustituir(valor, integrados)
    if isinstance(valor, list):
        return [recorrer(v, integrados) for v in valor]
    if isinstance(valor, dict):
        return {k: recorrer(v, integrados) for k, v in valor.items()}
    return valor


def main():
    advertencias = []
    for codigo, (archivo, _) in IMAGENES.items():
        ruta = CARPETA / "imagenes" / archivo
        if ruta.exists():
            aviso = revisar_png(ruta)
            if aviso:
                advertencias.append(f"{codigo} ({archivo}): {aviso}")

    # contenido.json
    ruta_json = CARPETA / "contenido.json"
    contenido = json.loads(ruta_json.read_text(encoding="utf-8"))
    en_json = set()
    contenido = recorrer(contenido, en_json)
    ruta_json.write_text(json.dumps(contenido, ensure_ascii=False, indent=1), encoding="utf-8")

    # index.html: los datos viven en «const DECK={...};»
    ruta_html = CARPETA / "index.html"
    html = ruta_html.read_text(encoding="utf-8")
    marca = "const DECK="
    inicio = html.index(marca) + len(marca)
    deck, fin = json.JSONDecoder().raw_decode(html, inicio)
    en_html = set()
    deck = recorrer(deck, en_html)
    datos = (
        json.dumps(deck, ensure_ascii=False, separators=(",", ":"))
        .replace("<", "\\u003c")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    ruta_html.write_text(html[:inicio] + datos + html[fin:], encoding="utf-8")

    print("Integradas en index.html:", ", ".join(sorted(en_html)) or "ninguna")
    print("Integradas en contenido.json:", ", ".join(sorted(en_json)) or "ninguna")
    restantes = PATRON.findall(json.dumps(deck, ensure_ascii=False).replace('\\"', '"'))
    ya = sorted(set(re.findall(r'class=\\?"dot-img\\?" data-dot=\\?"(DOT-\d{2})', datos)))
    print("Ya colocadas en total:", ", ".join(ya) or "ninguna")
    print("Recuadros que siguen pendientes:", ", ".join(c for c, _ in restantes) or "ninguno")
    for a in advertencias:
        print("Revisar:", a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
