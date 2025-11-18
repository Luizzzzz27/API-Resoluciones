# ---
# Tu Servidor API con Python y Flask
#
# MODIFICADO para entorno de PRODUCCIÓN (Render/Gunicorn).
# 
# REQUISITOS (instala esto desde tu terminal):
# pip install Flask
# ---

import json
from flask import Flask, jsonify, abort

# 1. Crear la aplicación Flask
# Flask es el nombre de la clase, app es la instancia que Gunicorn usará
app = Flask(__name__)

# 2. Cargar tu base de datos (el db.json) en la memoria
#    Esto se hace UNA SOLA VEZ cuando el servidor se inicia.
#    Render/Gunicorn solo necesita la instancia 'app' con los datos cargados.
try:
    with open('db.json', 'r', encoding='utf-8') as f:
        datos_vehiculos = json.load(f)
    print(f"Éxito: Se cargaron {len(datos_vehiculos)} vehículos desde db.json")
except FileNotFoundError:
    print("ERROR: No se encontró el archivo 'db.json'.")
    print("Asegúrate de que 'db.json' esté en la misma carpeta que 'api.py'.")
    datos_vehiculos = {}
except json.JSONDecodeError:
    print("ERROR: El archivo 'db.json' está dañado o mal formateado.")
    datos_vehiculos = {}


# 3. Definir la "ruta" o "endpoint" de la API
@app.route('/api/vehiculo/<string:placa>', methods=['GET'])
def get_vehiculo(placa):
    # Normalizamos la placa a mayúsculas por si acaso
    placa_buscada = placa.upper()
    
    # 4. Buscar la placa en los datos cargados
    if placa_buscada in datos_vehiculos:
        # 5. Si se encuentra, devolver los datos como JSON
        # Nota: Los campos no encontrados (como 'empresa' o 'categoria' en el JSON) 
        # se manejarán como campos faltantes o nulos, lo cual es manejado correctamente
        # por el modelo 'VehicleInfoResponse' en tu app de Android.
        return jsonify(datos_vehiculos[placa_buscada])
    else:
        # 6. Si no se encuentra, devolver un error 404 (Not Found)
        return jsonify({"error": "Placa no encontrada", "placa": placa_buscada}), 404

# 7. Iniciar el servidor
# IMPORTANTE: En producción (Render), el servidor Gunicorn se encargará de esto,
# por lo que el bloque __main__ NO se ejecuta. Sin embargo, lo dejamos para 
# pruebas locales (como antes).
if __name__ == '__main__':
    # Usamos host='0.0.0.0' para que el servidor sea visible
    # en tu red local (necesario para el emulador o teléfono).
    app.run(debug=True, host='0.0.0.0', port=5000)