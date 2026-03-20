FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Exponer el puerto para Flask
EXPOSE 5000

# El comando por defecto ejecutará la aplicación de inferencia
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
