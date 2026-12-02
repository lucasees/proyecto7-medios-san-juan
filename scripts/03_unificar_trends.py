"""Une los 11 lotes de Google Trends en una sola escala.

Google Trends normaliza cada descarga a su propio máximo (0-100), así que dos lotes
no se comparan directamente. Cada lote comparte un término ancla:
- lotes 1-7: "anses" (y el lote 1 además trae "zonda");
- lotes 8-11: "zonda".

Se lleva todo a "unidades zonda": 1 = el interés semanal promedio de "zonda" en San Juan.
Para los lotes 8-11 se divide por el promedio de zonda de ese mismo lote. Los lotes 1-7
comparten escala (en todos "anses" marca el máximo) y se pasan con el promedio de zonda
del lote 1. Si un término está en las dos tandas, queda la versión con ancla zonda
(tiene más resolución).

Salida: data/processed/trends_semanal.csv  ->  semana, termino, interes, lote
"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "data" / "raw" / "trends"
SALIDA = RAIZ / "data" / "processed" / "trends_semanal.csv"


def leer(ruta):
    filas = list(csv.reader(ruta.open(encoding="utf-8-sig")))
    i = next(k for k, f in enumerate(filas) if f and f[0] in ("Semana", "Week"))
    terminos = [c.split(":")[0].strip() for c in filas[i][1:]]
    datos = {}
    for f in filas[i + 1:]:
        if not f:
            continue
        valores = [0.5 if v == "<1" else float(v) for v in f[1:]]  # "<1" = entre 0 y 1
        datos[f[0]] = dict(zip(terminos, valores))
    return terminos, datos


def promedio(datos, termino):
    vals = [d[termino] for d in datos.values()]
    return sum(vals) / len(vals)


def main():
    lotes = {int(p.stem[-2:]): leer(p) for p in sorted(ENTRADA.glob("lote[0-9][0-9].csv"))}
    zonda_lote1 = promedio(lotes[1][1], "zonda")
    resultado = {}
    for n in sorted(lotes, reverse=True):  # primero 11..8, así ganan los de ancla zonda
        terminos, datos = lotes[n]
        base = promedio(datos, "zonda") if "zonda" in terminos and n >= 8 else zonda_lote1
        for t in terminos:
            if t in resultado or (n >= 8 and t == "zonda" and "zonda" in resultado):
                continue
            resultado[t] = (n, {s: v[t] / base for s, v in datos.items()})
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["semana", "termino", "interes", "lote"])
        for t, (n, serie) in sorted(resultado.items()):
            for s, v in sorted(serie.items()):
                w.writerow([s, t, round(v, 4), n])
    print(f"{len(resultado)} términos -> {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
