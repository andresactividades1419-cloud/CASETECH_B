from sqlalchemy.orm import Session
from sqlalchemy import text
from models.models import Proveedor
from schemas.provider_schema import ProviderCreate, ProviderUpdate
from config.db_utils import standard_response, handle_db_exception

class ProviderController:
    @staticmethod
    def create_provider(db: Session, provider: ProviderCreate):
        try:
            # Ejecutar el SP sp_registrar_proveedor en la base de datos
            db.execute(
                text("CALL sp_registrar_proveedor(:nit, :razon_social, :contacto, :telefono, :correo, :direccion)"),
                {
                    "nit": provider.nit,
                    "razon_social": provider.razon_social,
                    "contacto": provider.nombre_contacto,
                    "telefono": provider.telefono,
                    "correo": provider.correo,
                    "direccion": provider.direccion
                }
            )
            db.commit()
            return standard_response(
                status_str="success",
                message="Proveedor registrado exitosamente.",
                data=None,
                status_code=201
            )
        except Exception as e:
            return handle_db_exception(db, e)

    @staticmethod
    def list_providers(db: Session):
        try:
            # Consulta directa para traer todos los proveedores
            proveedores = db.query(Proveedor).order_by(Proveedor.id.asc()).all()
            
            proveedores_list = [
                {
                    "id": p.id,
                    "nit": p.nit,
                    "razon_social": p.razon_social,
                    "nombre_contacto": p.nombre_contacto,
                    "telefono": p.telefono,
                    "correo": p.correo,
                    "direccion": p.direccion,
                    "estado": p.estado,
                    "fecha_registro": p.fecha_registro.isoformat() if p.fecha_registro else None
                }
                for p in proveedores
            ]
            return standard_response(
                status_str="success",
                message="Proveedores obtenidos correctamente.",
                data=proveedores_list,
                status_code=200
            )
        except Exception as e:
            return standard_response(
                status_str="error",
                message=f"Error al listar proveedores: {str(e)}",
                data=None,
                status_code=500
            )

    @staticmethod
    def update_provider(db: Session, provider_id: int, provider: ProviderUpdate):
        try:
            # Validar existencia del proveedor
            db_provider = db.query(Proveedor).filter(Proveedor.id == provider_id).first()
            if not db_provider:
                return standard_response(
                    status_str="error",
                    message="El proveedor especificado no existe.",
                    data=None,
                    status_code=404
                )
            
            # Ejecutar el SP de modificación. Note que se bloquea la edición del NIT (no se pasa en los parámetros)
            db.execute(
                text("CALL sp_modificar_proveedor(:id, :razon_social, :contacto, :telefono, :correo, :direccion)"),
                {
                    "id": provider_id,
                    "razon_social": provider.razon_social,
                    "contacto": provider.nombre_contacto,
                    "telefono": provider.telefono,
                    "correo": provider.correo,
                    "direccion": provider.direccion
                }
            )
            db.commit()
            return standard_response(
                status_str="success",
                message="Proveedor actualizado exitosamente.",
                data=None,
                status_code=200
            )
        except Exception as e:
            return handle_db_exception(db, e)

    @staticmethod
    def delete_provider(db: Session, provider_id: int):
        try:
            # Validar existencia del proveedor
            db_provider = db.query(Proveedor).filter(Proveedor.id == provider_id).first()
            if not db_provider:
                return standard_response(
                    status_str="error",
                    message="El proveedor especificado no existe.",
                    data=None,
                    status_code=404
                )
            
            # Ejecutar el borrado lógico a través del SP
            db.execute(
                text("CALL sp_desactivar_proveedor(:id)"),
                {"id": provider_id}
            )
            db.commit()
            return standard_response(
                status_str="success",
                message="Proveedor desactivado (borrado lógico) exitosamente.",
                data=None,
                status_code=200
            )
        except Exception as e:
            return handle_db_exception(db, e)
