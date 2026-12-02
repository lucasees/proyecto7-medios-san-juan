-- Proyecto 7: medios de San Juan
-- 03: vistas para Power BI (período común 10/05/2026 - 22/11/2026)

USE medios_sanjuan;
GO

-- Notas del período común, una fila por nota (base para segmentadores y conteos)
CREATE OR ALTER VIEW dbo.vw_notas_periodo AS
SELECT nota_id, medio, seccion_comun, fecha
FROM dbo.notas
WHERE fecha BETWEEN '2026-05-10' AND '2026-11-22';
GO

-- Mix de secciones: notas por medio y sección
CREATE OR ALTER VIEW dbo.vw_mix_secciones AS
SELECT medio, seccion_comun, COUNT(*) AS notas
FROM dbo.notas
WHERE fecha BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY medio, seccion_comun;
GO

-- Fiesta del Sol: notas por medio y día, con la etapa (previa / pico)
CREATE OR ALTER VIEW dbo.vw_fiesta_del_sol AS
SELECT
    medio,
    fecha,
    CASE WHEN fecha <= '2026-11-19' THEN 'previa' ELSE 'pico' END AS etapa,
    COUNT(*) AS notas
FROM dbo.notas
WHERE (slug LIKE '%fiesta del sol%' OR slug LIKE '%fiesta nacional del sol%')
  AND fecha BETWEEN '2026-11-16' AND '2026-11-23'
GROUP BY medio, fecha;
GO

-- Servicio: total de notas y notas de servicio (distintas) por medio
CREATE OR ALTER VIEW dbo.vw_servicio AS
SELECT
    n.medio,
    COUNT(*) AS total_notas,
    COUNT(s.nota_id) AS notas_servicio
FROM dbo.notas n
LEFT JOIN (
    SELECT DISTINCT nota_id
    FROM dbo.nota_tema
    WHERE tema IN ('clima','zonda','jubilados_anses','dolar','empleo','sueldos_pagos','servicios_luz_agua')
) s ON s.nota_id = n.nota_id
WHERE n.fecha BETWEEN '2026-05-10' AND '2026-11-22'
GROUP BY n.medio;
GO

-- Búsquedas del período común, una fila por semana y término
CREATE OR ALTER VIEW dbo.vw_busquedas AS
SELECT semana, termino, tema, interes
FROM dbo.busquedas
WHERE semana BETWEEN '2026-05-10' AND '2026-11-22';
GO