import os
import sqlite3

DB = os.environ.get("DATABASE_PATH", "database/barberia.db")
DATABASE_URL = os.environ.get("DATABASE_URL")


def conectar():
    """Return a DB-API connection. Uses PostgreSQL if DATABASE_URL is set, otherwise SQLite."""
    if DATABASE_URL:
        try:
            import psycopg2
            from psycopg2.extras import RealDictCursor
        except Exception:
            raise RuntimeError("psycopg2 is required to connect to PostgreSQL. Install psycopg2-binary.")

        conn = psycopg2.connect(DATABASE_URL)
        # attach a small adapter API used by the app
        class PGConn:
            def __init__(self, conn):
                self._conn = conn
                self.row_factory = None

            def cursor(self):
                raw = self._conn.cursor(cursor_factory=RealDictCursor) if getattr(self, "row_factory", None) else self._conn.cursor()

                class CursorWrapper:
                    def __init__(self, cur):
                        self._cur = cur

                    def execute(self, sql, params=None):
                        if params is None:
                            params = ()
                        # simple placeholder translation: ? -> %s for psycopg2
                        if "?" in sql:
                            sql = sql.replace("?", "%s")
                        return self._cur.execute(sql, params)

                    def executemany(self, sql, seq_of_params):
                        if "?" in sql:
                            sql = sql.replace("?", "%s")
                        return self._cur.executemany(sql, seq_of_params)

                    def fetchone(self):
                        return self._cur.fetchone()

                    def fetchall(self):
                        return self._cur.fetchall()

                    def __getattr__(self, name):
                        return getattr(self._cur, name)

                return CursorWrapper(raw)

            def commit(self):
                return self._conn.commit()

            def close(self):
                return self._conn.close()

        return PGConn(conn)

    # Fallback: SQLite
    # Ensure parent directory exists so SQLite can create the DB file
    db_dir = os.path.dirname(DB)
    if db_dir:
        try:
            os.makedirs(db_dir, exist_ok=True)
        except Exception:
            # If directory cannot be created, let sqlite raise a clearer error
            pass

    return sqlite3.connect(DB)


def crear_tablas():
    conexion = conectar()
    cursor = conexion.cursor()

    # Detect backend by checking type of connection
    is_sqlite = hasattr(conexion, "execute") and hasattr(conexion, "total_changes") if conexion else False

    if DATABASE_URL:
        # PostgreSQL DDL
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS clientes(
                id SERIAL PRIMARY KEY,
                nombre TEXT NOT NULL,
                telefono TEXT,
                direccion TEXT
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS citas(
                id SERIAL PRIMARY KEY,
                cliente TEXT,
                cliente_id INTEGER,
                telefono TEXT,
                fecha TEXT,
                hora TEXT,
                servicio TEXT,
                precio DOUBLE PRECISION,
                observacion TEXT
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS ventas(
                id SERIAL PRIMARY KEY,
                descripcion TEXT,
                monto DOUBLE PRECISION,
                fecha TEXT
            )
            """
        )

        # Ensure columns exist (Postgres supports IF NOT EXISTS for add column)
        cursor.execute("ALTER TABLE citas ADD COLUMN IF NOT EXISTS cliente_id INTEGER")
        cursor.execute("ALTER TABLE citas ADD COLUMN IF NOT EXISTS telefono TEXT")

        conexion.commit()
        conexion.close()
        return

    # SQLite DDL
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT,
        direccion TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS citas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente TEXT,
        cliente_id INTEGER,
        telefono TEXT,
        fecha TEXT,
        hora TEXT,
        servicio TEXT,
        precio REAL,
        observacion TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT,
        monto REAL,
        fecha TEXT
    )
    """)

    cursor.execute("PRAGMA table_info(citas)")
    columnas = [fila[1] for fila in cursor.fetchall()]
    if "cliente_id" not in columnas:
        cursor.execute("ALTER TABLE citas ADD COLUMN cliente_id INTEGER")
    if "telefono" not in columnas:
        cursor.execute("ALTER TABLE citas ADD COLUMN telefono TEXT")

    conexion.commit()
    conexion.close()