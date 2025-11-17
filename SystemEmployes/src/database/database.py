# ======================================================
# CLASE DE CONEXIÓN A BASE DE DATOS
# ======================================================
from utils.common import sql

DB_FILENAME = "sistema_empleados.db"

class ConexionDB:
    """Wrapper simple sobre sqlite3.Connection que expone execute/fetchall/fetchone
    y hace commit automático en cada ejecución de escritura.
    """
    def __init__(self, filename=DB_FILENAME):
        self.conn = sql.connect(filename)
        # Opcional: que devuelva tuplas normales (no sqlite Row) para simplicidad
        self.conn.row_factory = None

    def execute(self, sql_stmt, params=()):
        cur = self.conn.execute(sql_stmt, params)
        # Commit automático para que los cambios persistan
        self.conn.commit()
        return cur

    def fetchall(self, sql_stmt, params=()):
        cur = self.conn.execute(sql_stmt, params)
        return cur.fetchall()

    def fetchone(self, sql_stmt, params=()):
        cur = self.conn.execute(sql_stmt, params)
        return cur.fetchone()

    def cursor(self):
        return self.conn.cursor()

    def close(self):
        return self.conn.close()

# --- Configuración inicial de la base de datos ---
def tablas_database():
    # Usar la conexión sqlite3 directa aquí para crear tablas (no necesitamos
    # el wrapper en esta fase), pero es válido usar el wrapper también.
    conn = sql.connect(DB_FILENAME)
    cursor = conn.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS usuarios (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       username TEXT NOT NULL UNIQUE,
                       contrasena TEXT NOT NULL,
                       rol TEXT NOT NULL
                   )
                   """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Departamento (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            manager TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Empleado (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            direccion TEXT,
            telefono TEXT,
            email TEXT,
            fecha_inicio TEXT,
            salario REAL,
            departamento_id INTEGER,
            FOREIGN KEY(departamento_id) REFERENCES Departamento(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Proyecto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            descripcion TEXT,
            fecha_inicio TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Proyecto_Empleados (
            empleado_id INTEGER, 
            proyecto_id INTEGER,
            asignado TEXT,
            PRIMARY KEY (empleado_id, proyecto_id),
            FOREIGN KEY(empleado_id) REFERENCES Empleado(id),
            FOREIGN KEY(proyecto_id) REFERENCES Proyecto(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS TiempoInicio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            empleado_id INTEGER,
            proyecto_id INTEGER,
            fecha_inicio TEXT,
            horas REAL,
            descripcion TEXT,
            FOREIGN KEY(empleado_id) REFERENCES Empleado(id),
            FOREIGN KEY(proyecto_id) REFERENCES Proyecto(id)
        )
    """)

    conn.commit()
    conn.close()



