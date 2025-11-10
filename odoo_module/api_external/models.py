"""
Modelos Pydantic para la API FastAPI
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class MarcaVehiculoBase(BaseModel):
    """Esquema base para MarcaVehiculo."""
    nombre_marca: str = Field(..., min_length=1, max_length=100, description="Nombre de la marca")
    pais: str = Field(..., min_length=1, max_length=100, description="País de origen")


class MarcaVehiculoCreate(MarcaVehiculoBase):
    """Esquema para crear MarcaVehiculo."""
    pass


class MarcaVehiculoUpdate(BaseModel):
    """Esquema para actualizar MarcaVehiculo."""
    nombre_marca: Optional[str] = Field(None, min_length=1, max_length=100)
    pais: Optional[str] = Field(None, min_length=1, max_length=100)


class MarcaVehiculoResponse(MarcaVehiculoBase):
    """Esquema de respuesta para MarcaVehiculo."""
    id: int
    vehiculo_count: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class PersonaBase(BaseModel):
    """Esquema base para Persona."""
    nombre: str = Field(..., min_length=1, max_length=100, description="Nombre completo")
    cedula: str = Field(..., min_length=1, max_length=20, description="Número de cédula")


class PersonaCreate(PersonaBase):
    """Esquema para crear Persona."""
    pass


class PersonaUpdate(BaseModel):
    """Esquema para actualizar Persona."""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    cedula: Optional[str] = Field(None, min_length=1, max_length=20)


class PersonaResponse(PersonaBase):
    """Esquema de respuesta para Persona."""
    id: int
    vehiculo_count: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class VehiculoBase(BaseModel):
    """Esquema base para Vehiculo."""
    modelo: str = Field(..., min_length=1, max_length=100, description="Modelo del vehículo")
    marca_id: int = Field(..., gt=0, description="ID de la marca")
    numero_puertas: int = Field(..., gt=0, le=10, description="Número de puertas")
    color: str = Field(..., min_length=1, max_length=50, description="Color del vehículo")


class VehiculoCreate(VehiculoBase):
    """Esquema para crear Vehiculo."""
    propietario_ids: List[int] = Field(default=[], description="IDs de propietarios")


class VehiculoUpdate(BaseModel):
    """Esquema para actualizar Vehiculo."""
    modelo: Optional[str] = Field(None, min_length=1, max_length=100)
    marca_id: Optional[int] = Field(None, gt=0)
    numero_puertas: Optional[int] = Field(None, gt=0, le=10)
    color: Optional[str] = Field(None, min_length=1, max_length=50)


class VehiculoResponse(VehiculoBase):
    """Esquema de respuesta para Vehiculo."""
    id: int
    marca_nombre: str
    propietario_count: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class PropietarioAdd(BaseModel):
    """Esquema para agregar propietario."""
    persona_id: int = Field(..., gt=0, description="ID de la persona")


class MessageResponse(BaseModel):
    """Esquema de respuesta con mensaje."""
    message: str
