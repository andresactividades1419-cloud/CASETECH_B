from pydantic import BaseModel, Field
from typing import Optional, Literal

class OrderCreate(BaseModel):
    numero_pedido: str = Field(..., min_length=2, max_length=50, description="Número de pedido único")
    proveedor_id: int = Field(..., gt=0, description="ID del proveedor asociado")
    tipo_caseton: str = Field(..., min_length=2, max_length=100, description="Tipo de casetón (e.g., Caseton de Lona, Caseton de Icopor, Caseton de Guadua)")
    cantidad_casetones: int = Field(..., gt=0, description="Cantidad de casetones (debe ser mayor a 0)")
    observaciones: Optional[str] = Field(None, description="Observaciones opcionales")

class OrderStatusUpdate(BaseModel):
    nuevo_estado: Literal['Pendiente', 'En producción', 'En proceso de entrega', 'Entregado', 'Cancelado'] = Field(
        ..., description="Nuevo estado a aplicar al pedido"
    )
