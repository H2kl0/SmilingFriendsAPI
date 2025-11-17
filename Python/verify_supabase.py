# hola chavales espero q tenga buen dia
import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("PROBANDO CONEXIÓN A SUPABASE")
print("="*60)

# Esperar un momento para que el servidor esté listo
time.sleep(2)

try:
    # 1. Probar endpoint raíz
    print("\n1. Probando endpoint raíz (/)...")
    response = requests.get(f"{BASE_URL}/")
    print(f"   ✓ Status: {response.status_code}")
    print(f"   ✓ Response: {json.dumps(response.json(), indent=6)}")
    
    # 2. Obtener todos los personajes desde Supabase
    print("\n2. Obteniendo personajes desde Supabase...")
    response = requests.get(f"{BASE_URL}/api/character")
    print(f"   ✓ Status: {response.status_code}")
    data = response.json()
    print(f"   ✓ Total de personajes: {data['info']['count']}")
    print(f"   ✓ Personajes:")
    for char in data['results']: 
        print(f"      - ID {char.get('id')}: {char.get('name')} ({char.get('species')})")
    
    print("\n" + "="*60)
    print("¡CONEXIÓN A SUPABASE EXITOSA! ✓")
    print("="*60)
    
except requests.exceptions.ConnectionError:
    print("\n Error: No se puede conectar al servidor.")
    print("   Asegúrate de que test_api.py esté corriendo.")
except Exception as e:
    print(f"\n  Error: {e}")
    print(f"   Detalles: {type(e).__name__}")
