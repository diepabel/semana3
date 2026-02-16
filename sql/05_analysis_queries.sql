-- =====================================================
-- CONSULTAS DE ANÁLISIS Y REPORTES
-- Base de datos: EmpresaVentas
-- =====================================================

USE EmpresaVentas;
GO

-- =====================================================
-- 1. VENTAS POR MES
-- =====================================================
SELECT 
    YEAR(V.Fecha_Venta) AS Anio,
    MONTH(V.Fecha_Venta) AS Mes,
    COUNT(*) AS Total_Transacciones,
    SUM(V.Cantidad) AS Total_Unidades,
    SUM(V.Cantidad * P.Precio) AS Total_Ventas
FROM dbo.Ventas V
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY YEAR(V.Fecha_Venta), MONTH(V.Fecha_Venta)
ORDER BY Anio, Mes;
GO

-- =====================================================
-- 2. TOP 10 PRODUCTOS MÁS VENDIDOS
-- =====================================================
SELECT TOP 10
    P.Producto,
    P.Categoria,
    SUM(V.Cantidad) AS Total_Unidades,
    SUM(V.Cantidad * P.Precio) AS Total_Ingresos,
    AVG(P.Precio) AS Precio_Promedio
FROM dbo.Ventas V
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY P.Producto, P.Categoria
ORDER BY Total_Unidades DESC;
GO

-- =====================================================
-- 3. TOP 10 CLIENTES CON MAYOR CONSUMO
-- =====================================================
SELECT TOP 10
    C.ClienteID,
    C.Nombre,
    C.Edad,
    CIU.Ciudad,
    COUNT(*) AS Total_Compras,
    SUM(V.Cantidad * P.Precio) AS Total_Gastado,
    AVG(V.Cantidad * P.Precio) AS Ticket_Promedio
FROM dbo.Ventas V
JOIN dbo.Clientes C ON C.ClienteID = V.ClienteID
JOIN dbo.Ciudades CIU ON CIU.CiudadID = C.CiudadID
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY C.ClienteID, C.Nombre, C.Edad, CIU.Ciudad
ORDER BY Total_Gastado DESC;
GO

-- =====================================================
-- 4. VENTAS POR CIUDAD
-- =====================================================
SELECT 
    CIU.Ciudad,
    COUNT(DISTINCT C.ClienteID) AS Total_Clientes,
    COUNT(*) AS Total_Ventas,
    SUM(V.Cantidad * P.Precio) AS Total_Ingresos
FROM dbo.Ventas V
JOIN dbo.Clientes C ON C.ClienteID = V.ClienteID
JOIN dbo.Ciudades CIU ON CIU.CiudadID = C.CiudadID
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY CIU.Ciudad
ORDER BY Total_Ingresos DESC;
GO

-- =====================================================
-- 5. VENTAS POR CATEGORÍA
-- =====================================================
SELECT 
    P.Categoria,
    COUNT(*) AS Total_Transacciones,
    SUM(V.Cantidad) AS Total_Unidades,
    SUM(V.Cantidad * P.Precio) AS Total_Ingresos,
    AVG(V.Cantidad * P.Precio) AS Ingreso_Promedio
FROM dbo.Ventas V
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY P.Categoria
ORDER BY Total_Ingresos DESC;
GO

-- =====================================================
-- 6. ANÁLISIS DE EDAD DE CLIENTES
-- =====================================================
SELECT 
    CASE 
        WHEN Edad BETWEEN 18 AND 25 THEN '18-25'
        WHEN Edad BETWEEN 26 AND 35 THEN '26-35'
        WHEN Edad BETWEEN 36 AND 45 THEN '36-45'
        WHEN Edad BETWEEN 46 AND 55 THEN '46-55'
        WHEN Edad > 55 THEN '56+'
    END AS Rango_Edad,
    COUNT(DISTINCT C.ClienteID) AS Total_Clientes,
    SUM(V.Cantidad * P.Precio) AS Total_Ventas
FROM dbo.Clientes C
JOIN dbo.Ventas V ON V.ClienteID = C.ClienteID
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY 
    CASE 
        WHEN Edad BETWEEN 18 AND 25 THEN '18-25'
        WHEN Edad BETWEEN 26 AND 35 THEN '26-35'
        WHEN Edad BETWEEN 36 AND 45 THEN '36-45'
        WHEN Edad BETWEEN 46 AND 55 THEN '46-55'
        WHEN Edad > 55 THEN '56+'
    END
ORDER BY Rango_Edad;
GO

-- =====================================================
-- 7. TENDENCIA TRIMESTRAL
-- =====================================================
SELECT 
    YEAR(V.Fecha_Venta) AS Anio,
    DATEPART(QUARTER, V.Fecha_Venta) AS Trimestre,
    COUNT(*) AS Total_Transacciones,
    SUM(V.Cantidad * P.Precio) AS Total_Ventas
FROM dbo.Ventas V
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID
GROUP BY YEAR(V.Fecha_Venta), DATEPART(QUARTER, V.Fecha_Venta)
ORDER BY Anio, Trimestre;
GO

-- =====================================================
-- 8. PRODUCTOS CON MAYOR MARGEN (SIMULADO)
-- Asumiendo que productos más caros tienen mayor margen
-- =====================================================
SELECT TOP 10
    P.Producto,
    P.Categoria,
    P.Precio,
    SUM(V.Cantidad) AS Unidades_Vendidas,
    SUM(V.Cantidad * P.Precio) AS Ingresos_Totales
FROM dbo.Productos P
JOIN dbo.Ventas V ON V.ProductoID = P.ProductoID
GROUP BY P.Producto, P.Categoria, P.Precio
ORDER BY P.Precio DESC, Unidades_Vendidas DESC;
GO

-- =====================================================
-- 9. CLIENTES INACTIVOS (sin compras en últimos 180 días)
-- =====================================================
WITH UltimaCompra AS (
    SELECT 
        ClienteID,
        MAX(Fecha_Venta) AS Ultima_Compra
    FROM dbo.Ventas
    GROUP BY ClienteID
)
SELECT 
    C.ClienteID,
    C.Nombre,
    CIU.Ciudad,
    UC.Ultima_Compra,
    DATEDIFF(DAY, UC.Ultima_Compra, GETDATE()) AS Dias_Inactividad
FROM dbo.Clientes C
JOIN dbo.Ciudades CIU ON CIU.CiudadID = C.CiudadID
JOIN UltimaCompra UC ON UC.ClienteID = C.ClienteID
WHERE DATEDIFF(DAY, UC.Ultima_Compra, GETDATE()) > 180
ORDER BY Dias_Inactividad DESC;
GO

-- =====================================================
-- 10. REPORTE EJECUTIVO GENERAL
-- =====================================================
SELECT 
    'Total Ventas' AS Metrica, 
    COUNT(*) AS Valor
FROM dbo.Ventas
UNION ALL
SELECT 
    'Total Clientes', 
    COUNT(DISTINCT ClienteID)
FROM dbo.Clientes
UNION ALL
SELECT 
    'Total Productos', 
    COUNT(*)
FROM dbo.Productos
UNION ALL
SELECT 
    'Total Ciudades', 
    COUNT(*)
FROM dbo.Ciudades
UNION ALL
SELECT 
    'Ingreso Total', 
    CAST(SUM(V.Cantidad * P.Precio) AS INT)
FROM dbo.Ventas V
JOIN dbo.Productos P ON P.ProductoID = V.ProductoID;
GO
