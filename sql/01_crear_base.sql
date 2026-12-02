-- Proyecto 7: medios de San Juan
-- 01: creación de la base de datos

IF DB_ID('medios_sanjuan') IS NULL
    CREATE DATABASE medios_sanjuan;
    
GO

-- Recarga de busquedas con BULK INSERT
-- (Importar archivo plano leyó el punto decimal como separador de miles)
USE medios_sanjuan;
GO

TRUNCATE TABLE busquedas;

BULK INSERT busquedas
FROM 'C:\proyecto7\sql_busquedas.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    CODEPAGE = '65001',
    ROWTERMINATOR = '0x0a'
);

SELECT TOP 10 * FROM busquedas;

