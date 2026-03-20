# MLOps Iris Project 🌸🚀

Este repositorio contiene un flujo completo de **MLOps** para la clasificación del dataset Iris, inspirado en las mejores prácticas de la industria y la arquitectura presentada por Ferneutron.

## 🏗️ Arquitectura del Proyecto

El proyecto implementa los siguientes componentes:

1.  **Entrenamiento y Tracking**: Uso de `MLflow` para el registro de experimentos, parámetros, métricas y modelos.
2.  **Pipelines de CI/CD**: Automatización con `GitHub Actions` para entrenamiento continuo y construcción de imágenes Docker.
3.  **Despliegue de Inferencia**: Aplicación Flask para servir predicciones en tiempo real.
4.  **Containerización**: `Dockerfile` para empaquetar la aplicación y asegurar la reproducibilidad.
5.  **Control de Versiones de Datos**: Configuración base para `DVC` (Data Version Control).

## 📁 Estructura del Repositorio

- `iris_train.py`: Script principal de entrenamiento con integración de MLflow.
- `app.py`: Aplicación Flask para servir inferencias del modelo entrenado.
- `Dockerfile`: Definición de la imagen del contenedor para el servicio de inferencia.
- `requirements.txt`: Dependencias del proyecto.
- `.github/workflows/mlops-pipeline.yml`: Pipeline de CI/CD automatizado.
- `mlruns/`: Directorio generado por MLflow para almacenar los experimentos (ignorado por git en producción, pero útil para local).

## 🚀 Cómo empezar

### Prerrequisitos

- Python 3.9+
- Docker (opcional, para despliegue)
- MLflow (`pip install mlflow`)

### Ejecución Local

1.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Entrenar el modelo**:
    ```bash
    python iris_train.py
    ```
    Esto creará un experimento en MLflow y guardará el modelo en el directorio `mlruns/`.

3.  **Visualizar experimentos**:
    ```bash
    mlflow ui
    ```
    Accede a `http://localhost:5000` para ver el tracking de tus modelos.

4.  **Ejecutar la API de Inferencia**:
    ```bash
    python app.py
    ```

5.  **Probar la API**:
    ```bash
    curl -X POST http://localhost:5000/predict \
         -H "Content-Type: application/json" \
         -d '{"features": [[5.1, 3.5, 1.4, 0.2]]}'
    ```

## 🤖 CI/CD con GitHub Actions

Cada vez que hagas un `push` a la rama `main`, se activará un workflow que:
1.  Configura el entorno de Python.
2.  Instala las dependencias.
3.  Ejecuta el script de entrenamiento para validar que el código funciona.
4.  Construye una imagen Docker lista para producción.

## 🛠️ Próximos Pasos (Roadmap)

- [ ] Integrar **DVC** con un backend S3/GCS para versionar el dataset Iris.
- [ ] Configurar el despliegue automático en **Google Cloud Run** o **AWS Lambda**.
- [ ] Implementar monitoreo de deriva de datos (Data Drift) con **Evidently AI**.
- [ ] Añadir pruebas unitarias y de integración para el modelo y la API.

---
Proyecto desarrollado como parte de una implementación de MLOps automatizada.
