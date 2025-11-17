from utils.model import Usuario, UserRepository
from .security_utils import hash_password, verify_password

class AuthService:

    @staticmethod
    def register(username, contrasena, rol="user"):
        # Hashear
        hashed = hash_password(contrasena)

        # Crear modelo
        user = Usuario(
            id=None,
            username=username,
            contrasena=hashed,
            rol=rol
        )

        UserRepository.guardar(user)
        return True

    @staticmethod
    def login(username, contrasena):
        user = UserRepository.buscar_por_username(username)

        if not user:
            return False, None
        
        # Validar contraseña
        verify = verify_password(contrasena, user.contrasena)
        return (True, user) if verify else (False, None)

