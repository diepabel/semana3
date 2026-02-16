USE EmpresaVentas;
GO

-- Eliminar duplicados en raw (si existieran)
WITH cte AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY ID_Venta, ID_Cliente, Nombre, Edad, Ciudad, Producto, Categoria, Precio, Fecha_Venta, Cantidad
               ORDER BY ID_Venta
           ) AS rn
    FROM dbo.Ventas_Raw
)
DELETE FROM cte WHERE rn > 1;
GO

-- Validación de rangos y nulos (ejemplo)
DELETE FROM dbo.Ventas_Raw
WHERE Edad < 18 OR Edad > 80;

DELETE FROM dbo.Ventas_Raw
WHERE Precio <= 0 OR Precio > 10000;

DELETE FROM dbo.Ventas_Raw
WHERE Fecha_Venta IS NULL OR Fecha_Venta < '2020-01-01';

DELETE FROM dbo.Ventas_Raw
WHERE Cantidad <= 0;
GO
