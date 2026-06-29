# Casetech Backend 🚀

Este es el backend del proyecto **Casetech**, un sistema de gestión para una fábrica de casetones diseñado como un monolito en tres capas (Routes -> Controllers -> Models/DB). El backend está construido en **Python** utilizando **FastAPI** y **SQLAlchemy** (ORM) con una base de datos relacional **PostgreSQL**.

---

## Requisitos Previos

Antes de configurar y ejecutar este proyecto en otro equipo, asegúrate de tener instalado:
* **Python 3.10 o superior** (Descargar de [python.org](https://www.python.org/))
* **PostgreSQL 14 o superior** (Descargar de [postgresql.org](https://www.postgresql.org/))

---

## Estructura del Repositorio

* `backend/`: Código fuente de la API FastAPI.
  * `config/`: Archivos de conexión a base de datos y utilidades de control de errores.
  * `controllers/`: Lógica de negocio y llamadas a base de datos y Stored Procedures.
  * `models/`: Mapeo de tablas relacionales mediante SQLAlchemy.
  * `routes/`: Definición de endpoints HTTP de la API.
  * `schemas/`: Validaciones de entrada y salida con Pydantic.
  * `main.py`: Archivo de entrada del servidor de desarrollo.
  * `requirements.txt`: Dependencias del proyecto.
* `baseDeDatos/`: Scripts de base de datos.
  * `CASETECH.sql`: Script de creación de tablas, triggers, constraints, stored procedures y datos iniciales de prueba.

---

## Instrucciones de Configuración y Despliegue

Sigue estos pasos detallados para configurar y ejecutar el proyecto en tu máquina local:

### 1. Configurar la Base de Datos (PostgreSQL)

1. Abre tu herramienta de administración de PostgreSQL (como **pgAdmin** o la terminal **psql**).
2. Crea una base de datos vacía llamada `casetech`:
   ```sql
   CREATE DATABASE casetech;
   ```
3. Ejecuta el archivo SQL [`baseDeDatos/CASETECH.sql`](baseDeDatos/CASETECH.sql) para crear las tablas, enumeraciones, stored procedures e insertar datos de prueba:
   * **Desde consola (psql):**
     ```bash
     psql -U postgres -d casetech -f baseDeDatos/CASETECH.sql
     ```
   * **Desde pgAdmin:** Abre el Query Tool en tu base de datos `casetech`, copia el contenido de `CASETECH.sql` y ejecútalo.

### 2. Configurar el Entorno del Backend

1. Entra a la carpeta del proyecto en tu terminal.
2. Crea un entorno virtual de Python:
   ```bash
   python -m venv venv
   ```
3. Activa el entorno virtual:
   * **En Windows (Powershell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * **En Windows (CMD):**
     ```cmd
     .\venv\Scripts\activate.bat
     ```
   * **En macOS/Linux (Bash):**
     ```bash
     source venv/bin/activate
     ```
4. Instala todas las dependencias requeridas:
   ```bash
   pip install -r backend/requirements.txt
   ```

### 3. Configurar Variables de Entorno

1. Dentro de la carpeta `backend/`, copia el archivo `.env.example` y renombralo como `.env`:
   * **En Windows/Linux/macOS:**
     Copia `backend/.env.example` y pégalo como `backend/.env`.
2. Abre el archivo `backend/.env` y actualiza las credenciales de conexión a PostgreSQL de acuerdo a tu servidor local:
   ```env
   DATABASE_URL=postgresql://usuario:contraseña@localhost:5432/casetech
   PORT=8000
   HOST=0.0.0.0
   ```
   *(Reemplaza `usuario` y `contraseña` con las credenciales reales de tu instalación local de Postgres).*

### 4. Ejecutar el Servidor de Desarrollo

1. Con tu entorno virtual activo, navega al directorio del backend:
   ```bash
   cd backend
   ```
2. Ejecuta el archivo `main.py` para arrancar el servidor Uvicorn con recarga en caliente (auto-reload):
   ```bash
   python main.py
   ```
3. El backend se levantará y estará disponible en `http://localhost:8000`.

---

## Documentación Interactiva (Swagger UI)

Una vez iniciado el servidor backend, puedes acceder a la documentación completa e interactiva de todos los endpoints disponibles:
* **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
* **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

Desde allí puedes probar peticiones en tiempo real (`GET`, `POST`, `PUT`, `DELETE`) para proveedores, pedidos, inventario e inicio de sesión.
