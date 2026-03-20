import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import mlflow
import mlflow.sklearn
import os

def train():
    # Cargar datos
    iris = load_iris()
    X = pd.DataFrame(iris.data, columns=iris.feature_names)
    y = iris.target

    # Dividir datos
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Configurar MLflow
    # En un entorno real, esto se conectaría a un servidor remoto
    mlflow.set_experiment("Iris_Classification")

    with mlflow.start_run():
        # Hiperparámetros
        n_estimators = 100
        max_depth = None
        
        # Entrenar modelo
        clf = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        clf.fit(X_train, y_train)

        # Predecir
        y_pred = clf.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)

        # Log de parámetros y métricas
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_metric("accuracy", accuracy)

        # Log del modelo
        mlflow.sklearn.log_model(clf, "iris_model")

        print(f"Modelo entrenado con accuracy: {accuracy}")

if __name__ == "__main__":
    train()
