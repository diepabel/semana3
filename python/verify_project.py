import os
import sys
import pandas as pd

# Paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

def main():
    print("\n" + "="*60)
    print("RESUMEN DE RESULTADOS DEL PROYECTO")
    print("="*60 + "\n")

    # 1. Dataset
    data_path = os.path.join(BASE_DIR, "data", "sales_raw.csv")
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        print(f"✅ Dataset generado: {len(df)} registros")
        print(f"   Ubicación: data/sales_raw.csv")
    else:
        print("❌ Dataset no encontrado")
        return

    # 2. Archivos SQL
    sql_files = [
        "sql/01_create_db.sql",
        "sql/02_create_raw_table.sql",
        "sql/03_normalize.sql",
        "sql/04_cleaning_queries.sql",
        "sql/05_analysis_queries.sql"
    ]
    
    print("\n📁 Scripts SQL generados:")
    for sql_file in sql_files:
        full_path = os.path.join(BASE_DIR, sql_file)
        if os.path.exists(full_path):
            print(f"   ✅ {sql_file}")
        else:
            print(f"   ❌ {sql_file}")

    # 3. Visualizaciones
    print("\n📊 Visualizaciones generadas:")
    viz_files = [
        "ventas_por_mes.png",
        "top_productos.png",
        "top_clientes.png",
        "hist_precios.png"
    ]
    
    for viz_file in viz_files:
        full_path = os.path.join(OUTPUT_DIR, viz_file)
        if os.path.exists(full_path):
            print(f"   ✅ python/output/{viz_file}")
        else:
            print(f"   ❌ python/output/{viz_file}")

    # 4. Resultados ML
    print("\n🤖 Modelos de Machine Learning:")
    
    report_path = os.path.join(OUTPUT_DIR, "reporte_modelos.txt")
    if os.path.exists(report_path):
        print(f"   ✅ python/output/reporte_modelos.txt")
        with open(report_path, "r", encoding="utf-8") as f:
            print("\n" + f.read())
    else:
        print("   ❌ Reporte de modelos no encontrado")

    forecast_path = os.path.join(OUTPUT_DIR, "forecast_ventas.csv")
    if os.path.exists(forecast_path):
        print("   ✅ python/output/forecast_ventas.csv")
        forecast = pd.read_csv(forecast_path)
        print("\n   Pronóstico ARIMA:")
        for _, row in forecast.iterrows():
            print(f"      {row['Mes']}: {row['Prediccion_Ventas']:,.2f}")
    else:
        print("   ❌ Pronóstico no encontrado")

    # 5. Documentación
    print("\n📄 Documentación:")
    docs = [
        "README.md",
        "INFORME_COMPLETO.md"
    ]
    
    for doc in docs:
        full_path = os.path.join(BASE_DIR, doc)
        if os.path.exists(full_path):
            print(f"   ✅ {doc}")
        else:
            print(f"   ❌ {doc}")

    print("\n" + "="*60)
    print("PROYECTO COMPLETADO")
    print("="*60)
    print("\n📌 Próximos pasos:")
    print("   1. Ejecutar scripts SQL en SQL Server Management Studio")
    print("   2. Importar data/sales_raw.csv a tabla Ventas_Raw")
    print("   3. Revisar visualizaciones en python/output/")
    print("   4. Leer INFORME_COMPLETO.md para documentación detallada")
    print()

if __name__ == "__main__":
    main()
