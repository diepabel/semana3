USE EmpresaVentas;
GO

IF OBJECT_ID('dbo.Ventas_Raw', 'U') IS NOT NULL
    DROP TABLE dbo.Ventas_Raw;
GO

CREATE TABLE dbo.Ventas_Raw (
    ID_Venta INT NOT NULL,
    ID_Cliente INT NOT NULL,
    Nombre NVARCHAR(100) NOT NULL,
    Edad INT NOT NULL,
    Ciudad NVARCHAR(80) NOT NULL,
    Producto NVARCHAR(100) NOT NULL,
    Categoria NVARCHAR(60) NOT NULL,
    Precio DECIMAL(12,2) NOT NULL,
    Fecha_Venta DATE NOT NULL,
    Cantidad INT NOT NULL
);
GO

-- Importar data/sales_raw.csv con SSMS (Import Data)
