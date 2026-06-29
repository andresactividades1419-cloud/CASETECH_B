from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.inventory_schema import InventoryAdjustmentCreate
from controllers.inventory_controller import InventoryController

router = APIRouter(prefix="/inventario", tags=["Control de Inventarios"])

@router.get("/materiales", summary="Consultar inventario general de materiales")
def get_materials(db: Session = Depends(get_db)):
    """
    Módulo 3: Control de Inventarios
    Retorna la lista completa de materiales y sus cantidades disponibles.
    """
    return InventoryController.get_materials(db)

@router.get("/alertas", summary="Consultar alertas de stock crítico bajo")
def get_alerts(db: Session = Depends(get_db)):
    """
    Módulo 3: Control de Inventarios
    Consulta la vista 'vista_alertas_stock' y retorna los insumos con stock bajo.
    """
    return InventoryController.get_alerts(db)

@router.post("/ajuste", summary="Registrar ajuste de inventario manual")
def create_adjustment(adjustment: InventoryAdjustmentCreate, db: Session = Depends(get_db)):
    """
    Módulo 3: Control de Inventarios
    Registra una auditoría manual de stock por sp_ajustar_inventario_manual.
    Las observaciones/justificaciones son obligatorias.
    """
    return InventoryController.create_adjustment(db, adjustment)
