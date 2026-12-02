"""Diccionario de temas: palabras del título (slug de la URL) -> tema.

Es una clasificación aproximada y explícita: una nota puede tener varios temas o ninguno.
Los patrones van sin tildes porque las URL no las tienen.
"""
import re

TEMAS = {
    "mineria": r"miner[aioe]s?|mineria|veladero|vicuna|josemaria|filo del sol|los azules|pachon|gualcamayo|casposo|hualilan|barrick|glencore|mcewen|litio|cobre",
    "sismos": r"sismos?|temblor(es)?|terremotos?|inpres",
    "zonda": r"viento zonda|alertas? (por )?(viento )?zonda|zonda (en|sopla|soplara|llega|llego|rafagas)|zondazo",
    "clima": r"pronostico|lluvias?|tormentas?|calor|frio|temperaturas?|granizo|nevadas?|alerta amarilla|alerta naranja",
    "fiesta_del_sol": r"fiesta (nacional )?del sol",
    "ciclismo": r"vuelta a san juan|ciclismo|ciclistas?",
    "san_martin_futbol": r"verdinegro|san martin de san juan|hilario sanchez|san martin (vs|ante|frente a|le gano|gano|perdio|empato|igualo|cayo|recibe|visita|enfrenta|derroto|vencio)",
    "futbol_nacional": r"boca|river|seleccion argentina|messi|scaloni",
    "dolar": r"dolar|blue",
    "inflacion_precios": r"inflacion|ipc|indice de precios|canasta basica|suba de precios",
    "sueldos_pagos": r"aguinaldo|sueldos?|salari(o|os|al|ales)|paritarias?|cronograma de pagos?|bono",
    "jubilados_anses": r"anses|jubilad[oa]s?|jubilacion(es)?|auh|pension(es)?",
    "empleo": r"empleos?|desempleo|despidos?|vacantes?|busqueda laboral|ofertas? (de )?(trabajo|empleo)|puestos? de trabajo",
    "servicios_luz_agua": r"cortes? de (luz|agua|energia)|sin (luz|agua)|energia san juan|obras sanitarias|osse",
    "agua_diques": r"sequia|rio san juan|caudal|deshielo|riego|emergencia hidrica|reservas? de agua|embalses?|nivel de los diques",
    "agro_vino": r"vendimia|uvas?|vinos?|bodegas?|vitivinicol\w*|cosecha|ajo|olivos?|melon(es)?",
    "energia_solar": r"solar(es)?|fotovoltaic\w*|renovables?",
    "turismo": r"turismo(?! carretera)|turistas?|ischigualasto|valle de la luna|vacaciones de invierno|fin de semana largo|feriado largo",
    "difunta_correa": r"difunta correa",
    "politica_provincial": r"orrego|unac|gioja|legislatura|concejo deliberante|intendentes?|diputados provinciales",
    "gobierno_nacional": r"milei|caputo|casa rosada|karina milei|adorni",
    "elecciones": r"elecciones|eleccion|electoral(es)?|comicios|votacion|boleta unica",
    "salud": r"dengue|gripe|covid|vacunas?|vacunacion|salud publica|ministerio de salud|obras? sociales?|osep|pami|bronquiolitis|varicela|sarampion|hantavirus|turnos? (medicos|en hospitales)|centros? de salud",
    "educacion": r"escuelas?|clases|docentes?|alumnos?|estudiantes?|universidad|unsj|educacion|ciclo lectivo",
    "inseguridad": r"robos?|robaron|asaltos?|homicidios?|crimen(es)?|delincuentes?|ladron(es)?|motochorros?",
    "transito_transporte": r"choques?|choco|accidentes? (vial(es)?|de transito)|vuelco|siniestros? vial(es)?|colectivos?|red tulum",
}

_COMPILADOS = {t: re.compile(rf"\b({p})\b") for t, p in TEMAS.items()}


def etiquetar(slug):
    """Lista de temas que aparecen en el slug (minúsculas, sin tildes)."""
    if not isinstance(slug, str):
        return []
    return [t for t, rx in _COMPILADOS.items() if rx.search(slug)]

# Término de Google Trends -> tema del diccionario (para cruzar demanda con oferta).
# Sin datos suficientes en San Juan: sequia, vendimia, paneles solares, calendario escolar.
TERMINO_A_TEMA = {
    "anses": "jubilados_anses",
    "clima": "clima",
    "boca": "futbol_nacional",
    "zonda": "zonda",
    "trabajo": "empleo",
    "empleo": "empleo",
    "dolar blue": "dolar",
    "accidente": "transito_transporte",
    "san martin de san juan": "san_martin_futbol",
    "robo": "inseguridad",
    "fiesta del sol": "fiesta_del_sol",
    "elecciones": "elecciones",
    "dengue": "salud",
    "aguinaldo": "sueldos_pagos",
    "temblor": "sismos",
    "vuelta a san juan": "ciclismo",
    "milei": "gobierno_nacional",
    "orrego": "politica_provincial",
    "mineria": "mineria",
    "veladero": "mineria",
    "inflacion": "inflacion_precios",
    "difunta correa": "difunta_correa",
    "ischigualasto": "turismo",
    "corte de luz": "servicios_luz_agua",
}
