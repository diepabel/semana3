import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_ROWS = 1500

cities = [
    "Lima", "Arequipa", "Cusco", "Trujillo", "Piura", "Chiclayo", "Iquitos", "Tacna",
    "Huancayo", "Puno", "Ayacucho", "Ica", "Chimbote", "Tarapoto"
]

products = [
    ("Laptop", "Electrónica"),
    ("Mouse", "Electrónica"),
    ("Teclado", "Electrónica"),
    ("Monitor", "Electrónica"),
    ("Impresora", "Electrónica"),
    ("Silla", "Oficina"),
    ("Escritorio", "Oficina"),
    ("Cuaderno", "Papelería"),
    ("Lapicero", "Papelería"),
    ("Mochila", "Accesorios"),
    ("Audífonos", "Electrónica"),
    ("USB", "Electrónica"),
    ("Router", "Electrónica"),
    ("Cámara", "Electrónica"),
]

first_names = [
    "Ana", "Luis", "Carlos", "María", "Sofía", "Diego", "Valeria", "Jorge", "Lucía",
    "Andrés", "Paola", "Miguel", "Rosa", "Fernando", "Elena", "José", "Daniela", "Pedro"
]

last_names = [
    "García", "Pérez", "Rodríguez", "Sánchez", "Torres", "Flores", "Vargas", "Ramírez",
    "Rojas", "Castillo", "Mendoza", "Gómez", "Navarro", "Ortega"
]

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)


def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))


def random_name():
    return f"{random.choice(first_names)} {random.choice(last_names)}"


rows = []
for i in range(1, NUM_ROWS + 1):
    client_id = random.randint(1, 400)
    name = random_name()
    age = random.randint(18, 70)
    city = random.choice(cities)
    product, category = random.choice(products)
    price = round(random.uniform(15, 3500), 2)
    sale_date = random_date(start_date, end_date).strftime("%Y-%m-%d")
    quantity = random.randint(1, 8)

    rows.append([
        i, client_id, name, age, city, product, category, price, sale_date, quantity
    ])

output_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "data", "sales_raw.csv")
)

with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "ID_Venta", "ID_Cliente", "Nombre", "Edad", "Ciudad", "Producto",
        "Categoria", "Precio", "Fecha_Venta", "Cantidad"
    ])
    writer.writerows(rows)

print(f"Archivo generado: {output_path}", len(rows))
