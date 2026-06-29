from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.provider_schema import ProviderCreate, ProviderUpdate
from controllers.provider_controller import ProviderController

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])

@router.post("", summary="Registrar un nuevo proveedor")
def create_provider(provider: ProviderCreate, db: Session = Depends(get_db)):
    """
    Módulo 1: Gestión de Proveedores
    Registra un proveedor invocando el SP sp_registrar_proveedor.
    """
    return ProviderController.create_provider(db, provider)

@router.get("", summary="Listar todos los proveedores")
def list_providers(db: Session = Depends(get_db)):
    """
    Módulo 1: Gestión de Proveedores
    Retorna la lista de proveedores activos e inactivos.
    """
    return ProviderController.list_providers(db)

@router.put("/{id}", summary="Modificar un proveedor existente")
def update_provider(id: int, provider: ProviderUpdate, db: Session = Depends(get_db)):
    """
    Módulo 1: Gestión de Proveedores
    Modifica los datos del proveedor mediante sp_modificar_proveedor.
    El NIT no es editable en este flujo.
    """
    return ProviderController.update_provider(db, id, provider)

@router.delete("/{id}", summary="Desactivar un proveedor (borrado lógico)")
def delete_provider(id: int, db: Session = Depends(get_db)):
    """
    Módulo 1: Gestión de Proveedores
    Desactiva al proveedor (estado = INACTIVO) mediante sp_desactivar_proveedor.
    """
    return ProviderController.delete_provider(db, id)
