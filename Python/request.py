import requests

url = "http://127.0.0.1:5000/api/submit"

data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "species": "Human"
}

response = requests.post(url, json=data)

if response.status_code == 201:
    print("Conexion exitosa:", response.json())
else:
    print("Error en la solicitud:", response.status_code, response.text)
