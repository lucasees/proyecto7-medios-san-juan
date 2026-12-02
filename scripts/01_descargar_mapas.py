"""Descarga los mapas del sitio (sitemaps) de tres medios de San Juan.

Solo baja la lista de URL que cada medio publica para los buscadores.
No baja el texto de ninguna nota. Hace una consulta por segundo.

Uso:
    python scripts/01_descargar_mapas.py                 # los tres medios desde 2021-01
    python scripts/01_descargar_mapas.py --medio telesol
    python scripts/01_descargar_mapas.py --desde 2026-05 --forzar
"""
import argparse
import datetime as dt
import gzip
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CRUDOS = RAIZ / "data" / "raw"
AGENTE = "proyecto7-medios-san-juan/1.0 (analisis de datos publicos; 1 consulta por segundo)"
PAUSA = 1.0  # segundos entre consultas

_ultima = 0.0


def bajar(url):
    """Devuelve el contenido de la URL respetando la pausa entre consultas."""
    global _ultima
    espera = PAUSA - (time.time() - _ultima)
    if espera > 0:
        time.sleep(espera)
    pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE})
    with urllib.request.urlopen(pedido, timeout=60) as r:
        datos = r.read()
    _ultima = time.time()
    return datos


def guardar(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(datos)
    print(f"  guardado {ruta.relative_to(RAIZ)} ({len(datos) // 1024} KB)")


def meses(desde, hasta):
    a, m = desde
    while (a, m) <= hasta:
        yield a, m
        a, m = (a + 1, 1) if m == 12 else (a, m + 1)


def telesol(args):
    # El mapa del sitio de Telesol empieza el 10/05/2026 (cambio de web). Se guarda una copia por día.
    hoy = dt.date.today().isoformat()
    ruta = CRUDOS / "telesol" / f"sitemap_{hoy}.xml"
    if ruta.exists() and not args.forzar:
        print(f"  ya existe {ruta.name}")
        return
    guardar(ruta, bajar("https://www.telesoldiario.com/sitemap.xml"))


def diariodecuyo(args):
    # Algunos meses no están publicados (404). Se anotan en faltantes.txt y se sigue.
    hoy = dt.date.today()
    faltantes = []
    for a, m in meses(args.desde, (hoy.year, hoy.month)):
        ruta = CRUDOS / "diariodecuyo" / f"sitemap-{a}{m:02d}.xml.gz"
        es_mes_actual = (a, m) == (hoy.year, hoy.month)
        if ruta.exists() and not args.forzar and not es_mes_actual:
            continue
        url = f"https://www.diariodecuyo.com.ar/sitemap/news-full/sitemap-{a}{m:02d}.xml.gz"
        try:
            guardar(ruta, bajar(url))
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            faltantes.append(f"{a}-{m:02d}")
            print(f"  {a}-{m:02d}: no existe (404)")
    if faltantes:
        (CRUDOS / "diariodecuyo" / "faltantes.txt").write_text("\n".join(faltantes) + "\n")


def fecha_mediana_tiempo(xml):
    """Fecha mediana de las notas de un archivo de Tiempo de San Juan.

    Prioridad: sello de tiempo al final de la URL (_1795631938), fecha en la ruta
    (/2011/10/15/) y, si no hay ninguna, lastmod.
    """
    fechas = []
    for url, lastmod in re.findall(r"<loc>([^<]*)</loc>\s*<lastmod>([^<]*)", xml):
        sello = re.search(r"_(\d{10})$", url)
        ruta = re.search(r"/(\d{4})/(\d{1,2})/(\d{1,2})/", url)
        if sello:
            fechas.append(dt.datetime.utcfromtimestamp(int(sello.group(1))).date().isoformat())
        elif ruta:
            fechas.append(f"{ruta.group(1)}-{int(ruta.group(2)):02d}-{int(ruta.group(3)):02d}")
        else:
            fechas.append(lastmod[:10])
    fechas.sort()
    return fechas[len(fechas) // 2] if fechas else None


def tiempo(args):
    # Los archivos están numerados en orden de publicación (0 = oct-2011).
    # Se bajan del más nuevo hacia atrás hasta pasar la fecha "desde".
    indice = bajar("https://www.tiempodesanjuan.com/sitemap-index.xml").decode("utf-8")
    numeros = sorted((int(n) for n in re.findall(r"sitemap-index/sitemap(\d+)\.xml", indice)), reverse=True)
    limite = f"{args.desde[0]}-{args.desde[1]:02d}-01"
    for i, n in enumerate(numeros):
        ruta = CRUDOS / "tiempo" / f"sitemap{n}.xml"
        if ruta.exists() and not args.forzar and i >= 2:  # los dos más nuevos siempre se renuevan
            xml = ruta.read_text("utf-8")
        else:
            datos = bajar(f"https://www.tiempodesanjuan.com/sitemap-index/sitemap{n}.xml")
            guardar(ruta, datos)
            xml = datos.decode("utf-8")
        mediana = fecha_mediana_tiempo(xml)
        if mediana and mediana < limite:
            print(f"  sitemap{n}: mediana {mediana}, anterior a {limite}. Corte.")
            break


MEDIOS = {"telesol": telesol, "diariodecuyo": diariodecuyo, "tiempo": tiempo}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--medio", choices=MEDIOS, help="un solo medio (por defecto, los tres)")
    p.add_argument("--desde", default="2021-01", help="mes inicial AAAA-MM (default 2021-01)")
    p.add_argument("--forzar", action="store_true", help="volver a bajar aunque ya exista")
    args = p.parse_args()
    a, m = args.desde.split("-")
    args.desde = (int(a), int(m))
    for nombre in [args.medio] if args.medio else MEDIOS:
        print(nombre)
        MEDIOS[nombre](args)


if __name__ == "__main__":
    main()
