Despliegue en Render

Pasos rápidos para desplegar esta aplicación en Render (https://render.com):

1. Subir el repositorio a GitHub.
2. Crear un nuevo "Web Service" en Render y conectar tu repo.
   - Elegir "Docker" como método de despliegue (Render detectará el `Dockerfile`).
3. Configurar variables de entorno en Render:
   - `DATABASE_URL`: URL de la base de datos PostgreSQL (Render ofrece un Postgres Add-on o puedes usar otro proveedor). Ejemplo: `postgres://user:pass@host:5432/dbname`
   - `SECRET_KEY`: clave secreta para Flask (reemplaza el valor por defecto en `app.py`).
   - `PORT`: Render proporciona `PORT` automáticamente, no es necesario cambiarlo.
4. Añadir un servicio de Postgres en Render (Addons) o usar la base de datos gestionada que prefieras.
5. Desplegar: Render construirá la imagen usando `Dockerfile` y asignará una URL pública a tu app.

Notas:
- `base_datos.py` detecta `DATABASE_URL` automáticamente; si está presente usará PostgreSQL, si no, usa SQLite.
- `Procfile` ya existe y usa `gunicorn app:app`, pero para Render usamos el `Dockerfile` que también ejecuta Gunicorn.
- Asegúrate de añadir la variable `SECRET_KEY` en el panel de Render para seguridad.
Despliegue de David Barber Pro

Opciones recomendadas:
- Render (fácil integración con GitHub, permite discos persistentes o bases externas)
- Railway (despliegue rápido desde GitHub, ofrece Postgres como addon)

Archivos añadidos para despliegue:
- `requirements.txt` — dependencias Python
- `Procfile` — comando de arranque para `gunicorn`

Preparar la app antes de desplegar:
1. Asegúrate de tener el repositorio en GitHub.
2. Establece la variable de entorno `SECRET_KEY` en el panel del servicio (no dejes la clave por defecto).
3. Si quieres usar una base de datos más robusta (recomendado): crea una base PostgreSQL y modifica `base_datos.py` para usar `psycopg2`/`sqlalchemy` o adapta la conexión.

Despliegue y pruebas locales con Postgres (recomendado)

1. Instala Docker Desktop en Windows: https://www.docker.com/get-started
2. En la carpeta del proyecto tienes `docker-compose.yml` que levanta Postgres con:

```bash
docker compose up -d
```

3. Opcional: copia `.env.example` a `.env` y ajusta valores.
4. Ejecuta el script proporcionado (PowerShell en Windows):

```powershell
.\/run_local_postgres.ps1
```

o con bash:

```bash
./run_local_postgres.sh
```

Esto levantará Postgres, instalará dependencias, creará las tablas y lanzará la app con el servidor de desarrollo.

Variables importantes:
- `DATABASE_URL`: usa formato `postgresql://user:pass@host:port/dbname`.
- `SECRET_KEY`: establece una clave segura como variable de entorno.

Desplegar en Render (resumen):
1. Crea una cuenta en https://render.com y conecta tu repositorio de GitHub.
2. En Render, crea un nuevo "Web Service" y selecciona la rama.
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Añade la variable de entorno `SECRET_KEY` en Settings > Environment.

Desplegar en Railway (resumen):
1. Crea cuenta en https://railway.app y conecta tu repositorio.
2. Añade un nuevo Project > Deploy from GitHub.
3. Configura `PYTHON_SERVICE` y el comando `gunicorn app:app`.
4. Añade `SECRET_KEY` en Environment Variables.
5. (Opcional) Añade Postgres desde Plugins y actualiza `base_datos.py`.

Ejecutar localmente (pruebas):
```bash
python app.py
# o (usar Flask dev server)
export FLASK_APP=app.py
flask run
```

Notas:
- SQLite funciona bien para pruebas y despliegues pequeños, pero no es ideal para horizontales o múltiples instancias.
- Si quieres, puedo actualizar `base_datos.py` para soportar PostgreSQL y crear scripts de migración simples.
