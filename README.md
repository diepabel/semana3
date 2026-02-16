# Trabajo de investigación: Sistema de análisis de datos (Big Data)

## 1) Objetivo
Desarrollar un sistema de análisis de datos que permita extraer, almacenar, limpiar, normalizar, analizar y predecir información con SQL Server y Python.

## 2) Dataset
- Archivo: data/sales_raw.csv
- Registros: 1500
- Campos: ID_Venta, ID_Cliente, Nombre, Edad, Ciudad, Producto, Categoria, Precio, Fecha_Venta, Cantidad

Si necesitas regenerar el dataset:
1. Instala dependencias (opcional si ya tienes Python):
   - Ver requirements.txt
2. Ejecuta el generador:
   - python/generate_data.py

## 3) SQL Server
### 3.1 Crear base de datos
- Ejecuta [sql/01_create_db.sql](sql/01_create_db.sql)

### 3.2 Crear tabla raw e importar CSV
- Ejecuta [sql/02_create_raw_table.sql](sql/02_create_raw_table.sql)
- En SSMS: Import Data -> CSV -> data/sales_raw.csv -> dbo.Ventas_Raw

### 3.3 Limpieza de datos (opcional antes de normalizar)
- Ejecuta [sql/04_cleaning_queries.sql](sql/04_cleaning_queries.sql)

### 3.4 Normalización (1FN, 2FN, 3FN)
- Ejecuta [sql/03_normalize.sql](sql/03_normalize.sql)

Tablas finales:
- Clientes
- Ciudades
- Productos
- Ventas

## 4) Análisis y ML en Python
### 4.1 Instalar dependencias
- requirements.txt

### 4.2 Ejecutar análisis
- Script: [python/analysis_and_ml.py](python/analysis_and_ml.py)
- Genera:
  - python/output/ventas_por_mes.png
  - python/output/top_productos.png
  - python/output/top_clientes.png
  - python/output/hist_precios.png
  - python/output/forecast_ventas.csv
  - python/output/reporte_modelos.txt

## 5) Entregables
- Dataset CSV
- Scripts SQL
- Script de análisis y ML
- Gráficos y reporte

## 6) Conclusiones sugeridas
- Base de datos normalizada y funcional.
- Análisis con gráficos claros.
- Modelos predictivos básicos con métricas y pronóstico.
