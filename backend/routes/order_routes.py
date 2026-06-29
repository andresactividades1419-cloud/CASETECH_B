from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.order_schema import OrderCreate, OrderStatusUpdate
from controllers.order_controller import OrderController

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@router.post("", summary="Registrar un nuevo pedido de producción")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    """
    Módulo 2: Pedidos y Compras
    Registra un pedido llamando al SP sp_registrar_pedido_produccion.
    Valida si el proveedor está activo y existe.
    """
    return OrderController.create_order(db, order)

@router.put("/{id}/estado", summary="Actualizar el estado del pedido")
def update_order_status(id: int, status_update: OrderStatusUpdate, db: Session = Depends(get_db)):
    """
    Módulo 2: Pedidos y Compras
    Actualiza el estado del pedido mediante sp_actualizar_estado_pedido.
    Al cambiar a 'En producción', se valida y descuenta el stock de materiales.
    """
    return OrderController.update_order_status(db, id, status_update)

@router.get("", summary="Listar historial de pedidos")
def list_orders(db: Session = Depends(get_db)):
    """
    Módulo 2: Pedidos y Compras
    Retorna la lista de todos los pedidos históricos registrados.
    """
    return OrderController.list_orders(db)
