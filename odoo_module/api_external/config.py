# -*- coding: utf-8 -*-
"""
Configuración de la API Externa FastAPI
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configuración de la aplicación."""
    
    # Odoo
    odoo_url: str = "http://localhost:8069"
    odoo_db: str = "vehiculos_db"
    odoo_username: str = "admin@icanh.com"
    odoo_password: str = "admin"
    
    # FastAPI
    api_title: str = "API REST - Gestión de Vehículos (Odoo)"
    api_version: str = "1.0.0"
    api_description: str = "API REST externa que se conecta a Odoo mediante XML-RPC"
    
    # Seguridad
    api_secret_key: str = "your-secret-key-here"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Obtiene la configuración de la aplicación (cacheada)."""
    return Settings()
