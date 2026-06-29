import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from routes.auth_routes import router as auth_router
from routes.provider_routes import router as provider_router
from routes.order_routes import router as order_router
from routes.inventory_routes import router as inventory_router
from config.db_utils import standard_response

# Inicializar aplicación FastAPI
app = FastAPI(
    title="Casetech Backend API",
    description="Sistema de gestión para fábrica de casetones (Monolito 3 Capas) - Sena ADSO",
    version="1.0.0"
)

# Configurar CORS para permitir conexión del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, restringir a los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar enrutadores con prefijo /api
app.include_router(auth_router, prefix="/api")
app.include_router(provider_router, prefix="/api")
app.include_router(order_router, prefix="/api")
app.include_router(inventory_router, prefix="/api")

# Manejador global de excepciones no controladas en la aplicación
@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    return standard_response(
        status_str="error",
        message=f"Ocurrió un error inesperado en el servidor: {str(exc)}",
        data=None,
        status_code=500
    )

# Ruta raíz para verificación de estado del backend 
@app.get("/", tags=["General"])
def health_check():
    return standard_response(
        status_str="success",
        message="Servidor del Backend de Casetech en línea y operativo.",
        data=None,
        status_code=200
    )

if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    load_dotenv()
    
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    
    # Iniciar servidor Uvicorn
    uvicorn.run("main:app", host=host, port=port, reload=True)
