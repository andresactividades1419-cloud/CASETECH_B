from sqlalchemy.orm import Session
from models.models import Usuario
from config.db_utils import standard_response
from schemas.auth_schema import LoginRequest

class AuthController:
    @staticmethod
    def login(db: Session, credentials: LoginRequest):
        # Buscar usuario en la base de datos por correo electrónico
        usuario = db.query(Usuario).filter(Usuario.correo == credentials.correo).first()
        
        # Validar si existe y la contraseña coincide (en texto plano por requerimiento académico)
        if not usuario or usuario.password != credentials.password:
            return standard_response(
                status_str="error",
                message="El correo electrónico o la contraseña son incorrectos.",
                data=None,
                status_code=401
            )
        
        # Validar si el usuario está activo en el sistema
        if usuario.estado == "INACTIVO":
            return standard_response(
                status_str="error",
                message="Su cuenta está desactivada. Contacte al administrador.",
                data=None,
                status_code=403
            )
            
        # Retornar los datos de sesión seguros del usuario (sin password)
        usuario_info = {
            "id": usuario.id,
            "correo": usuario.correo,
            "rol": usuario.rol,
            "estado": usuario.estado
        }
        return standard_response(
            status_str="success",
            message="Inicio de sesión exitoso.",
            data=usuario_info,
            status_code=200
        )
