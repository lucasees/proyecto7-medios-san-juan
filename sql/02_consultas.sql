-- Proyecto 7: medios de San Juan
-- 02: consultas de control y de hallazgos

USE medios_sanjuan;
GO

-- Control de carga: filas por tabla
SELECT COUNT(*) AS filas_notas      FROM notas;
SELECT COUNT(*) AS filas_nota_tema  FROM nota_tema;
SELECT COUNT(*) AS filas_busquedas  FROM busquedas;

-- a) Notas por medio en el período común (10/05/2026 - 22/11/2026)
SELECT
    medio,
    COUNT(*) AS notas
FROM notas
WHERE fecha BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY medio
ORDER BY notas DESC;

-- b) % de notas locales por medio en el período común
SELECT
    medio,
    COUNT(*) AS total_notas,
    SUM(CASE WHEN seccion_comun = 'local' THEN 1 ELSE 0 END) AS notas_locales,
    ROUND(100.0 * SUM(CASE WHEN seccion_comun = 'local' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_local
FROM notas
WHERE fecha BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY medio
ORDER BY pct_local DESC;

-- c) Fiesta del Sol: notas en la previa (16-19/11) y en el pico (20-23/11)
SELECT
    medio,
    SUM(CASE WHEN fecha BETWEEN '2026-11-16' AND '2026-11-19' THEN 1 ELSE 0 END) AS previa,
    SUM(CASE WHEN fecha BETWEEN '2026-11-20' AND '2026-11-23' THEN 1 ELSE 0 END) AS pico
FROM notas
WHERE (slug LIKE '%fiesta del sol%' OR slug LIKE '%fiesta nacional del sol%')
GROUP BY medio
ORDER BY pico DESC;

-- d) Notas de servicio. Versión 1 (INCORRECTA a propósito): cuenta filas, no notas
SELECT
    n.medio,
    COUNT(*) AS filas
FROM notas n
JOIN nota_tema t ON t.nota_id = n.nota_id
WHERE n.fecha BETWEEN '2026-05-10' AND '2026-11-22'
  AND t.tema IN ('clima','zonda','jubilados_anses','dolar','empleo','sueldos_pagos','servicios_luz_agua')
GROUP BY n.medio;

-- d) Notas de servicio. Versión 2 (CORRECTA): cuenta notas distintas
SELECT
    n.medio,
    COUNT(DISTINCT n.nota_id) AS notas_servicio
FROM notas n
JOIN nota_tema t ON t.nota_id = n.nota_id
WHERE n.fecha BETWEEN '2026-05-10' AND '2026-11-22'
  AND t.tema IN ('clima','zonda','jubilados_anses','dolar','empleo','sueldos_pagos','servicios_luz_agua')
GROUP BY n.medio;

-- d) % de notas de servicio por medio en el período común (versión final)

SELECT
    n.medio,
    COUNT(*) AS total_notas,
    COUNT(s.nota_id) AS notas_servicio,
    ROUND(100.0 * COUNT(s.nota_id) / COUNT(*), 1) AS pct_servicio
FROM notas n
LEFT JOIN (
    SELECT DISTINCT nota_id
    FROM nota_tema
    WHERE tema IN ('clima','zonda','jubilados_anses','dolar','empleo','sueldos_pagos','servicios_luz_agua')
) s ON s.nota_id = n.nota_id
WHERE n.fecha BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY n.medio
ORDER BY pct_servicio DESC;

-- e) Búsquedas en Google: interés promedio por término en el período común
--    (1 = búsqueda de "zonda" en una semana promedio)
SELECT TOP 5
    termino,
    ROUND(AVG(interes), 2) AS interes_promedio
FROM busquedas
WHERE semana BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY termino
ORDER BY interes_promedio DESC;