import os
import warnings
from datetime import datetime

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "data", "sales_raw.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1) Carga
print("Cargando datos...")
df = pd.read_csv(DATA_PATH)

# 2) Limpieza básica
print("Limpieza y validación...")

# Duplicados
before = len(df)
df = df.drop_duplicates()

# Nulos
df = df.dropna()

# Tipos
df["Fecha_Venta"] = pd.to_datetime(df["Fecha_Venta"], errors="coerce")
df = df.dropna(subset=["Fecha_Venta"])

# Validación de rangos
mask = (
    (df["Edad"] >= 18) & (df["Edad"] <= 80) &
    (df["Precio"] > 0) & (df["Precio"] <= 10000) &
    (df["Cantidad"] > 0)
)
df = df.loc[mask].copy()

print(f"Registros iniciales: {before} | Finales: {len(df)}")

# 3) Enriquecimiento
df["Total_Venta"] = df["Precio"] * df["Cantidad"]
df["Mes"] = df["Fecha_Venta"].dt.to_period("M").dt.to_timestamp()

# 4) Análisis y visualizaciones
print("Generando gráficos...")

# Ventas por mes
ventas_mes = df.groupby("Mes")["Total_Venta"].sum().reset_index()
plt.figure(figsize=(10, 5))
sns.lineplot(data=ventas_mes, x="Mes", y="Total_Venta", marker="o")
plt.title("Ventas por mes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "ventas_por_mes.png"))
plt.close()

# Productos más vendidos
productos = df.groupby("Producto")["Cantidad"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 5))
productos.plot(kind="bar")
plt.title("Top 10 Productos más vendidos")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_productos.png"))
plt.close()

# Clientes con mayor consumo
clientes = df.groupby("ID_Cliente")["Total_Venta"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 5))
clientes.plot(kind="bar")
plt.title("Top 10 Clientes por consumo")
plt.ylabel("Total de venta")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_clientes.png"))
plt.close()

# Histograma de precios
plt.figure(figsize=(8, 5))
sns.histplot(df["Precio"], bins=30, kde=True)
plt.title("Distribución de precios")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "hist_precios.png"))
plt.close()

# 5) Modelos predictivos
print("Entrenando modelos predictivos...")

sklearn_available = True
try:
    import sklearn  # noqa: F401
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.compose import ColumnTransformer
    from sklearn.pipeline import Pipeline
except Exception:
    sklearn_available = False


def simple_train_test_split(X, y, test_size=0.2, random_state=42):
    rng = np.random.default_rng(random_state)
    indices = np.arange(len(X))
    rng.shuffle(indices)
    test_count = int(len(X) * test_size)
    test_idx = indices[:test_count]
    train_idx = indices[test_count:]
    X_train = X.iloc[train_idx]
    X_test = X.iloc[test_idx]
    y_train = y.iloc[train_idx]
    y_test = y.iloc[test_idx]
    return X_train, X_test, y_train, y_test


def mae_fn(y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))


def rmse_fn(y_true, y_pred):
    return np.sqrt(np.mean((y_true - y_pred) ** 2))


def r2_fn(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

# 5.1 Regresión para predecir Total_Venta por registro
features = ["Edad", "Ciudad", "Producto", "Categoria", "Precio", "Cantidad"]
X = df[features]
y = df["Total_Venta"]

X_train, X_test, y_train, y_test = simple_train_test_split(
    X, y, test_size=0.2, random_state=42
)

if sklearn_available:
    categorical = ["Ciudad", "Producto", "Categoria"]
    numeric = ["Edad", "Precio", "Cantidad"]

    preprocess = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
            ("num", "passthrough", numeric)
        ]
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    )

    pipeline = Pipeline(steps=[
        ("prep", preprocess),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
else:
    # Fallback: regresión lineal con statsmodels
    train_df = X_train.copy()
    train_df["Total_Venta"] = y_train.values
    test_df = X_test.copy()
    test_df["Total_Venta"] = y_test.values

    formula = "Total_Venta ~ Edad + Precio + Cantidad + C(Ciudad) + C(Producto) + C(Categoria)"
    lin_model = smf.ols(formula=formula, data=train_df).fit()
    preds = lin_model.predict(test_df)

mae = mae_fn(y_test.values, preds)
rmse = rmse_fn(y_test.values, preds)
r2 = r2_fn(y_test.values, preds)

# 5.2 Serie temporal (ARIMA básico) para ventas mensuales
ventas_ts = ventas_mes.set_index("Mes")["Total_Venta"]

# Modelo ARIMA simple
arima_model = sm.tsa.ARIMA(ventas_ts, order=(1, 1, 1))
arima_res = arima_model.fit()

forecast_steps = 3
forecast = arima_res.forecast(steps=forecast_steps)

# Guardar forecast
forecast_df = pd.DataFrame({
    "Mes": pd.date_range(
        start=ventas_ts.index.max() + pd.offsets.MonthBegin(1),
        periods=forecast_steps,
        freq="MS"
    ),
    "Prediccion_Ventas": forecast.values
})

forecast_df.to_csv(os.path.join(OUTPUT_DIR, "forecast_ventas.csv"), index=False)

# 6) Reporte
report_path = os.path.join(OUTPUT_DIR, "reporte_modelos.txt")
with open(report_path, "w", encoding="utf-8") as f:
    f.write("RESULTADOS MODELOS\n")
    f.write(f"MAE: {mae:.2f}\n")
    f.write(f"RMSE: {rmse:.2f}\n")
    f.write(f"R2: {r2:.4f}\n")
    f.write(f"Modelo: {'RandomForest (sklearn)' if sklearn_available else 'Regresión lineal (statsmodels)'}\n")
    f.write("\nPronóstico ARIMA (3 meses):\n")
    for _, row in forecast_df.iterrows():
        f.write(f"{row['Mes'].strftime('%Y-%m')}: {row['Prediccion_Ventas']:.2f}\n")

print("Análisis finalizado. Revisa python/output/")
