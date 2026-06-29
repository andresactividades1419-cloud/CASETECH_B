from pydantic import BaseModel, Field

class ProviderCreate(BaseModel):
    nit: str = Field(..., min_length=5, max_length=20, description="NIT único del proveedor")
    razon_social: str = Field(..., min_length=2, max_length=150, description="Razón Social del proveedor")
    nombre_contacto: str = Field(..., min_length=2, max_length=100, description="Nombre de la persona de contacto")
    telefono: str = Field(..., min_length=7, max_length=20, description="Teléfono de contacto")
    correo: str = Field(..., min_length=5, max_length=100, description="Correo de contacto")
    direccion: str = Field(..., min_length=5, max_length=200, description="Dirección comercial")

class ProviderUpdate(BaseModel):
    razon_social: str = Field(..., min_length=2, max_length=150, description="Razón Social del proveedor")
    nombre_contacto: str = Field(..., min_length=2, max_length=100, description="Nombre de la persona de contacto")
    telefono: str = Field(..., min_length=7, max_length=20, description="Teléfono de contacto")
    correo: str = Field(..., min_length=5, max_length=100, description="Correo de contacto")
    direccion: str = Field(..., min_length=5, max_length=200, description="Dirección comercial")
