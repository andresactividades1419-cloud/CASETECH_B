from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.auth_schema import LoginRequest
from controllers.auth_controller import AuthController

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login", summary="Inicio de sesión de usuarios")
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    """
    Módulo 0: Autenticación y Seguridad
    Valida las credenciales de correo y contraseña (en texto plano temporalmente)
    retornando los datos básicos del usuario si es exitoso.
    """
    return AuthController.login(db, credentials)
