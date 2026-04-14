# backend.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  # Permite peticiones desde el frontend (por ejemplo, desde localhost:5500)

# Carpeta donde están las imágenes
IMAGENES_DIR = os.path.join(os.getcwd(), 'imagenes')

# Diccionario de respuestas asociadas a imágenes
RESPUESTAS = {
    "sensor": {
        "respuesta": "Aquí está el código de ejemplo para leer sensores en MGDESP.",
        "imagen": "codigo_sensor.png"
    },
    "pwm": {
        "respuesta": "Este es un fragmento de código para generar señal PWM con MGDESP.",
        "imagen": "codigo_pwm.png"
    },
    "conexion": {
        "respuesta": "Para conectar un sensor externo, asegúrate de configurar los pines en MGDESP como se muestra.",
        "imagen": "codigo_conexion.png"
    },
    "default": {
        "respuesta": "Lo siento, no encontré una solución exacta. ¿Puedes reformular tu pregunta?",
        "imagen": "codigo_default.png"
    }
}

@app.route("/chat", methods=["POST"])
def chat():
    datos = request.get_json()
    mensaje = datos.get("mensaje", "").lower()

    for clave, contenido in RESPUESTAS.items():
        if clave in mensaje:
            return jsonify({
                "respuesta": contenido["respuesta"],
                "imagen": f"/imagenes/{contenido['imagen']}"
            })

    # Si no coincide con ninguna clave
    contenido = RESPUESTAS["default"]
    return jsonify({
        "respuesta": contenido["respuesta"],
        "imagen": f"/imagenes/{contenido['imagen']}"
    })

# Ruta para servir imágenes
@app.route("/imagenes/<path:nombre>")
def servir_imagen(nombre):
    return send_from_directory(IMAGENES_DIR, nombre)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
