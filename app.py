from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import mlflow.sklearn
import os

app = Flask(__name__)

# Cargar el modelo desde el registro de MLflow o desde una ruta local
# Para este ejemplo simple, asumiremos que el modelo se descarga en el contenedor
MODEL_PATH = "mlruns/0/latest/artifacts/iris_model"

def load_model():
    # Intenta cargar el modelo si existe
    try:
        if os.path.exists(MODEL_PATH):
            return mlflow.sklearn.load_model(MODEL_PATH)
        else:
            print(f"Modelo no encontrado en {MODEL_PATH}")
            return None
    except Exception as e:
        print(f"Error al cargar el modelo: {e}")
        return None

model = load_model()

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Modelo no cargado"}), 500
    
    data = request.get_json()
    
    # Suponiendo que los datos llegan en formato JSON como:
    # {"features": [[5.1, 3.5, 1.4, 0.2]]}
    
    try:
        features = np.array(data['features'])
        prediction = model.predict(features)
        
        # Mapear las predicciones a nombres de clases
        target_names = ['setosa', 'versicolor', 'virginica']
        prediction_names = [target_names[p] for p in prediction]
        
        return jsonify({"prediction": prediction_names})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
