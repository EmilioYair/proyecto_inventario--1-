
import sys
import os
from datetime import date

# Añadir el directorio actual al path para poder importar 'app'
sys.path.append(os.getcwd())

from app.services.transacciones_api_productos import create_product

for i in range(1, 16):
    test_data = {
        "name": f"Producto de Prueba {i}",
        "quantity": 10 + i,
        "ingreso_date": date.today().isoformat(),
        "min_stock": 5,
        "max_stock": 200
    }
    try:
        create_product(test_data)
        print(f"Producto {i} creado.")
    except Exception as e:
        print(f"Error al crear producto {i}: {e}")
