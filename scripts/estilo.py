"""Estilo común de los gráficos (matplotlib).

Paleta validada (3 colores, todos los pares, daltonismo incluido). El aqua queda por
debajo de 3:1 de contraste: por eso cada serie lleva etiqueta directa.
Cada medio tiene siempre el mismo color, en todos los gráficos.
"""
import matplotlib.pyplot as plt

SUPERFICIE = "#fcfcfb"
TEXTO = "#0b0b0b"
TEXTO_2 = "#52514e"
GRILLA = "#e6e5e0"
GRIS = "#b9b8b2"  # para "los demás" cuando se destaca uno
BUSQUEDA = "#6250d6"  # Google Trends (violeta: no es el color de ningún medio)
NOTAS = "#52514e"  # notas de los tres medios juntos

COLOR = {"telesol": "#2a78d6", "diariodecuyo": "#eb6834", "tiempo": "#1baf7a"}
NOMBRE = {"telesol": "Telesol", "diariodecuyo": "Diario de Cuyo", "tiempo": "Tiempo de San Juan"}
MEDIOS = ["telesol", "diariodecuyo", "tiempo"]


def aplicar():
    plt.rcParams.update({
        "figure.facecolor": SUPERFICIE,
        "axes.facecolor": SUPERFICIE,
        "savefig.facecolor": SUPERFICIE,
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10,
        "text.color": TEXTO,
        "axes.labelcolor": TEXTO_2,
        "axes.edgecolor": GRILLA,
        "axes.linewidth": 0.8,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.formatter.use_locale": False,
        "axes.grid.axis": "y",
        "grid.color": GRILLA,
        "grid.linewidth": 0.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": TEXTO_2,
        "ytick.color": TEXTO_2,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "lines.linewidth": 2,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
    })


def titulo(ax, titulo, subtitulo=None):
    ax.set_title(titulo, loc="left", pad=22 if subtitulo else 10)
    if subtitulo:
        ax.text(0, 1.02, subtitulo, transform=ax.transAxes, fontsize=9, color=TEXTO_2, va="bottom")


def coma(v, decimales=1):
    """Número con coma decimal y punto de miles (formato argentino)."""
    s = f"{v:,.{decimales}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def etiquetas_sin_choque(ax, puntos, separacion, dx):
    """Etiquetas al final de cada línea, corridas en vertical si se pisan.
    puntos: lista de (x, y, texto); separacion en unidades del eje y; dx = corrimiento en x."""
    puntos = sorted(puntos, key=lambda p: p[1])
    ys = []
    for _, y, _ in puntos:
        ys.append(max(y, ys[-1] + separacion) if ys else y)
    for (x, _, texto), y_et in zip(puntos, ys):
        ax.text(x + dx, y_et, texto, va="center", fontsize=9, color=TEXTO, clip_on=False)


def fuente(fig, texto):
    fig.text(0.01, -0.02, texto, fontsize=7.5, color=TEXTO_2, ha="left", va="top")
