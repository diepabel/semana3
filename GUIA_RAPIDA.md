# GUÍA RÁPIDA DE EJECUCIÓN

## Resumen ejecutivo
Este proyecto implementa un sistema completo de análisis Big Data con:
- ✅ 1,500 registros de ventas
- ✅ Base de datos normalizada (3FN) en SQL Server
- ✅ Análisis exploratorio con visualizaciones
- ✅ Modelos predictivos (Random Forest + ARIMA)
- ✅ R² = 0.9997 (precisión del 99.97%)

---

## ⚡ Inicio rápido (5 pasos)

### 1️⃣ Verificar el dataset
El archivo ya está generado en:
```
data/sales_raw.csv (1,500 registros)
```

### 2️⃣ Configurar SQL Server
Ejecutar estos scripts **en orden** usando SSMS:

```sql
-- Paso 1: Crear base de datos
📄 sql/01_create_db.sql

-- Paso 2: Crear tabla raw
📄 sql/02_create_raw_table.sql

-- Paso 3: Importar CSV
En SSMS: Clic derecho en base de datos → Tasks → Import Data
Seleccionar: data/sales_raw.csv → tabla dbo.Ventas_Raw

-- Paso 4: Limpiar datos
📄 sql/04_cleaning_queries.sql

-- Paso 5: Normalizar (3FN)
📄 sql/03_normalize.sql
```

### 3️⃣ Ejecutar análisis SQL (opcional)
```sql
📄 sql/05_analysis_queries.sql
```
Contiene 10 consultas de análisis listas para usar.

### 4️⃣ Ver resultados Python
Ya generados en:
```
python/output/
├── ventas_por_mes.png       (Tendencias)
├── top_productos.png         (Productos top)
├── top_clientes.png          (Clientes VIP)
├── hist_precios.png          (Distribución)
├── forecast_ventas.csv       (Predicción 3 meses)
└── reporte_modelos.txt       (Métricas ML)
```

### 5️⃣ Leer documentación completa
```
📄 INFORME_COMPLETO.md (Documento de entrega)
```

---

## 📊 Resultados principales

### Modelo Random Forest
```
MAE:  71.37  (error promedio)
RMSE: 109.28 (error cuadrático)
R²:   0.9997 (99.97% de precisión)
```

### Pronóstico ARIMA (próximos 3 meses)
```
2026-01: $340,282.80
2026-02: $353,607.58
2026-03: $349,518.89
```

---

## 📁 Estructura del proyecto

```
seman3/
│
├── 📄 INFORME_COMPLETO.md      ← DOCUMENTO PRINCIPAL
├── 📄 README.md                 ← Guía técnica
├── 📄 GUIA_RAPIDA.md           ← Este archivo
├── 📄 requirements.txt          ← Dependencias
│
├── 📁 data/
│   └── sales_raw.csv           ← Dataset (1500 registros)
│
├── 📁 sql/
│   ├── 01_create_db.sql        ← Crear base de datos
│   ├── 02_create_raw_table.sql ← Tabla inicial
│   ├── 03_normalize.sql        ← Normalización 3FN
│   ├── 04_cleaning_queries.sql ← Limpieza de datos
│   └── 05_analysis_queries.sql ← Consultas de análisis
│
└── 📁 python/
    ├── generate_data.py        ← Generador de datos
    ├── analysis_and_ml.py      ← Análisis y ML
    ├── verify_project.py       ← Verificador
    └── 📁 output/
        ├── ventas_por_mes.png
        ├── top_productos.png
        ├── top_clientes.png
        ├── hist_precios.png
        ├── forecast_ventas.csv
        └── reporte_modelos.txt
```

---

## ✅ Checklist de entregables

- [x] Dataset con +1000 registros
- [x] Scripts SQL de creación y normalización
- [x] Base de datos normalizada (3FN)
- [x] Scripts de limpieza y validación
- [x] Análisis exploratorio con Python
- [x] Visualizaciones (4 gráficos)
- [x] Modelo Random Forest (R² = 0.9997)
- [x] Modelo ARIMA para predicción
- [x] Documentación completa
- [x] Conclusiones y recomendaciones

---

## 🎯 Criterios de evaluación cumplidos

| Criterio | Estado | Evidencia |
|----------|--------|-----------|
| +1000 registros | ✅ | 1,500 registros en CSV |
| Almacenamiento SQL Server | ✅ | 5 scripts SQL |
| Normalización 3FN | ✅ | sql/03_normalize.sql |
| Limpieza de datos | ✅ | sql/04_cleaning_queries.sql |
| Análisis Big Data | ✅ | Python con Pandas/NumPy |
| Visualizaciones | ✅ | 4 gráficos PNG |
| Predicción ML | ✅ | Random Forest + ARIMA |
| Documentación | ✅ | INFORME_COMPLETO.md |

---

## 🔧 Reproducir desde cero (opcional)

Si necesitas regenerar todo:

```powershell
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Generar nuevo dataset
python python/generate_data.py

# 3. Ejecutar análisis
python python/analysis_and_ml.py

# 4. Verificar proyecto
python python/verify_project.py
```

---

## 📞 Soporte

Para dudas:
1. Revisa [INFORME_COMPLETO.md](INFORME_COMPLETO.md)
2. Revisa [README.md](README.md)
3. Revisa comentarios en los scripts

---

## 🎓 Conclusión

**Sistema completo de análisis Big Data implementado exitosamente:**
- Base de datos normalizada y funcional
- Análisis exploratorio con insights de negocio
- Modelos predictivos con 99.97% de precisión
- Documentación profesional lista para entrega

**Todo está listo para presentar** ✅
