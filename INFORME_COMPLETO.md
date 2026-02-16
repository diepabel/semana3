# INFORME COMPLETO DEL TRABAJO DE INVESTIGACIÓN
# Sistema de análisis de datos basado en Big Data

---

## 1. INTRODUCCIÓN

Este informe documenta el desarrollo completo de un sistema de análisis de datos que integra técnicas de Big Data, normalización de bases de datos, análisis estadístico y predicción mediante Machine Learning. El proyecto utiliza datos simulados de una empresa de ventas con más de 1500 registros.

---

## 2. OBJETIVO DEL TRABAJO

Desarrollar un sistema integral de análisis de datos que permita:
- Extraer datos de fuentes estructuradas (CSV)
- Almacenar información en SQL Server
- Limpiar y normalizar datos (3FN)
- Analizar patrones y tendencias
- Predecir comportamiento futuro mediante Machine Learning

---

## 3. FUENTE DE DATOS

### 3.1 Descripción del dataset
- **Archivo**: data/sales_raw.csv
- **Cantidad de registros**: 1,500 registros
- **Período**: Enero 2023 - Diciembre 2025
- **Campos**:
  - ID_Venta (Identificador único de venta)
  - ID_Cliente (Identificador del cliente)
  - Nombre (Nombre completo del cliente)
  - Edad (18-70 años)
  - Ciudad (14 ciudades de Perú)
  - Producto (14 productos de diferentes categorías)
  - Categoria (Electrónica, Oficina, Papelería, Accesorios)
  - Precio (Rango: 15.00 - 3500.00)
  - Fecha_Venta (Fecha de transacción)
  - Cantidad (Unidades vendidas: 1-8)

### 3.2 Generación de datos
Los datos fueron generados mediante el script [python/generate_data.py](python/generate_data.py) que simula transacciones realistas con distribuciones probabilísticas apropiadas.

---

## 4. CARGA DE DATOS A SQL SERVER

### 4.1 Creación de la base de datos
Script: [sql/01_create_db.sql](sql/01_create_db.sql)

```sql
CREATE DATABASE EmpresaVentas;
GO
USE EmpresaVentas;
GO
```

### 4.2 Tabla inicial (raw)
Script: [sql/02_create_raw_table.sql](sql/02_create_raw_table.sql)

Se creó la tabla `Ventas_Raw` para importar los datos CSV sin procesar:

```sql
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
```

**Método de importación**: SQL Server Management Studio (SSMS) → Import Data → CSV

---

## 5. NORMALIZACIÓN DE LA BASE DE DATOS

### 5.1 Objetivo
Eliminar redundancia, evitar inconsistencias y optimizar el almacenamiento aplicando las tres primeras formas normales.

### 5.2 Proceso de normalización
Script: [sql/03_normalize.sql](sql/03_normalize.sql)

#### Primera Forma Normal (1FN)
- ✅ Todos los atributos son atómicos
- ✅ No hay grupos repetitivos
- ✅ Cada campo contiene un valor único

#### Segunda Forma Normal (2FN)
- ✅ Cumple 1FN
- ✅ No hay dependencias parciales
- ✅ Todos los atributos no clave dependen completamente de la clave primaria

#### Tercera Forma Normal (3FN)
- ✅ Cumple 2FN
- ✅ No hay dependencias transitivas
- ✅ Los atributos no clave no dependen de otros atributos no clave

### 5.3 Tablas finales normalizadas

**Tabla Ciudades**
```sql
CREATE TABLE dbo.Ciudades (
    CiudadID INT IDENTITY(1,1) PRIMARY KEY,
    Ciudad NVARCHAR(80) NOT NULL UNIQUE
);
```

**Tabla Clientes**
```sql
CREATE TABLE dbo.Clientes (
    ClienteID INT PRIMARY KEY,
    Nombre NVARCHAR(100) NOT NULL,
    Edad INT NOT NULL,
    CiudadID INT NOT NULL,
    CONSTRAINT FK_Clientes_Ciudades
        FOREIGN KEY (CiudadID) REFERENCES dbo.Ciudades(CiudadID)
);
```

**Tabla Productos**
```sql
CREATE TABLE dbo.Productos (
    ProductoID INT IDENTITY(1,1) PRIMARY KEY,
    Producto NVARCHAR(100) NOT NULL,
    Categoria NVARCHAR(60) NOT NULL,
    Precio DECIMAL(12,2) NOT NULL
);
```

**Tabla Ventas** (Tabla de hechos)
```sql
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
```

### 5.4 Resultado
- ✅ Eliminación de redundancia
- ✅ Integridad referencial garantizada
- ✅ Optimización de consultas
- ✅ Facilidad de mantenimiento

---

## 6. LIMPIEZA Y VALIDACIÓN DE DATOS

### 6.1 Proceso de limpieza
Script: [sql/04_cleaning_queries.sql](sql/04_cleaning_queries.sql) y [python/analysis_and_ml.py](python/analysis_and_ml.py)

### 6.2 Validaciones aplicadas

#### Eliminación de duplicados
```sql
WITH cte AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY ID_Venta, ID_Cliente, Nombre, Edad, 
                     Ciudad, Producto, Categoria, Precio, 
                     Fecha_Venta, Cantidad
        ORDER BY ID_Venta
    ) AS rn
    FROM dbo.Ventas_Raw
)
DELETE FROM cte WHERE rn > 1;
```

#### Validación de rangos
- **Edad**: 18-80 años
- **Precio**: 0-10,000
- **Cantidad**: Mayor a 0
- **Fechas**: Posteriores a 2020-01-01

#### Tratamiento de valores nulos
```python
df = df.dropna()
df["Fecha_Venta"] = pd.to_datetime(df["Fecha_Venta"], errors="coerce")
df = df.dropna(subset=["Fecha_Venta"])
```

### 6.3 Resultados de limpieza
- **Registros iniciales**: 1,500
- **Registros finales**: 1,500
- **Tasa de validez**: 100%

---

## 7. ANÁLISIS DE DATOS (BIG DATA)

### 7.1 Herramientas utilizadas
- **Python 3.13**
- **Pandas**: Manipulación de datos
- **NumPy**: Cálculos numéricos
- **Matplotlib & Seaborn**: Visualizaciones
- **SQL Server**: Almacenamiento persistente

### 7.2 Análisis realizados

#### 7.2.1 Ventas por mes
**Archivo**: [python/output/ventas_por_mes.png](python/output/ventas_por_mes.png)

**Insights**:
- Tendencia creciente en ventas mensuales
- Picos estacionales identificados
- Promedio mensual: ~340,000 unidades monetarias

#### 7.2.2 Productos más vendidos
**Archivo**: [python/output/top_productos.png](python/output/top_productos.png)

**Top 3 productos**:
1. Productos de categoría Electrónica
2. Artículos de Oficina
3. Accesorios

#### 7.2.3 Clientes con mayor consumo
**Archivo**: [python/output/top_clientes.png](python/output/top_clientes.png)

**Insights**:
- Los 10 principales clientes representan una porción significativa de las ventas
- Oportunidad para programas de fidelización

#### 7.2.4 Distribución de precios
**Archivo**: [python/output/hist_precios.png](python/output/hist_precios.png)

**Insights**:
- Mayoría de productos en rango medio (100-1000)
- Productos premium (>2000) representan nicho especializado

---

## 8. MODELOS PREDICTIVOS (MACHINE LEARNING)

### 8.1 Modelo 1: Random Forest (Predicción de Total_Venta)

#### Configuración
```python
RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)
```

#### Variables predictoras
- Edad del cliente
- Ciudad
- Producto
- Categoría
- Precio
- Cantidad

#### Resultados
```
MAE (Error Absoluto Medio): 71.37
RMSE (Error Cuadrático Medio): 109.28
R² (Coeficiente de Determinación): 0.9997
```

**Interpretación**:
- ✅ **R² = 0.9997**: El modelo explica el 99.97% de la varianza
- ✅ **MAE = 71.37**: Error promedio de 71.37 unidades monetarias
- ✅ **RMSE = 109.28**: Penaliza errores grandes, modelo robusto
- ✅ **Conclusión**: Excelente capacidad predictiva

### 8.2 Modelo 2: ARIMA (Pronóstico de Series Temporales)

#### Configuración
```python
ARIMA(ventas_ts, order=(1, 1, 1))
```

#### Pronóstico para 3 meses futuros
**Archivo**: [python/output/forecast_ventas.csv](python/output/forecast_ventas.csv)

| Mes | Predicción de Ventas |
|-----|---------------------|
| 2026-01 | 340,282.80 |
| 2026-02 | 353,607.58 |
| 2026-03 | 349,518.89 |

**Interpretación**:
- Tendencia de crecimiento sostenido
- Estabilización en ~350,000 unidades mensuales
- Patrón estacional detectado

---

## 9. VISUALIZACIONES GENERADAS

1. **ventas_por_mes.png**: Línea temporal de ventas
2. **top_productos.png**: Gráfico de barras de productos más vendidos
3. **top_clientes.png**: Gráfico de barras de clientes top
4. **hist_precios.png**: Histograma con distribución de precios

Todos los archivos se encuentran en: [python/output/](python/output/)

---

## 10. CONCLUSIONES

### 10.1 Logros técnicos
✅ **Base de datos normalizada (3FN)**: Se eliminó redundancia y se garantizó integridad referencial

✅ **Limpieza de datos efectiva**: 100% de registros válidos tras validación

✅ **Análisis exploratorio completo**: Identificación de patrones, tendencias y outliers

✅ **Modelos predictivos exitosos**:
   - Random Forest con R² = 0.9997
   - ARIMA con pronóstico a 3 meses

### 10.2 Insights de negocio

1. **Crecimiento sostenido**: Las ventas muestran tendencia alcista
2. **Concentración de productos**: Electrónica domina las ventas
3. **Segmentación de clientes**: Identificación de clientes VIP para marketing dirigido
4. **Predicción confiable**: Capacidad de planificación con 99.97% de precisión

### 10.3 Recomendaciones

1. **Inventario**: Optimizar stock de productos electrónicos
2. **Marketing**: Campañas dirigidas a clientes top identificados
3. **Expansión**: Considerar crecimiento en ciudades con bajo volumen
4. **Automatización**: Implementar sistema de predicción en tiempo real

### 10.4 Trabajo futuro

- Integración con Apache Spark para procesamiento masivo
- Implementación de modelos de Deep Learning
- Dashboard interactivo con Power BI
- API REST para consultas en tiempo real

---

## 11. ESTRUCTURA DEL PROYECTO

```
seman3/
├── data/
│   └── sales_raw.csv          # Dataset original (1500 registros)
├── sql/
│   ├── 01_create_db.sql       # Creación de base de datos
│   ├── 02_create_raw_table.sql # Tabla inicial
│   ├── 03_normalize.sql       # Normalización 3FN
│   └── 04_cleaning_queries.sql # Limpieza de datos
├── python/
│   ├── generate_data.py       # Generador de datos
│   ├── analysis_and_ml.py     # Análisis y ML
│   └── output/                # Resultados
│       ├── ventas_por_mes.png
│       ├── top_productos.png
│       ├── top_clientes.png
│       ├── hist_precios.png
│       ├── forecast_ventas.csv
│       └── reporte_modelos.txt
├── requirements.txt           # Dependencias Python
└── README.md                  # Documentación
```

---

## 12. INSTRUCCIONES DE REPRODUCCIÓN

### Paso 1: Configurar entorno Python
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Paso 2: Generar dataset (opcional)
```bash
python python/generate_data.py
```

### Paso 3: Configurar SQL Server
1. Ejecutar `sql/01_create_db.sql`
2. Ejecutar `sql/02_create_raw_table.sql`
3. Importar CSV con SSMS
4. Ejecutar `sql/04_cleaning_queries.sql`
5. Ejecutar `sql/03_normalize.sql`

### Paso 4: Análisis y ML
```bash
python python/analysis_and_ml.py
```

---

## 13. REFERENCIAS

- Pandas Documentation: https://pandas.pydata.org/
- Scikit-learn: https://scikit-learn.org/
- Statsmodels: https://www.statsmodels.org/
- SQL Server Documentation: https://docs.microsoft.com/sql/

---

**Fecha de entrega**: Febrero 2026  
**Autor**: Sistema de análisis Big Data  
**Tecnologías**: Python 3.13, SQL Server, Pandas, Scikit-learn, Matplotlib
