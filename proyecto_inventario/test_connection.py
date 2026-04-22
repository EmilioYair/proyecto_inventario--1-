import os
from dotenv import load_dotenv
from supabase import create_client

# Cargar variables de entorno
load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print(f"Intentando conectar a: {url}")

try:
    supabase = create_client(url, key)
    # Intentar una consulta simple
    res = supabase.table("products").select("*", count="exact").limit(1).execute()
    print("¡Conexión exitosa!")
    print(f"Datos recibidos: {res.data}")
except Exception as e:
    print(f"Error de conexión: {e}")
