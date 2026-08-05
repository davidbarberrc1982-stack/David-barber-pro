#!/usr/bin/env bash
set -e

echo "Levantando Postgres con docker compose..."
docker compose up -d

echo "Esperando 5 segundos para que Postgres arranque..."
sleep 5

export DATABASE_URL="postgresql://barber:barberpass@localhost:5432/barberdb"
export SECRET_KEY="secret_local"

echo "Instalando dependencias (virtualenv recomendado)..."
pip install -r requirements.txt

echo "Creando tablas..."
python -c "from base_datos import crear_tablas; crear_tablas(); print('Tablas creadas')"

echo "Iniciando la app (Flask + gunicorn recomendado en producción)..."
python app.py
