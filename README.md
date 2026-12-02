# Qué publican y qué se busca: los medios digitales de San Juan en datos

**¿Lo que publican los tres medios digitales más grandes de San Juan coincide con lo que la gente busca en Google?**

Analicé 343.368 notas de Diario de Cuyo, Tiempo de San Juan y Telesol (2021–2026) y cinco años de búsquedas de Google Trends en la provincia. Todo con datos públicos, sin bajar el texto de ninguna nota. Python para conseguir y analizar, SQL Server para guardar y consultar, Power BI para el tablero.

![Servicio frente a agenda](img/04_servicio_vs_agenda.png)

---

## Por qué este proyecto

Un medio digital sabe cuántas notas publica, pero pocas veces cruza eso con lo que la gente busca. Quise ver hasta dónde se puede llegar solo con lo que está a la vista de cualquiera: lo que cada medio le muestra a Google (su mapa del sitio) y lo que la provincia busca en Google. Al final explico cómo responder las mismas preguntas con los datos propios de un medio (GA4 y Search Console), que es donde está la audiencia de verdad.

---

## Los hallazgos

### 1. Google se usa para servicio; los medios publican agenda

Entre mayo y noviembre de 2026, el **62%** del interés de búsqueda medido fue de temas de servicio: clima, zonda, ANSES, dólar, trabajo, aguinaldo, cortes de luz. Esos temas ocuparon el **21%** de las notas con tema. Con la agenda pasa al revés: gobierno nacional, minería, inseguridad y política provincial ocuparon el **40%** de las notas y apenas el **3%** de las búsquedas.

**Por qué importa:** Google no es la puerta de entrada para todo. La gente busca ahí datos útiles y lee la agenda entrando directo al medio o por redes. Para un medio, las notas de servicio son las que pueden captar tráfico de búsqueda, y eso se mide con Search Console.

> **Cómo leerlo:** cada término se busca con una intención distinta (entrar a una página, ver un dato, informarse). El gráfico muestra una tendencia, no cuántas veces "importa" más un tema que otro.

### 2. Tres medios con perfiles distintos

![Mix de secciones](img/02_mix_secciones.png)

Hoy los tres publican volúmenes parecidos: entre 85 y 93 notas por día en noviembre de 2026. Pero el mix cambia mucho. Telesol es el más local (29% de sus notas son provinciales, contra 15–16% de los otros dos). Diario de Cuyo es el que más publica espectáculos y redes (12,5%, contra 3–5%). Tiempo de San Juan es el que más publica política e internacional.

![Notas por día](img/01_notas_por_dia.png)

### 3. Los picos de búsqueda se pueden predecir

![Picos de búsqueda](img/05_picos.png)

El aguinaldo se busca cada junio y cada diciembre. La Fiesta Nacional del Sol, el zonda, las elecciones y el dengue tienen picos que se repiten. **Por qué importa:** un calendario editorial puede tener la nota de servicio publicada antes del pico y sostenerla durante el pico, que es cuando más se busca.

### 4. La minería ganó espacio en los medios mucho más rápido que en las búsquedas

![Minería](img/06_mineria.png)

En Diario de Cuyo y Tiempo de San Juan, las notas sobre minería pasaron del 0,5% en 2021 al 1,4% en 2025 y al 3,1% en 2026: más del doble en un año. Las búsquedas de "minería" y "Veladero" también subieron, pero menos (+45% de 2025 a 2026) y desde un nivel bajo. Es el sector que más crece en la provincia; en Google se lo busca poco.

### 5. Fiesta Nacional del Sol 2026: anticipar no es lo mismo que captar el pico

![Fiesta del Sol](img/07_fiesta_del_sol.png)

Google Trends, día por día, marca el pico de búsqueda entre el 20 y el 23 de noviembre. En la previa (16 al 19), Telesol y Tiempo de San Juan publicaron 17 notas cada uno sobre la Fiesta; Diario de Cuyo, 10. En los cuatro días de mayor búsqueda, Tiempo publicó 48, Diario de Cuyo 22 y Telesol 16. Cada medio repartió distinto su esfuerzo: Tiempo concentró en el pico el 68% de su cobertura de la Fiesta; Diario de Cuyo, el 59%; Telesol, el 41%.

**Por qué importa:** el pico es cuando más gente llega desde Google buscando el tema. Publicar antes ayuda a posicionar las notas; sostener la cobertura durante el pico es lo que capta ese tráfico. Qué le rindió más a cada medio se sabe con GA4 y Search Console.

### 6. Cuánto archivo ve Google de cada medio

![Archivo en el mapa del sitio](img/08_archivo_sitemap.png)

El mapa del sitio es la lista de páginas que un medio le entrega a Google para que las encuentre. El de Diario de Cuyo llega hasta febrero de 2009 y el de Tiempo de San Juan hasta octubre de 2011. El de Telesol empieza el 10 de mayo de 2026, unos seis meses atrás.

Al principio pensé que Telesol borraba las notas viejas de su mapa. Comparé dos copias bajadas en días seguidos y no: la nota más vieja era la misma en las dos. La fecha coincide con un **cambio de web**. Las notas anteriores tenían otro formato de dirección (`telesoldiario.com/454414-titulo`) y Google todavía las muestra en sus resultados. Probé diez direcciones de la web anterior (el presupuesto provincial 2025, las multas de tránsito y el túnel de Zonda, entre otras): las diez abren una página que dice **"404: página no encontrada"**, y el servidor igual responde que todo está bien (código 200). Para Google, esas páginas siguen vivas pero vacías.

**Por qué importa:** las notas de servicio que se vuelven a buscar cada año (aguinaldo, Fiesta del Sol, zonda) dependen de que Google las siga encontrando. Cuando un medio cambia de web, la práctica habitual es redirigir cada dirección vieja a la nueva (redirección 301): así se conserva el tráfico que traían. Cuántas notas viejas están en esta situación y cuántos clics de Google llegan a páginas vacías se mide en Search Console.

---

## Cómo medir esto con datos reales

Este análisis dice **qué se publica y qué se busca**, no **qué se lee**. Con las herramientas propias de un medio, las mismas preguntas se responden con su audiencia real:

| Pregunta | Herramienta | Qué se configura |
|---|---|---|
| ¿Qué temas traen audiencia? | GA4 | Dimensiones personalizadas "tema" y "sección" en cada nota; informe de páginas por tema |
| ¿Qué notas captan la búsqueda de Google? | Search Console + GA4 | Consultas por página; notas de servicio que posicionan antes y durante los picos |
| ¿Publicamos a tiempo para los picos? | GA4 + calendario editorial | Fecha de publicación frente a sesiones por día en aguinaldo, zonda, Fiesta del Sol |
| ¿Las acciones presenciales suman audiencia digital? | GA4 (QR con UTM) + Instagram Insights | QR con UTM en stands y sorteos; conversión "inscripción"; seguidores antes y después |
| ¿Cuánto archivo pierde visibilidad? | Search Console | Páginas indexadas frente a páginas del mapa del sitio |

---

## Datos y método

| Fase | Herramienta | Qué se hizo |
|---|---|---|
| Lo que publican | Python (`urllib`), una consulta por segundo | Descarga de los mapas del sitio de los tres medios. Solo URL, sección y fecha |
| Limpieza | Python | Deduplicación (Diario de Cuyo publicaba cada nota con dos URL hasta 2023), fechas en hora argentina, secciones unificadas entre medios |
| Temas | Diccionario de 26 temas (`scripts/temas.py`) | Clasificación por palabras del título, revisada con muestras reales de cada tema |
| Lo que se busca | Google Trends (San Juan, semanal, nov-2021 → nov-2026) | 11 descargas de 5 términos con un término ancla en común; todo llevado a una sola escala. Más una descarga diaria de los últimos 30 días para la Fiesta del Sol |
| Análisis y gráficos | pandas, matplotlib, Jupyter | `notebooks/analisis_medios_san_juan.ipynb` |
| Base de datos | SQL Server 2025 + SSMS | Tres tablas, consultas de los hallazgos y cinco vistas (`sql/`) |
| Tablero | Power BI Desktop | Modelo en estrella, ocho medidas DAX, tres páginas (`powerbi/`) |

### Del notebook a la base de datos y al tablero

Con el análisis hecho en pandas, cargué los datos en SQL Server y armé un tablero en Power BI. Quería ver si las mismas preguntas daban las mismas respuestas en las herramientas que piden casi todas las búsquedas de analista. Dieron igual: notas por medio, porcentaje local, porcentaje de servicio, Fiesta del Sol y búsquedas coinciden en pandas, SQL y Power BI.

![Tablero en Power BI: panorama](img/powerbi_1.png)

La base tiene tres tablas: `notas`, `nota_tema` y `busquedas`. Los temas van aparte porque una nota puede tener más de uno. En `sql/02_consultas.sql` están las consultas de los hallazgos y en `sql/03_vistas.sql`, las cinco vistas que lee Power BI. Las vistas guardan conteos y no porcentajes, porque un promedio de porcentajes de grupos de distinto tamaño da mal; la división la hace Power BI al final.

El tablero (`powerbi/proyecto7_medios.pbix`) usa un modelo en estrella, con la tabla de medios en el centro, y ocho medidas en DAX. Tiene tres páginas: panorama, Fiesta del Sol y lo que se busca.

<details>
<summary>Las otras dos páginas del tablero</summary>

![Tablero en Power BI: Fiesta del Sol](img/powerbi_2.png)

![Tablero en Power BI: lo que se busca](img/powerbi_3.png)

</details>

**Dos errores que no avisan.** Ninguno de los dos tira un mensaje de error; los vi porque comparé cada resultado con el de pandas.

1. Al importar las búsquedas, Windows (configurado en español) leyó el punto decimal como separador de miles. 0,5304 entró como 5304 y el promedio de "clima" daba 93.911 en vez de 12,11. El tipo de columna estaba bien: el problema estaba en los valores. Vacié la tabla y la recargué con `BULK INSERT`.
2. Al cruzar notas con temas, una nota con dos temas aparece dos veces. Con `COUNT(*)`, Telesol tenía 1.011 notas de servicio; contando notas distintas (`COUNT(DISTINCT)`) son 971. Dejé la versión equivocada en el script, marcada, para que se vea la diferencia.

**Lo que controlé antes de confiar en los números:**
- En Diario de Cuyo, la fecha de cada nota cae en el mes de su archivo en el 100% de los casos.
- En Tiempo de San Juan, el 99% de las notas cae dentro de los 30 días de su archivo.
- En Telesol, la fecha del mapa del sitio coincide con el día de publicación en 202 de 202 notas recientes.
- Telesol: tres copias de su mapa del sitio (25, 26 y 30/11/2026) empiezan en la misma nota del 10/05/2026, y diez direcciones de su web anterior devuelven una página de "no encontrada" con código 200 (comprobado el 26/11 y otra vez el 02/12/2026).
- Los cinco resultados principales dan lo mismo en pandas, en SQL Server y en Power BI.
- Las dos tandas de Google Trends coinciden en los términos con picos marcados (por ejemplo, Fiesta del Sol: 0,27 contra 0,25).

---

## Estructura del repositorio

```
├── scripts/
│   ├── 01_descargar_mapas.py     # Descarga los mapas del sitio (1 consulta por segundo)
│   ├── 02_procesar_mapas.py      # Una fila por nota: medio, sección, título, fecha
│   ├── 03_unificar_trends.py     # Une los 11 lotes de Google Trends en una escala
│   ├── temas.py                  # Diccionario de temas y vínculo con los términos de búsqueda
│   └── estilo.py                 # Estilo común de los gráficos
├── notebooks/
│   └── analisis_medios_san_juan.ipynb
├── sql/
│   ├── 01_crear_base.sql         # Crea la base y recarga las búsquedas
│   ├── 02_consultas.sql          # Control de carga y consultas de los hallazgos
│   └── 03_vistas.sql             # Las cinco vistas que lee Power BI
├── powerbi/
│   └── proyecto7_medios.pbix     # Tablero de tres páginas
├── img/                          # Gráficos del análisis y capturas del tablero
├── docs/
│   └── instructivo_google_trends.md
└── requirements.txt
```

Los datos no están en el repo: son material de los medios y de Google. La única excepción es el tablero de Power BI, que guarda adentro los conteos por medio, sección y fecha y el índice de Google Trends del período comparado (ningún título ni texto de notas). Para reproducirlo, corré `scripts/01_descargar_mapas.py`, exportá Google Trends con el instructivo de `docs/` y después `02` y `03`. Para la parte de SQL, las notas (con su número de identificación), los temas de cada nota y las búsquedas se exportan con pandas a tres CSV (`sql_notas`, `sql_nota_tema` y `sql_busquedas`), que se importan en SQL Server antes de correr los scripts de `sql/`.

---

## Una nota honesta sobre las limitaciones

Esto no mide la audiencia real de ningún medio; eso está en su GA4. Además:

- Google Trends es relativo (0 a 100 dentro de cada descarga) y redondea a cero lo que se busca poco. En San Juan no hubo datos suficientes para "sequía", "vendimia", "paneles solares" ni "calendario escolar".
- Los temas salen de palabras del título, así que la clasificación es aproximada: "elecciones", por ejemplo, incluye elecciones de otros países.
- El mapa del sitio de Telesol empieza el 10 de mayo de 2026 (coincide con un cambio de web). Por eso comparo a los tres medios solo de mayo a noviembre de 2026.
- A Diario de Cuyo le falta en su archivo el período de mayo a noviembre de 2024.
- Facebook, Instagram, YouTube y la TV quedan afuera. Según un relevamiento de Arias Comunicación (oct. 2025), Instagram es la plataforma que más vistas aporta al video local, pero sus métricas no se pueden bajar de cuentas ajenas.

---

## Sobre el uso de IA

Usé Claude Code como herramienta de trabajo para el análisis.

---

## Autor

Lucas Espinosa — [LinkedIn](https://www.linkedin.com/in/lucasespinosaa/) · [Portfolio](https://lucasees.github.io/portfolio/)

**Fuentes:** mapas del sitio públicos de diariodecuyo.com.ar, tiempodesanjuan.com y telesoldiario.com (permitidos por su `robots.txt`); Google Trends.
