"""
API REST Externa con FastAPI que se conecta a Odoo v18
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import logging

from config import get_settings
from models import (
    MarcaVehiculoCreate, MarcaVehiculoUpdate, MarcaVehiculoResponse,
    PersonaCreate, PersonaUpdate, PersonaResponse,
    VehiculoCreate, VehiculoUpdate, VehiculoResponse,
    PropietarioAdd, MessageResponse
)
from odoo_client import get_odoo_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

settings = get_settings()

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint."""
    return {
        "status": "ok",
        "message": "API REST - Gestión de Vehículos (Odoo)",
        "version": settings.api_version,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/api/marcas", response_model=List[MarcaVehiculoResponse], tags=["Marcas"])
async def listar_marcas():
    """Listar todas las marcas de vehículos."""
    try:
        client = get_odoo_client()
        marcas = client.get_marcas()
        return marcas
    except Exception as e:
        logger.error(f"Error al listar marcas: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/marcas/{marca_id}", response_model=MarcaVehiculoResponse, tags=["Marcas"])
async def obtener_marca(marca_id: int):
    """Obtener una marca específica."""
    try:
        client = get_odoo_client()
        marca = client.get_marca(marca_id)
        if not marca:
            raise HTTPException(status_code=404, detail="Marca no encontrada")
        return marca
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al obtener marca {marca_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/marcas", response_model=MarcaVehiculoResponse, status_code=status.HTTP_201_CREATED, tags=["Marcas"])
async def crear_marca(marca: MarcaVehiculoCreate):
    """Crear una nueva marca de vehículo."""
    try:
        client = get_odoo_client()
        marca_id = client.create_marca(marca.model_dump())
        nueva_marca = client.get_marca(marca_id)
        return nueva_marca
    except Exception as e:
        logger.error(f"Error al crear marca: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/api/marcas/{marca_id}", response_model=MarcaVehiculoResponse, tags=["Marcas"])
async def actualizar_marca(marca_id: int, marca: MarcaVehiculoUpdate):
    """Actualizar una marca existente."""
    try:
        client = get_odoo_client()
        # Verificar que existe
        existing = client.get_marca(marca_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Marca no encontrada")
        
        update_data = marca.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(status_code=400, detail="No se proporcionaron datos para actualizar")
        
        client.update_marca(marca_id, update_data)
        marca_actualizada = client.get_marca(marca_id)
        return marca_actualizada
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al actualizar marca {marca_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/api/marcas/{marca_id}", response_model=MessageResponse, tags=["Marcas"])
async def eliminar_marca(marca_id: int):
    """Eliminar una marca."""
    try:
        client = get_odoo_client()
        existing = client.get_marca(marca_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Marca no encontrada")
        
        client.delete_marca(marca_id)
        return {"message": "Marca eliminada exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al eliminar marca {marca_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== PERSONAS ====================

@app.get("/api/personas", response_model=List[PersonaResponse], tags=["Personas"])
async def listar_personas():
    """Listar todas las personas."""
    try:
        client = get_odoo_client()
        personas = client.get_personas()
        return personas
    except Exception as e:
        logger.error(f"Error al listar personas: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/personas/{persona_id}", response_model=PersonaResponse, tags=["Personas"])
async def obtener_persona(persona_id: int):
    """Obtener una persona específica."""
    try:
        client = get_odoo_client()
        persona = client.get_persona(persona_id)
        if not persona:
            raise HTTPException(status_code=404, detail="Persona no encontrada")
        return persona
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al obtener persona {persona_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/personas", response_model=PersonaResponse, status_code=status.HTTP_201_CREATED, tags=["Personas"])
async def crear_persona(persona: PersonaCreate):
    """Crear una nueva persona."""
    try:
        client = get_odoo_client()
        persona_id = client.create_persona(persona.model_dump())
        nueva_persona = client.get_persona(persona_id)
        return nueva_persona
    except Exception as e:
        logger.error(f"Error al crear persona: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/api/personas/{persona_id}", response_model=PersonaResponse, tags=["Personas"])
async def actualizar_persona(persona_id: int, persona: PersonaUpdate):
    """Actualizar una persona existente."""
    try:
        client = get_odoo_client()
        # Verificar que existe
        existing = client.get_persona(persona_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Persona no encontrada")
        
        # Actualizar solo campos proporcionados
        update_data = persona.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(status_code=400, detail="No se proporcionaron datos para actualizar")
        
        client.update_persona(persona_id, update_data)
        persona_actualizada = client.get_persona(persona_id)
        return persona_actualizada
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al actualizar persona {persona_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/api/personas/{persona_id}", response_model=MessageResponse, tags=["Personas"])
async def eliminar_persona(persona_id: int):
    """Eliminar una persona."""
    try:
        client = get_odoo_client()
        # Verificar que existe
        existing = client.get_persona(persona_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Persona no encontrada")
        
        client.delete_persona(persona_id)
        return {"message": "Persona eliminada exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al eliminar persona {persona_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== VEHÍCULOS ====================

@app.get("/api/vehiculos", response_model=List[VehiculoResponse], tags=["Vehículos"])
async def listar_vehiculos():
    """Listar todos los vehículos."""
    try:
        client = get_odoo_client()
        vehiculos = client.get_vehiculos()
        return vehiculos
    except Exception as e:
        logger.error(f"Error al listar vehículos: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/vehiculos/{vehiculo_id}", response_model=VehiculoResponse, tags=["Vehículos"])
async def obtener_vehiculo(vehiculo_id: int):
    """Obtener un vehículo específico."""
    try:
        client = get_odoo_client()
        vehiculo = client.get_vehiculo(vehiculo_id)
        if not vehiculo:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        return vehiculo
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al obtener vehículo {vehiculo_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/vehiculos", response_model=VehiculoResponse, status_code=status.HTTP_201_CREATED, tags=["Vehículos"])
async def crear_vehiculo(vehiculo: VehiculoCreate):
    """Crear un nuevo vehículo."""
    try:
        client = get_odoo_client()
        vehiculo_id = client.create_vehiculo(vehiculo.model_dump())
        nuevo_vehiculo = client.get_vehiculo(vehiculo_id)
        return nuevo_vehiculo
    except Exception as e:
        logger.error(f"Error al crear vehículo: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/api/vehiculos/{vehiculo_id}", response_model=VehiculoResponse, tags=["Vehículos"])
async def actualizar_vehiculo(vehiculo_id: int, vehiculo: VehiculoUpdate):
    """Actualizar un vehículo existente."""
    try:
        client = get_odoo_client()
        # Verificar que existe
        existing = client.get_vehiculo(vehiculo_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        
        # Actualizar solo campos proporcionados
        update_data = vehiculo.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(status_code=400, detail="No se proporcionaron datos para actualizar")
        
        client.update_vehiculo(vehiculo_id, update_data)
        vehiculo_actualizado = client.get_vehiculo(vehiculo_id)
        return vehiculo_actualizado
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al actualizar vehículo {vehiculo_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/api/vehiculos/{vehiculo_id}", response_model=MessageResponse, tags=["Vehículos"])
async def eliminar_vehiculo(vehiculo_id: int):
    """Eliminar un vehículo."""
    try:
        client = get_odoo_client()
        # Verificar que existe
        existing = client.get_vehiculo(vehiculo_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        
        client.delete_vehiculo(vehiculo_id)
        return {"message": "Vehículo eliminado exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al eliminar vehículo {vehiculo_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== PROPIETARIOS ====================

@app.post("/api/vehiculos/{vehiculo_id}/propietarios", response_model=MessageResponse, tags=["Vehículos"])
async def agregar_propietario(vehiculo_id: int, data: PropietarioAdd):
    """Agregar un propietario a un vehículo."""
    try:
        client = get_odoo_client()
        # Verificar que existe el vehículo
        vehiculo = client.get_vehiculo(vehiculo_id)
        if not vehiculo:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        
        # Verificar que existe la persona
        persona = client.get_persona(data.persona_id)
        if not persona:
            raise HTTPException(status_code=404, detail="Persona no encontrada")
        
        # Verificar que no sea ya propietario
        if data.persona_id in vehiculo.get('propietario_ids', []):
            raise HTTPException(status_code=400, detail="Esta persona ya es propietaria del vehículo")
        
        client.add_propietario(vehiculo_id, data.persona_id)
        return {"message": "Propietario agregado exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al agregar propietario: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/api/vehiculos/{vehiculo_id}/propietarios/{persona_id}", response_model=MessageResponse, tags=["Vehículos"])
async def remover_propietario(vehiculo_id: int, persona_id: int):
    """Remover un propietario de un vehículo."""
    try:
        client = get_odoo_client()
        # Verificar que existe el vehículo
        vehiculo = client.get_vehiculo(vehiculo_id)
        if not vehiculo:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        
        # Verificar que la persona sea propietaria
        if persona_id not in vehiculo.get('propietario_ids', []):
            raise HTTPException(status_code=400, detail="Esta persona no es propietaria del vehículo")
        
        client.remove_propietario(vehiculo_id, persona_id)
        return {"message": "Propietario removido exitosamente"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error al remover propietario: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
