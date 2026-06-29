from pydantic import BaseModel, Field, field_validator

class InventoryAdjustmentCreate(BaseModel):
    material_id: int = Field(..., gt=0, description="ID del material a ajustar")
    nueva_cantidad: float = Field(..., ge=0.0, description="Nueva cantidad de stock físico")
    observaciones: str = Field(..., min_length=1, description="Justificación obligatoria del ajuste")

    @field_validator('observaciones')
    @classmethod
    def validate_observaciones(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("El campo observaciones no puede estar vacío.")
        return v.strip()
