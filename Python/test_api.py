from flask import Flask, request, jsonify
from supabase import create_client
from dotenv import load_dotenv
import os

# Cargar el archivo .env
load_dotenv()

app = Flask(__name__)

# Conectar con Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Crear la conexion
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Obtener todos los personajes
@app.route('/api/character', methods=['GET'])
def get_all_characters():
    # Hacer consulta a Supabase
    response = supabase.table('characters').select('*').execute()
    
    # Preparar respuesta
    result = {
        "info": {
            "count": len(response.data),
            "pages": 1
        },
        "results": response.data
    }
    
    return jsonify(result)

# Obtener personaje por ID
@app.route('/api/character/<int:character_id>', methods=['GET'])
def get_character(character_id):
    # Buscar el personaje en Supabase
    response = supabase.table('characters').select('*').eq('id', character_id).execute()
    
    # Ver si encontro algo
    if response.data and len(response.data) > 0:
        return jsonify(response.data[0])
    else:
        return jsonify({"error": "Character not found"}), 404

# Buscar personajes por nombre
@app.route('/api/character/search', methods=['GET'])
def search_character():
    # Obtener el parametro name de la URL
    name = request.args.get('name', '')
    
    # Verificar que haya un nombre
    if not name:
        return jsonify({"error": "Name parameter required"}), 400
    
    # Buscar en Supabase
    response = supabase.table('characters').select('*').ilike('name', f'%{name}%').execute()
    
    # Ver si encontro resultados
    if response.data:
        result = {
            "info": {"count": len(response.data)},
            "results": response.data
        }
        return jsonify(result)
    else:
        return jsonify({"error": "No characters found"}), 404

# Crear un nuevo personaje
@app.route('/api/submit', methods=['POST'])
def submit_character():
    # Obtener los datos del request
    data = request.get_json()

    # Verificar que tenga nombre y email
    if data and 'name' in data and 'email' in data:
        # Crear el nuevo personaje
        new_character = {
            "name": data['name'],
            "email": data['email'],
            "species": data.get('species', 'Unknown')
        }
        
        # Insertar en Supabase
        response = supabase.table('characters').insert(new_character).execute()
        
        # Verificar que se creo
        if response.data:
            print("Nuevo personaje creado:", response.data[0])
            result = {
                "message": "Character created successfully",
                "character": response.data[0]
            }
            return jsonify(result), 201
        else:
            return jsonify({"error": "Failed to create character"}), 500
    else:
        return jsonify({"error": "Invalid request data. Required: name, email"}), 400

# Pagina principal con info de la API
@app.route('/', methods=['GET'])
def home():
    info = {
        "message": "Smiling Friends API",
        "version": "1.0",
        "endpoints": {
            "characters": "/api/character",
            "character_by_id": "/api/character/{id}",
            "search": "/api/character/search?name={name}",
            "submit": "/api/submit"
        }
    }
    return jsonify(info)

# Ejecutar la aplicacion
if __name__ == '__main__':
    # Para desarrollo local
    app.run(debug=True, host='0.0.0.0', port=5000)
