from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    correo: str = Field(..., min_length=3, max_length=100, description="Correo electrónico del usuario")
    password: str = Field(..., min_length=1, description="Contraseña en texto plano")
