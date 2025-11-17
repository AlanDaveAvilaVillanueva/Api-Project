from .BaseModel import BaseModel
from database import conexionDB

class Usuario(BaseModel):
    def __init__(self, id, username, contrasena, rol):
        self.id = id
        self.username = username
        self.contrasena = contrasena   # debe venir YA EN HASH
        self.rol = rol

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "contrasena": self.contrasena,
            "rol": self.rol
        }

class UserRepository:

    @staticmethod
    def guardar(user: Usuario):
        conn = conexionDB()

        query = """
            INSERT INTO usuarios (username, contrasena, rol)
            VALUES (?, ?, ?)
        """

        # Usar el método execute del wrapper (hace commit automáticamente)
        conn.execute(query, (user.username, user.contrasena, user.rol))
        conn.close()

    @staticmethod
    def buscar_por_username(username):
        conn = conexionDB()
        cursor = conn.cursor()

        cursor.execute("SELECT id, username, contrasena, rol FROM usuarios WHERE username = ?", (username,))
        row = cursor.fetchone()
        conn.close()

        if row:
            return Usuario(*row)
        return None