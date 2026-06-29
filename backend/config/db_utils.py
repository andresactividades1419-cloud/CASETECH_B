from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, DatabaseError, InternalError

def standard_response(status_str: str, message: str, data: any = None, status_code: int = 200):
    """
    Retorna una respuesta JSON estructurada bajo la regla de oro:
    {
      "status": "success" | "error",
      "message": "Mensaje explicativo",
      "data": {} | [] | null
    }
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "status": status_str,
            "message": message,
            "data": data
        }
    )

def clean_postgres_message(msg: str) -> str:
    """
    Limpia los mensajes de error de PostgreSQL para extraer la causa raíz.
    Remueve prefijos como 'ERROR: ', 'EXCEPTION: ', y trazas de CONTEXT.
    """
    # Si el mensaje contiene "ERROR:"
    if "ERROR:" in msg:
        parts = msg.split("ERROR:")
        # Tomar la sección del error real
        msg = parts[1].split("\n")[0].strip()
    
    # Si contiene "CONTEXT:" u otros detalles en líneas posteriores, los ignoramos
    msg = msg.split("\n")[0].strip()
    
    # Remover prefijos comunes de plpgsql
    if msg.startswith("EXCEPTION:"):
        msg = msg[len("EXCEPTION:"):].strip()
    
    return msg

def handle_db_exception(db, e: Exception) -> JSONResponse:
    """
    Manejador unificado de excepciones de base de datos.
    Aplica rollback, determina el código HTTP adecuado (400 o 500) y formatea
    el error en el formato JSON estándar.
    """
    db.rollback()
    err_msg = str(e)
    
    if isinstance(e, IntegrityError):
        orig_msg = str(e.orig) if e.orig else err_msg
        cleaned = clean_postgres_message(orig_msg)
        
        # Casos comunes de unicidad
        if "duplicate key" in orig_msg.lower() or "llave duplicada" in orig_msg.lower():
            if "usuarios_correo_key" in orig_msg:
                return standard_response("error", "El correo electrónico ya se encuentra registrado.", None, status_code=400)
            if "proveedores_nit_key" in orig_msg:
                return standard_response("error", "El NIT ingresado ya existe para otro proveedor.", None, status_code=400)
            if "pedidos_numero_pedido_key" in orig_msg:
                return standard_response("error", "El número de pedido ya existe.", None, status_code=400)
            if "materiales_nombre_material_key" in orig_msg:
                return standard_response("error", "El nombre de material ingresado ya existe.", None, status_code=400)
            return standard_response("error", f"Registro duplicado: {cleaned}", None, status_code=400)
            
        # Error de llave foránea (FK constraint)
        if "foreign key" in orig_msg.lower() or "llave foránea" in orig_msg.lower():
            return standard_response("error", "Error de relación: Se hace referencia a un registro inexistente o protegido.", None, status_code=400)
            
        return standard_response("error", f"Error de integridad en base de datos: {cleaned}", None, status_code=400)
        
    elif isinstance(e, (InternalError, DatabaseError)):
        orig_msg = str(e.orig) if e.orig else err_msg
        cleaned = clean_postgres_message(orig_msg)
        
        # Captura de RAISE EXCEPTION específica
        return standard_response("error", cleaned, None, status_code=400)
        
    # Errores generales de Python u otros errores de conexión
    return standard_response("error", f"Error interno en el servidor: {err_msg}", None, status_code=500)
