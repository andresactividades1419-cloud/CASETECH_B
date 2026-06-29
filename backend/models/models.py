from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    correo = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    rol = Column(String(30), default="ADMINISTRADOR")
    estado = Column(String(20), default="ACTIVO")  # estado_usuario ENUM ('ACTIVO', 'INACTIVO')
    fecha_registro = Column(DateTime, default=datetime.utcnow)

class Proveedor(Base):
    __tablename__ = "proveedores"

    id = Column(Integer, primary_key=True, index=True)
    nit = Column(String(20), unique=True, nullable=False)
    razon_social = Column(String(150), nullable=False)
    nombre_contacto = Column(String(100), nullable=False)
    telefono = Column(String(20), nullable=False)
    correo = Column(String(100), nullable=False)
    direccion = Column(String(200), nullable=False)
    estado = Column(String(20), default="ACTIVO")  # estado_proveedor ENUM ('ACTIVO', 'INACTIVO')
    fecha_registro = Column(DateTime, default=datetime.utcnow)

    # Relación de uno a muchos con Pedidos
    pedidos = relationship("Pedido", back_populates="proveedor")

class Material(Base):
    __tablename__ = "materiales"

    id = Column(Integer, primary_key=True, index=True)
    nombre_material = Column(String(100), unique=True, nullable=False)
    categoria = Column(String(50), nullable=False)
    unidad_medida = Column(String(20), nullable=False)
    cantidad_disponible = Column(Numeric(10, 2), default=0.00)
    stock_minimo = Column(Numeric(10, 2), default=0.00)
    ultima_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class AjusteInventario(Base):
    __tablename__ = "ajustes_inventario"

    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("materiales.id", ondelete="RESTRICT"), nullable=False)
    cantidad_anterior = Column(Numeric(10, 2), nullable=False)
    cantidad_nueva = Column(Numeric(10, 2), nullable=False)
    tipo_ajuste = Column(String(30), nullable=False)  # 'AJUSTE FISICO', 'REGISTRO DE INGRESO'
    observaciones = Column(Text, nullable=False)
    fecha_ajuste = Column(DateTime, default=datetime.utcnow)

    # Relación con Material
    material = relationship("Material")

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    numero_pedido = Column(String(50), unique=True, nullable=False)
    proveedor_id = Column(Integer, ForeignKey("proveedores.id", ondelete="RESTRICT"), nullable=False)
    tipo_caseton = Column(String(100), nullable=False)
    cantidad_casetones = Column(Integer, nullable=False)
    estado_actual = Column(String(30), default="Pendiente")  # estado_pedido ENUM
    observaciones = Column(Text)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)

    # Relaciones
    proveedor = relationship("Proveedor", back_populates="pedidos")
    detalles = relationship("DetallePedido", back_populates="pedido", cascade="all, delete-orphan")

class DetallePedido(Base):
    __tablename__ = "detalle_pedidos"

    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id", ondelete="CASCADE"), nullable=False)
    material_id = Column(Integer, ForeignKey("materiales.id", ondelete="RESTRICT"), nullable=False)
    cantidad_solicitada = Column(Numeric(10, 2), nullable=False)

    # Relaciones
    pedido = relationship("Pedido", back_populates="detalles")
    material = relationship("Material")

# Modelo de SQLAlchemy para mapear la vista de base de datos
class VistaAlertaStock(Base):
    __tablename__ = "vista_alertas_stock"

    # Indicamos que es una tabla mapeada de solo lectura (View)
    # SQLAlchemy requiere que se defina al menos una clave primaria, usamos id del material
    id = Column(Integer, primary_key=True)
    nombre_material = Column(String(100))
    cantidad_disponible = Column(Numeric(10, 2))
    stock_minimo = Column(Numeric(10, 2))
    requiere_reabastecimiento = Column(Boolean)
