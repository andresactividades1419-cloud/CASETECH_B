from sqlalchemy.orm import Session
from sqlalchemy import text
from models.models import Pedido
from schemas.order_schema import OrderCreate, OrderStatusUpdate
from config.db_utils import standard_response, handle_db_exception

class OrderController:
    @staticmethod
    def create_order(db: Session, order: OrderCreate):
        try:
            # Invocar el procedimiento almacenado para registrar el pedido de producción
            db.execute(
                text("CALL sp_registrar_pedido_produccion(:numero_pedido, :proveedor_id, :tipo_caseton, :cantidad, :observaciones)"),
                {
                    "numero_pedido": order.numero_pedido,
                    "proveedor_id": order.proveedor_id,
                    "tipo_caseton": order.tipo_caseton,
                    "cantidad": order.cantidad_casetones,
                    "observaciones": order.observaciones
                }
            )
            db.commit()
            return standard_response(
                status_str="success",
                message="Pedido de producción registrado exitosamente.",
                data=None,
                status_code=201
            )
        except Exception as e:
            return handle_db_exception(db, e)

    @staticmethod
    def update_order_status(db: Session, order_id: int, status_update: OrderStatusUpdate):
        try:
            # Validar existencia del pedido
            pedido = db.query(Pedido).filter(Pedido.id == order_id).first()
            if not pedido:
                return standard_response(
                    status_str="error",
                    message="El pedido especificado no existe.",
                    data=None,
                    status_code=404
                )
            
            # Invocar SP sp_actualizar_estado_pedido para transicionar y opcionalmente descontar stock
            db.execute(
                text("CALL sp_actualizar_estado_pedido(:pedido_id, :nuevo_estado)"),
                {
                    "pedido_id": order_id,
                    "nuevo_estado": status_update.nuevo_estado
                }
            )
            db.commit()
            return standard_response(
                status_str="success",
                message=f"Estado del pedido actualizado a '{status_update.nuevo_estado}' con éxito.",
                data=None,
                status_code=200
            )
        except Exception as e:
            return handle_db_exception(db, e)

    @staticmethod
    def list_orders(db: Session):
        try:
            # Consulta general incluyendo proveedor mediante lazy loading/relación configurada
            pedidos = db.query(Pedido).order_by(Pedido.id.desc()).all()
            
            pedidos_list = [
                {
                    "id": p.id,
                    "numero_pedido": p.numero_pedido,
                    "proveedor_id": p.proveedor_id,
                    "proveedor_razon_social": p.proveedor.razon_social if p.proveedor else "Sin Proveedor",
                    "proveedor_nit": p.proveedor.nit if p.proveedor else "Sin NIT",
                    "tipo_caseton": p.tipo_caseton,
                    "cantidad_casetones": p.cantidad_casetones,
                    "estado_actual": p.estado_actual,
                    "observaciones": p.observaciones,
                    "fecha_creacion": p.fecha_creacion.isoformat() if p.fecha_creacion else None
                }
                for p in pedidos
            ]
            return standard_response(
                status_str="success",
                message="Lista de pedidos histórica recuperada con éxito.",
                data=pedidos_list,
                status_code=200
            )
        except Exception as e:
            return standard_response(
                status_str="error",
                message=f"Error al obtener el historial de pedidos: {str(e)}",
                data=None,
                status_code=500
            )
