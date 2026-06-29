from sqlalchemy.orm import Session
from sqlalchemy import text
from models.models import Material, VistaAlertaStock
from schemas.inventory_schema import InventoryAdjustmentCreate
from config.db_utils import standard_response, handle_db_exception

class InventoryController:
    @staticmethod
    def get_materials(db: Session):
        try:
            # Consulta general de todos los materiales e insumos
            materiales = db.query(Material).order_by(Material.id.asc()).all()
            
            materiales_list = [
                {
                    "id": m.id,
                    "nombre_material": m.nombre_material,
                    "categoria": m.categoria,
                    "unidad_medida": m.unidad_medida,
                    "cantidad_disponible": float(m.cantidad_disponible),
                    "stock_minimo": float(m.stock_minimo),
                    "ultima_actualizacion": m.ultima_actualizacion.isoformat() if m.ultima_actualizacion else None
                }
                for m in materiales
            ]
            return standard_response(
                status_str="success",
                message="Inventario general de materiales obtenido con éxito.",
                data=materiales_list,
                status_code=200
            )
        except Exception as e:
            return standard_response(
                status_str="error",
                message=f"Error al obtener materiales del inventario: {str(e)}",
                data=None,
                status_code=500
            )

    @staticmethod
    def get_alerts(db: Session):
        try:
            # Consulta directa a la vista de base de datos filtrando solo las alertas urgentes
            alertas = db.query(VistaAlertaStock).filter(VistaAlertaStock.requiere_reabastecimiento == True).all()
            
            alertas_list = [
                {
                    "id": a.id,
                    "nombre_material": a.nombre_material,
                    "cantidad_disponible": float(a.cantidad_disponible),
                    "stock_minimo": float(a.stock_minimo),
                    "requiere_reabastecimiento": a.requiere_reabastecimiento
                }
                for a in alertas
            ]
            return standard_response(
                status_str="success",
                message="Alertas de stock crítico obtenidas con éxito.",
                data=alertas_list,
                status_code=200
            )
        except Exception as e:
            return standard_response(
                status_str="error",
                message=f"Error al consultar la vista de alertas de stock: {str(e)}",
                data=None,
                status_code=500
            )

    @staticmethod
    def create_adjustment(db: Session, adjustment: InventoryAdjustmentCreate):
        try:
            # Invocar el procedimiento almacenado que ejecuta el ajuste y guarda auditoría
            db.execute(
                text("CALL sp_ajustar_inventario_manual(:material_id, :nueva_cantidad, :observaciones)"),
                {
                    "material_id": adjustment.material_id,
                    "nueva_cantidad": adjustment.nueva_cantidad,
                    "observaciones": adjustment.observaciones
                }
            )
            db.commit()
            return standard_response(
                status_str="success",
                message="Ajuste de inventario manual registrado e insertado en auditoría con éxito.",
                data=None,
                status_code=200
            )
        except Exception as e:
            return handle_db_exception(db, e)
