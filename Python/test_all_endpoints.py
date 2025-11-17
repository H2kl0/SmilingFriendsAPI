import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_endpoint(name, method, url, data=None):
    print(f"\n{'='*60}")
    print(f"Probando: {name}")
    print(f"{'='*60}")
    
    try:
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=data)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response:\n{json.dumps(response.json(), indent=2)}")
        return response
    except Exception as e:
        print(f"Error: {e}")
        return None

# 1. Probar endpoint raíz
test_endpoint(
    "Información de la API",
    "GET",
    f"{BASE_URL}/"
)

# 2. Obtener todos los personajes
test_endpoint(
    "Obtener todos los personajes",
    "GET",
    f"{BASE_URL}/api/character"
)

# 3. Obtener personaje por ID
test_endpoint(
    "Obtener personaje ID=1 (Pim)",
    "GET",
    f"{BASE_URL}/api/character/1"
)

# 4. Buscar personaje por nombre
test_endpoint(
    "Buscar personaje por nombre 'charlie'",
    "GET",
    f"{BASE_URL}/api/character/search?name=charlie"
)

# 5. Crear nuevo personaje
test_endpoint(
    "Crear nuevo personaje (John Doe)",
    "POST",
    f"{BASE_URL}/api/submit",
    {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "species": "Human"
    }
)

# 6. Verificar que el nuevo personaje se agregó
test_endpoint(
    "Verificar personajes después de agregar uno nuevo",
    "GET",
    f"{BASE_URL}/api/character"
)

print(f"\n{'='*60}")
print("Todas las pruebas completadas!")
print(f"{'='*60}")
