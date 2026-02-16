USE EmpresaVentas;
GO

-- Tablas normalizadas (3FN)
IF OBJECT_ID('dbo.Ventas', 'U') IS NOT NULL DROP TABLE dbo.Ventas;
IF OBJECT_ID('dbo.Productos', 'U') IS NOT NULL DROP TABLE dbo.Productos;
IF OBJECT_ID('dbo.Clientes', 'U') IS NOT NULL DROP TABLE dbo.Clientes;
IF OBJECT_ID('dbo.Ciudades', 'U') IS NOT NULL DROP TABLE dbo.Ciudades;
GO

CREATE TABLE dbo.Ciudades (
    CiudadID INT IDENTITY(1,1) PRIMARY KEY,
    Ciudad NVARCHAR(80) NOT NULL UNIQUE
);

CREATE TABLE dbo.Clientes (
    ClienteID INT PRIMARY KEY,
    Nombre NVARCHAR(100) NOT NULL,
    Edad INT NOT NULL,
    CiudadID INT NOT NULL,
    CONSTRAINT FK_Clientes_Ciudades
        FOREIGN KEY (CiudadID) REFERENCES dbo.Ciudades(CiudadID)
);

CREATE TABLE dbo.Productos (
    ProductoID INT IDENTITY(1,1) PRIMARY KEY,
    Producto NVARCHAR(100) NOT NULL,
    Categoria NVARCHAR(60) NOT NULL,
    Precio DECIMAL(12,2) NOT NULL,
    CONSTRAINT UQ_Productos UNIQUE (Producto, Categoria, Precio)
);

CREATE TABLE dbo.Ventas (
    VentaID INT PRIMARY KEY,
    ClienteID INT NOT NULL,
    ProductoID INT NOT NULL,
    Fecha_Venta DATE NOT NULL,
    Cantidad INT NOT NULL,
    CONSTRAINT FK_Ventas_Clientes
        FOREIGN KEY (ClienteID) REFERENCES dbo.Clientes(ClienteID),
    CONSTRAINT FK_Ventas_Productos
        FOREIGN KEY (ProductoID) REFERENCES dbo.Productos(ProductoID)
);
GO

-- Poblar dimensiones desde raw
INSERT INTO dbo.Ciudades (Ciudad)
SELECT DISTINCT Ciudad
FROM dbo.Ventas_Raw
WHERE Ciudad IS NOT NULL;

INSERT INTO dbo.Clientes (ClienteID, Nombre, Edad, CiudadID)
SELECT DISTINCT r.ID_Cliente, r.Nombre, r.Edad, c.CiudadID
FROM dbo.Ventas_Raw r
JOIN dbo.Ciudades c ON c.Ciudad = r.Ciudad;

INSERT INTO dbo.Productos (Producto, Categoria, Precio)
SELECT DISTINCT Producto, Categoria, Precio
FROM dbo.Ventas_Raw;

-- Poblar hechos
INSERT INTO dbo.Ventas (VentaID, ClienteID, ProductoID, Fecha_Venta, Cantidad)
SELECT r.ID_Venta, r.ID_Cliente, p.ProductoID, r.Fecha_Venta, r.Cantidad
FROM dbo.Ventas_Raw r
JOIN dbo.Productos p
  ON p.Producto = r.Producto
 AND p.Categoria = r.Categoria
 AND p.Precio = r.Precio;
GO
