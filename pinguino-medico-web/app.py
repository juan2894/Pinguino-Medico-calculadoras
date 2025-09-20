# Importamos Flask y otras herramientas necesarias
from flask import Flask, request, jsonify
from flask_cors import CORS # Para permitir la comunicación entre el frontend y el backend

# Creamos la aplicación del servidor
app = Flask(__name__)
CORS(app) # Habilitamos CORS para toda la app

# --- Definimos el "endpoint" para la calculadora de IMC ---
# @app.route define la URL. '/api/imc' es la dirección que llamaremos.
# methods=['POST'] significa que esta URL solo acepta peticiones de tipo POST (para enviar datos).
@app.route('/api/imc', methods=['POST'])
def calcular_imc():
    # 1. Obtenemos los datos que el JavaScript nos envió.
    # Se esperan en formato JSON, un estándar de comunicación web.
    data = request.get_json()

    # 2. Validamos que los datos necesarios (peso y altura) estén presentes.
    if 'peso' not in data or 'altura' not in data:
        # Si faltan datos, devolvemos un error.
        return jsonify({'error': 'Faltan datos de peso o altura'}), 400

    try:
        # 3. Extraemos y convertimos los datos a números.
        peso = float(data['peso'])
        altura_cm = float(data['altura'])

        if peso <= 0 or altura_cm <= 0:
            raise ValueError("Los valores deben ser positivos.")

        # 4. Realizamos exactamente el mismo cálculo que antes.
        altura_m = altura_cm / 100
        imc = peso / (altura_m ** 2)

        # 5. Interpretamos el resultado.
        if imc < 18.5:
            clasificacion = 'Bajo peso'
        elif 18.5 <= imc <= 24.9:
            clasificacion = 'Peso normal'
        elif 25 <= imc <= 29.9:
            clasificacion = 'Sobrepeso'
        else:
            clasificacion = 'Obesidad'

        # 6. Preparamos la respuesta que enviaremos de vuelta a JavaScript.
        resultado = {
            'imc': round(imc, 2),
            'clasificacion': clasificacion
        }

        # Devolvemos el resultado en formato JSON.
        return jsonify(resultado)

    except (ValueError, TypeError):
        # Si los datos no son números válidos, devolvemos otro error.
        return jsonify({'error': 'Datos inválidos. El peso y la altura deben ser números.'}), 400

# Esta línea permite ejecutar el servidor directamente desde la terminal con "python app.py"
if __name__ == '__main__':
    app.run(debug=True) # debug=True es útil durante el desarrollo.
