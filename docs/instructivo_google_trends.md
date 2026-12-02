# Cómo exportar Google Trends (paso a paso)

Son **7 descargas**. Cada link ya trae todo configurado: San Juan, últimos 5 años y los 5 términos. Vos solo abrís el link y apretás descargar. Unos 10 minutos.

Hacelas todas **el mismo día**: Google recalcula los datos a diario y, si mezclás días, las series no cuadran.

## Por qué siempre aparece "anses"

Google Trends no da cantidad de búsquedas. Da un índice de 0 a 100 que se calcula **dentro de cada descarga**, así que dos descargas distintas no se pueden comparar. "anses" va en las 7 como **ancla**: con ella después llevo todo a la misma escala.

## Los 7 links

| Lote | Términos | Link |
|---|---|---|
| 1 | anses · mineria · temblor · zonda · clima | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,mineria,temblor,zonda,clima&hl=es) |
| 2 | anses · fiesta del sol · vuelta a san juan · san martin de san juan · boca | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,fiesta%20del%20sol,vuelta%20a%20san%20juan,san%20martin%20de%20san%20juan,boca&hl=es) |
| 3 | anses · dolar blue · inflacion · aguinaldo · empleo | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,dolar%20blue,inflacion,aguinaldo,empleo&hl=es) |
| 4 | anses · corte de luz · sequia · vendimia · paneles solares | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,corte%20de%20luz,sequia,vendimia,paneles%20solares&hl=es) |
| 5 | anses · ischigualasto · difunta correa · orrego · milei | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,ischigualasto,difunta%20correa,orrego,milei&hl=es) |
| 6 | anses · elecciones · dengue · calendario escolar · robo | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,elecciones,dengue,calendario%20escolar,robo&hl=es) |
| 7 | anses · accidente | [abrir](https://trends.google.com/trends/explore?date=today%205-y&geo=AR-J&q=anses,accidente&hl=es) |

## En cada link

1. **Abrilo en Chrome.** Esperá a que cargue el gráfico.
2. **Controlá arriba de todo** que diga *San Juan, Argentina* y *Últimos 5 años*. Si dice otra cosa, avisame y no descargues.
3. En el recuadro **"Interés a lo largo del tiempo"**, tocá el ícono de **descarga** (flecha hacia abajo, arriba a la derecha del recuadro).
4. Se baja un archivo `multiTimeline.csv` a tu carpeta **Descargas**. **No lo renombres:** yo lo identifico por los términos que tiene adentro.
5. Pasá al link siguiente.

Cuando termines los 7, avisame. Yo los busco en Descargas, los renombro y los muevo a la carpeta del proyecto.

## Si algo sale raro

- **"Error 429" o "Algo salió mal":** Google frena cuando ve muchas consultas seguidas. Esperá un par de minutos y recargá. Si sigue, iniciá sesión con tu cuenta de Google.
- **Un término aparece casi todo en 0 o "<1":** está bien, es un dato (en San Juan casi no se busca). Descargalo igual.
- **No aparece el ícono de descarga:** bajá un poco la página, a veces queda tapado por un aviso de cookies. Si te pide aceptar cookies, elegí **Rechazar todo**.
