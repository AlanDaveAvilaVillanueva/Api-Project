from database import conexionDB

class BaseModel:
    """Clase base con operaciones CRUD genéricas."""
    nombre_tabla = None

    def __init__(self, db=None):
        # Si se pasa una conexión externa (desde App), úsala
        # Si no, crea una nueva conexión
        self._db = db if db else conexionDB()

    def crear(self, **kwargs):
        """Inserta una fila en la tabla usando las claves del dict como columnas."""
        keys = ", ".join(kwargs.keys())
        placeholders = ", ".join(["?"] * len(kwargs))
        values = tuple(kwargs.values())
        self._db.execute(f"INSERT INTO {self.nombre_tabla} ({keys}) VALUES ({placeholders})", values)

    def verTodos(self):
        return self._db.fetchall(f"SELECT * FROM {self.nombre_tabla}")

    def buscarID(self, id_):
        return self._db.fetchone(f"SELECT * FROM {self.nombre_tabla} WHERE id = ?", (id_,))

    def eliminar(self, id_):
        self._db.execute(f"DELETE FROM {self.nombre_tabla} WHERE id = ?", (id_,))