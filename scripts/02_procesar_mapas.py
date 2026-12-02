"""Convierte los mapas del sitio descargados en una tabla de notas.

Salida: data/processed/notas.csv con una fila por nota:
    medio, url, seccion, seccion_comun, slug, fecha, mes, origen_fecha

- fecha: día de publicación en hora de Argentina (UTC-3).
- origen_fecha: de dónde sale la fecha (url, ruta o lastmod).
- slug: las palabras del título que trae la URL, sin números de nota.
"""
import csv
import datetime as dt
import gzip
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CRUDOS = RAIZ / "data" / "raw"
SALIDA = RAIZ / "data" / "processed" / "notas.csv"
ARG = dt.timezone(dt.timedelta(hours=-3))
PAR = re.compile(r"<loc>([^<]*)</loc>\s*<lastmod>([^<]*)</lastmod>")


# Secciones propias de cada medio -> sección común para comparar el mix.
# Se quita el guion antes de buscar: Diario de Cuyo cambió "pasiondeportiva" por "pasion-deportiva".
SECCION_COMUN = {
    "local": ["sanjuan", "provinciales", "departamentales", "personajessanjuaninos"],
    "policiales": ["policiales", "historiasdelcrimen"],
    "deportes": ["pasiondeportiva", "deportes", "deportestrendy", "tiempomundial"],
    "politica": ["politica", "politicayeconomia"],
    "economia": ["economia"],
    "mineria": ["cuyominero", "mineria"],
    "nacional": ["argentina", "elpais", "nacionales", "mendoza"],
    "internacional": ["mundo", "elmundo", "internacional", "chile"],
    "espectaculos_redes": ["espectaculos", "enlasredes", "recreo", "divas", "redes", "tiempostreaming"],
    "sociedad_salud": ["sociedad", "salud", "educacionales"],
    "opinion": ["columnasopinion", "columnasdeopinion", "opinion", "editorialdeldia", "cartasdellector"],
    "sin_seccion": ["noticias"],
    "edicion_impresa": ["edicionimpresa"],
}
_A_COMUN = {s: c for c, lista in SECCION_COMUN.items() for s in lista}


def seccion_comun(seccion):
    return _A_COMUN.get(seccion.replace("-", ""), "otros")


def a_fecha_arg(iso):
    """'2026-06-01T01:38:04Z' (o con -03:00) -> date en hora argentina."""
    if len(iso) == 10:
        return dt.date.fromisoformat(iso)
    momento = dt.datetime.strptime(iso[:19], "%Y-%m-%dT%H:%M:%S")
    desfase = re.search(r"([+-])(\d{2}):(\d{2})$", iso)
    if desfase:  # pasar a UTC
        signo = 1 if desfase.group(1) == "+" else -1
        momento -= signo * dt.timedelta(hours=int(desfase.group(2)), minutes=int(desfase.group(3)))
    return momento.replace(tzinfo=dt.timezone.utc).astimezone(ARG).date()


def limpiar_slug(ultimo):
    s = re.sub(r"\.html?$", "", ultimo)
    s = re.sub(r"-\d{8}-\d+$", "", s)  # Diario de Cuyo viejo: -20210112-0089
    s = re.sub(r"(-n\d+|_\d{6,}|-\d+)$", "", s)  # -n6574261, _1795631938, -800
    s = re.sub(r"^\d+-", "", s)  # 83873-jubilados...
    return s.replace("-", " ").lower()


def fecha_tiempo(url, lastmod):
    sello = re.search(r"_(\d{10})$", url)
    if sello:
        momento = dt.datetime.fromtimestamp(int(sello.group(1)), tz=dt.timezone.utc)
        return momento.astimezone(ARG).date(), "url"
    ruta = re.search(r"/(\d{4})/(\d{1,2})/(\d{1,2})/", url)
    if ruta:
        return dt.date(int(ruta.group(1)), int(ruta.group(2)), int(ruta.group(3))), "ruta"
    return a_fecha_arg(lastmod), "lastmod"


def filas():
    # Telesol: se usa la copia más reciente (su mapa del sitio empieza el 10/05/2026).
    copias = sorted((CRUDOS / "telesol").glob("sitemap_*.xml"))
    if copias:
        for url, lastmod in PAR.findall(copias[-1].read_text("utf-8")):
            partes = url.split("telesoldiario.com/")[-1].split("/")
            if len(partes) < 2:  # portada y páginas de sección
                continue
            yield "telesol", url, partes[0], limpiar_slug(partes[-1]), a_fecha_arg(lastmod), "lastmod"

    for archivo in sorted((CRUDOS / "diariodecuyo").glob("sitemap-*.xml.gz")):
        xml = gzip.decompress(archivo.read_bytes()).decode("utf-8")
        for url, lastmod in PAR.findall(xml):
            partes = url.split("diariodecuyo.com.ar/")[-1].split("/")
            if len(partes) < 2:
                continue
            yield "diariodecuyo", url, partes[0], limpiar_slug(partes[-1]), a_fecha_arg(lastmod), "lastmod"

    for archivo in sorted((CRUDOS / "tiempo").glob("sitemap*.xml")):
        for url, lastmod in PAR.findall(archivo.read_text("utf-8")):
            partes = url.split("tiempodesanjuan.com/")[-1].split("/")
            if len(partes) < 2:
                continue
            fecha, origen = fecha_tiempo(url, lastmod)
            yield "tiempo", url, partes[0], limpiar_slug(partes[-1]), fecha, origen


def main():
    # Una nota = mismo medio, mismo título y mismo día. Diario de Cuyo (hasta 2023) publicaba
    # cada nota dos veces: /noticias/titulo-ID.html y /seccion/Titulo-AAAAMMDD-NNNN.html.
    # Se queda la versión que trae la sección real (no "noticias").
    vistas = {}
    for medio, url, seccion, slug, fecha, origen in filas():
        clave = (medio, slug, fecha)
        actual = vistas.get(clave)
        if actual is None or (actual[2] == "noticias" and seccion != "noticias"):
            vistas[clave] = (medio, url, seccion, fecha, slug, origen)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["medio", "url", "seccion", "seccion_comun", "slug", "fecha", "mes", "origen_fecha"])
        for medio, url, seccion, fecha, slug, origen in sorted(vistas.values(), key=lambda r: (r[0], r[3])):
            w.writerow([medio, url, seccion, seccion_comun(seccion), slug, fecha.isoformat(), fecha.strftime("%Y-%m"), origen])
    print(f"{len(vistas)} notas -> {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
