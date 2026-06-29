# Casetech Backend API 

Este es el backend completo del proyecto **Casetech** (un sistema de gestión para una fábrica de casetones). El backend está construido en **Python** utilizando **FastAPI** y **SQLAlchemy** (con base de datos **PostgreSQL**).

Sigue una **Arquitectura Monolítica de 3 Capas** (Rutas, Controladores y Datos/Configuración) adaptada a las directrices de desarrollo del programa de formación **SENA ADSO**.

---

## 1. Mapa Visual de la Estructura del Proyecto

La estructura del directorio `/backend` está organizada de la siguiente manera:

```text
/backend
  ├── config/
  │     ├── database.py         # Conexión SQLAlchemy y dependencias de sesión
  │     └── db_utils.py         # Respuesta unificada y manejador global de excepciones
  ├── models/
  │     └── models.py           # Modelado ORM SQLAlchemy de tablas y vistas de base de datos
  ├── schemas/
  │     ├── auth_schema.py      # Esquemas Pydantic para el login de usuarios
  │     ├── provider_schema.py  # Esquemas Pydantic para entrada de Proveedores
  │     ├── order_schema.py     # Esquemas Pydantic para entrada y actualización de Pedidos
  │     └── inventory_schema.py # Esquemas Pydantic para Ajustes manuales de Inventario
  ├── controllers/
  │     ├── auth_controller.py  # Lógica de validación de credenciales (texto plano)
  │     ├── provider_controller.py # Invocación de SPs de proveedores
  │     ├── order_controller.py   # Registro de pedidos y descuento de stock automático por SPs
  │     └── inventory_controller.py # Ajustes manuales y lectura de vista de alertas
  ├── routes/
  │     ├── auth_routes.py      # Definición de endpoints de autenticación (/api/auth)
  │     ├── provider_routes.py  # Definición de endpoints de proveedores (/api/proveedores)
  │     ├── order_routes.py     # Definición de endpoints de pedidos (/api/pedidos)
  │     └── inventory_routes.py # Definición de endpoints de inventario (/api/inventario)
  ├── requirements.txt          # Dependencias y paquetes de Python
  ├── .env                      # Variables de entorno y credenciales locales de base de datos
  ├── tests.http                # Script de pruebas para REST Client (VS Code)
  └── main.py                   # Punto de entrada de la aplicación y configuración CORS
```

---

## 2. Guía de Instalación y Configuración en Windows

Sigue estos pasos en la terminal de Windows (PowerShell o CMD) dentro del directorio raíz del backend:

### Paso 2.1: Navegar a la carpeta del backend
```powershell
cd c:\Users\andre\OneDrive\Desktop\DocCASETECH\backend
```

### Paso 2.2: Crear el Entorno Virtual (venv)
```powershell
python -m venv venv
```

### Paso 2.3: Activar el Entorno Virtual
* **En PowerShell**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  *(Si obtienes error de políticas de ejecución, ejecuta antes: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`)*

* **En CMD**:
  ```cmd
  .\venv\Scripts\activate.bat
  ```

### Paso 2.4: Instalar las Dependencias
Instala los paquetes detallados en el archivo `requirements.txt`:
```powershell
pip install -r requirements.txt
```

### Paso 2.5: Configurar el archivo `.env`
Asegúrate de que el archivo `.env` contenga la cadena de conexión correcta a tu base de datos PostgreSQL:
```env
DATABASE_URL=postgresql://usuario:contraseña@localhost:5432/casetech
PORT=8000
HOST=0.0.0.0
```

### Paso 2.6: Ejecutar el Servidor de Desarrollo
Inicia la API con recarga automática:
```powershell
uvicorn main:app --reload
```
La documentación Swagger estará disponible en: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 3. Guía de Pruebas de Endpoints (Formato HTTP Estándar)

Puedes utilizar extensiones como **REST Client** o **Thunder Client** en Visual Studio Code. A continuación se detallan las peticiones y sus respuestas esperadas.

### 3.1. MÓDULO 0: AUTENTICACIÓN Y SEGURIDAD

#### EndPoint: `POST /api/auth/login`
* **Descripción**: Valida el correo y la contraseña (en texto plano) en la tabla `usuarios`.
* **JSON de Entrada**:
```json
{
  "correo": "luis.admin@casetech.com",
  "password": "admin123"
}
```

* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Inicio de sesión exitoso.",
  "data": {
    "id": 1,
    "correo": "luis.admin@casetech.com",
    "rol": "ADMINISTRADOR",
    "estado": "ACTIVO"
  }
}
```

* **Respuesta Fallida - Credenciales Erróneas (HTTP 401)**:
```json
{
  "status": "error",
  "message": "El correo electrónico o la contraseña son incorrectos.",
  "data": null
}
```

* **Respuesta Fallida - Usuario Inactivo (HTTP 403)**:
```json
{
  "status": "error",
  "message": "Su cuenta está desactivada. Contacte al administrador.",
  "data": null
}
```

---

### 3.2. MÓDULO 1: GESTIÓN DE PROVEEDORES

#### EndPoint: `POST /api/proveedores`
* **Descripción**: Registra un proveedor ejecutando `CALL sp_registrar_proveedor(?,?,?,?,?,?)`.
* **JSON de Entrada**:
```json
{
  "nit": "800222333-5",
  "razon_social": "Casetones de Antioquia S.A.",
  "nombre_contacto": "Juan Fernando Hoyos",
  "telefono": "3128889900",
  "correo": "proveedor@casetonesantioquia.com",
  "direccion": "Parque Industrial Sur Bodega 2"
}
```

* **Respuesta Exitosa (HTTP 201)**:
```json
{
  "status": "success",
  "message": "Proveedor registrado exitosamente.",
  "data": null
}
```

* **Respuesta Fallida - NIT Duplicado (HTTP 400)**:
```json
{
  "status": "error",
  "message": "El NIT ingresado ya existe para otro proveedor.",
  "data": null
}
```

#### EndPoint: `GET /api/proveedores`
* **Descripción**: Retorna todos los proveedores registrados (activos e inactivos).
* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Proveedores obtenidos correctamente.",
  "data": [
    {
      "id": 1,
      "nit": "890123456-1",
      "razon_social": "Maderas del Caribe S.A.S.",
      "nombre_contacto": "Carlos Mendoza",
      "telefono": "3157778899",
      "correo": "contacto@maderascaribe.com",
      "direccion": "Zona Industrial Bodega 14",
      "estado": "ACTIVO",
      "fecha_registro": "2026-06-25T19:40:00"
    }
  ]
}
```

#### EndPoint: `PUT /api/proveedores/{id}`
* **Descripción**: Modifica la información del proveedor mediante `CALL sp_modificar_proveedor(...)`. El NIT no puede ser editado.
* **JSON de Entrada**:
```json
{
  "razon_social": "Maderas del Caribe Actualizado S.A.S.",
  "nombre_contacto": "Carlos Mendoza Gómez",
  "telefono": "3159990011",
  "correo": "gerencia@maderascaribe.com",
  "direccion": "Zona Industrial Calle 80 Bodega 14"
}
```

* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Proveedor actualizado exitosamente.",
  "data": null
}
```

#### EndPoint: `DELETE /api/proveedores/{id}`
* **Descripción**: Realiza el borrado lógico a través de `CALL sp_desactivar_proveedor(?)`.
* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Proveedor desactivado (borrado lógico) exitosamente.",
  "data": null
}
```

---

### 3.3. MÓDULO 2: PEDIDOS Y COMPRAS

#### EndPoint: `POST /api/pedidos`
* **Descripción**: Registra un pedido llamando al SP `sp_registrar_pedido_produccion(...)` en estado inicial `'Pendiente'`.
* **JSON de Entrada**:
```json
{
  "numero_pedido": "PED-2026-001",
  "proveedor_id": 1,
  "tipo_caseton": "Caseton de Lona",
  "cantidad_casetones": 5,
  "observaciones": "Pedido inicial de prueba"
}
```

* **Respuesta Exitosa (HTTP 201)**:
```json
{
  "status": "success",
  "message": "Pedido de producción registrado exitosamente.",
  "data": null
}
```

* **Respuesta Fallida - Proveedor Inactivo o Inexistente (HTTP 400)**:
```json
{
  "status": "error",
  "message": "Operación Cancelada: El proveedor asociado está inactivo o no existe.",
  "data": null
}
```

#### EndPoint: `PUT /api/pedidos/{id}/estado`
* **Descripción**: Actualiza el estado del pedido llamando a `sp_actualizar_estado_pedido(...)`. Al cambiar a `'En producción'`, se valida e intenta descontar el stock físico de materiales.
* **JSON de Entrada**:
```json
{
  "nuevo_estado": "En producción"
}
```

* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Estado del pedido actualizado a 'En producción' con éxito.",
  "data": null
}
```

* **Respuesta Fallida - Stock Insuficiente (HTTP 400)**:
```json
{
  "status": "error",
  "message": "Stock insuficiente del material Madera (Disponible: 100.00, Solicitado: 240.00)",
  "data": null
}
```

#### EndPoint: `GET /api/pedidos`
* **Descripción**: Retorna la lista histórica completa de pedidos, incluyendo datos de su proveedor.
* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Lista de pedidos histórica recuperada con éxito.",
  "data": [
    {
      "id": 1,
      "numero_pedido": "PED-2026-001",
      "proveedor_id": 1,
      "proveedor_razon_social": "Maderas del Caribe S.A.S.",
      "proveedor_nit": "890123456-1",
      "tipo_caseton": "Caseton de Lona",
      "cantidad_casetones": 5,
      "estado_actual": "En producción",
      "observaciones": "Pedido inicial de prueba",
      "fecha_creacion": "2026-06-25T19:42:15"
    }
  ]
}
```

---

### 3.4. MÓDULO 3: CONTROL DE INVENTARIOS

#### EndPoint: `GET /api/inventario/materiales`
* **Descripción**: Retorna la lista general de materiales y cantidades disponibles.
* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Inventario general de materiales obtenido con éxito.",
  "data": [
    {
      "id": 1,
      "nombre_material": "Madera",
      "categoria": "Estructuras",
      "unidad_medida": "m lineales",
      "cantidad_disponible": 500.0,
      "stock_minimo": 48.0,
      "ultima_actualizacion": "2026-06-25T19:40:00"
    }
  ]
}
```

#### EndPoint: `GET /api/inventario/alertas`
* **Descripción**: Realiza un SELECT a la vista `vista_alertas_stock` retornando solo insumos bajo el stock mínimo (`requiere_reabastecimiento = true`).
* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Alertas de stock crítico obtenidas con éxito.",
  "data": [
    {
      "id": 4,
      "nombre_material": "Bloque",
      "cantidad_disponible": 3.0,
      "stock_minimo": 5.0,
      "requiere_reabastecimiento": true
    }
  ]
}
```

#### EndPoint: `POST /api/inventario/ajuste`
* **Descripción**: Registra un ajuste de stock físico manual ejecutando `CALL sp_ajustar_inventario_manual(?,?,?)`. Inserta trazabilidad en `ajustes_inventario`.
* **JSON de Entrada**:
```json
{
  "material_id": 1,
  "nueva_cantidad": 450.00,
  "observaciones": "Ajuste físico tras inventario general semestral"
}
```

* **Respuesta Exitosa (HTTP 200)**:
```json
{
  "status": "success",
  "message": "Ajuste de inventario manual registrado e insertado en auditoría con éxito.",
  "data": null
}
```

* **Respuesta Fallida - Observaciones Vacías (HTTP 422 - Validación Pydantic)**:
```json
{
  "detail": [
    {
      "loc": ["body", "observaciones"],
      "msg": "Value error, El campo observaciones no puede estar vacío.",
      "type": "value_error"
    }
  ]
}
```
*(Nota: Si pasa la validación Pydantic pero el string estuviera vacío, la base de datos dispararía la excepción "Operación Cancelada: El campo de observaciones y justificación es obligatorio." la cual retornaría un status 400 bajo el formato unificado:*
```json
{
  "status": "error",
  "message": "Operación Cancelada: El campo de observaciones y justificación es obligatorio.",
  "data": null
}
```
*)*
