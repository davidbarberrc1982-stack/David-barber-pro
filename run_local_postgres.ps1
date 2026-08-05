Write-Host "Levantando Postgres con docker compose..."
docker compose up -d

Write-Host "Esperando 5 segundos para que Postgres arranque..."
Start-Sleep -s 5

$env:DATABASE_URL = "postgresql://barber:barberpass@localhost:5432/barberdb"
$env:SECRET_KEY = "secret_local"

Write-Host "Instalando dependencias (usa un virtualenv recomendado)..."
pip install -r requirements.txt

Write-Host "Creando tablas..."
python -c "from base_datos import crear_tablas; crear_tablas(); print('Tablas creadas')"

Write-Host "Iniciando la app (control-C para detener)..."
python app.py
