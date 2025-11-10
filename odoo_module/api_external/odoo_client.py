"""
Cliente XML-RPC para conectarse a Odoo
"""

import xmlrpc.client
from typing import List, Dict, Any, Optional
from config import get_settings


class OdooClient:
    """Cliente para interactuar con Odoo mediante XML-RPC."""
    
    def __init__(self):
        """Inicializa el cliente de Odoo."""
        settings = get_settings()
        self.url = settings.odoo_url
        self.db = settings.odoo_db
        self.username = settings.odoo_username
        self.password = settings.odoo_password
        
        self.common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
        self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
        
        self.uid = None
        self._authenticate()
    
    def _authenticate(self):
        """Autentica con Odoo y obtiene el UID."""
        try:
            self.uid = self.common.authenticate(
                self.db, self.username, self.password, {}
            )
            if not self.uid:
                raise Exception("Autenticación fallida con Odoo")
        except Exception as e:
            raise Exception(f"Error al conectar con Odoo: {str(e)}")
    
    def execute_kw(self, model: str, method: str, args: List = None, kwargs: Dict = None):
        """Ejecuta un método en un modelo de Odoo."""
        args = args or []
        kwargs = kwargs or {}
        
        try:
            return self.models.execute_kw(
                self.db, self.uid, self.password,
                model, method, args, kwargs
            )
        except Exception as e:
            raise Exception(f"Error al ejecutar {method} en {model}: {str(e)}")
    
    def get_marcas(self) -> List[Dict]:
        """Obtiene todas las marcas."""
        marca_ids = self.execute_kw(
            'gestion.vehiculos.marca', 'search', [[]]
        )
        if not marca_ids:
            return []
        
        return self.execute_kw(
            'gestion.vehiculos.marca', 'read',
            [marca_ids],
            {'fields': ['id', 'nombre_marca', 'pais', 'vehiculo_count', 'create_date', 'write_date']}
        )
    
    def get_marca(self, marca_id: int) -> Optional[Dict]:
        """Obtiene una marca por ID."""
        marcas = self.execute_kw(
            'gestion.vehiculos.marca', 'read',
            [[marca_id]],
            {'fields': ['id', 'nombre_marca', 'pais', 'vehiculo_count', 'vehiculo_ids', 'create_date', 'write_date']}
        )
        return marcas[0] if marcas else None
    
    def create_marca(self, data: Dict) -> int:
        """Crea una nueva marca."""
        return self.execute_kw(
            'gestion.vehiculos.marca', 'create',
            [data]
        )
    
    def update_marca(self, marca_id: int, data: Dict) -> bool:
        """Actualiza una marca existente."""
        return self.execute_kw(
            'gestion.vehiculos.marca', 'write',
            [[marca_id], data]
        )
    
    def delete_marca(self, marca_id: int) -> bool:
        """Elimina una marca."""
        return self.execute_kw(
            'gestion.vehiculos.marca', 'unlink',
            [[marca_id]]
        )
    
    def get_personas(self) -> List[Dict]:
        """Obtiene todas las personas."""
        persona_ids = self.execute_kw(
            'gestion.vehiculos.persona', 'search', [[]]
        )
        if not persona_ids:
            return []
        
        return self.execute_kw(
            'gestion.vehiculos.persona', 'read',
            [persona_ids],
            {'fields': ['id', 'nombre', 'cedula', 'vehiculo_count', 'create_date', 'write_date']}
        )
    
    def get_persona(self, persona_id: int) -> Optional[Dict]:
        """Obtiene una persona por ID."""
        personas = self.execute_kw(
            'gestion.vehiculos.persona', 'read',
            [[persona_id]],
            {'fields': ['id', 'nombre', 'cedula', 'vehiculo_count', 'vehiculo_ids', 'create_date', 'write_date']}
        )
        return personas[0] if personas else None
    
    def create_persona(self, data: Dict) -> int:
        """Crea una nueva persona."""
        return self.execute_kw(
            'gestion.vehiculos.persona', 'create',
            [data]
        )
    
    def update_persona(self, persona_id: int, data: Dict) -> bool:
        """Actualiza una persona existente."""
        return self.execute_kw(
            'gestion.vehiculos.persona', 'write',
            [[persona_id], data]
        )
    
    def delete_persona(self, persona_id: int) -> bool:
        """Elimina una persona."""
        return self.execute_kw(
            'gestion.vehiculos.persona', 'unlink',
            [[persona_id]]
        )
    
    # ==================== VEHÍCULOS ====================
    
    def get_vehiculos(self) -> List[Dict]:
        """Obtiene todos los vehículos."""
        vehiculo_ids = self.execute_kw(
            'gestion.vehiculos.vehiculo', 'search', [[]]
        )
        if not vehiculo_ids:
            return []
        
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'read',
            [vehiculo_ids],
            {'fields': ['id', 'modelo', 'marca_id', 'marca_nombre', 'numero_puertas', 'color', 'propietario_count', 'create_date', 'write_date']}
        )
    
    def get_vehiculo(self, vehiculo_id: int) -> Optional[Dict]:
        """Obtiene un vehículo por ID."""
        vehiculos = self.execute_kw(
            'gestion.vehiculos.vehiculo', 'read',
            [[vehiculo_id]],
            {'fields': ['id', 'modelo', 'marca_id', 'marca_nombre', 'numero_puertas', 'color', 'propietario_ids', 'propietario_count', 'create_date', 'write_date']}
        )
        return vehiculos[0] if vehiculos else None
    
    def create_vehiculo(self, data: Dict) -> int:
        """Crea un nuevo vehículo."""
        if 'propietario_ids' in data:
            data['propietario_ids'] = [(6, 0, data['propietario_ids'])]
        
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'create',
            [data]
        )
    
    def update_vehiculo(self, vehiculo_id: int, data: Dict) -> bool:
        """Actualiza un vehículo existente."""
        if 'propietario_ids' in data:
            data['propietario_ids'] = [(6, 0, data['propietario_ids'])]
        
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'write',
            [[vehiculo_id], data]
        )
    
    def delete_vehiculo(self, vehiculo_id: int) -> bool:
        """Elimina un vehículo."""
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'unlink',
            [[vehiculo_id]]
        )
    
    def add_propietario(self, vehiculo_id: int, persona_id: int) -> bool:
        """Agrega un propietario a un vehículo."""
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'write',
            [[vehiculo_id], {'propietario_ids': [(4, persona_id)]}]
        )
    
    def remove_propietario(self, vehiculo_id: int, persona_id: int) -> bool:
        """Remueve un propietario de un vehículo."""
        return self.execute_kw(
            'gestion.vehiculos.vehiculo', 'write',
            [[vehiculo_id], {'propietario_ids': [(3, persona_id)]}]
        )


_odoo_client = None


def get_odoo_client() -> OdooClient:
    """Obtiene la instancia del cliente de Odoo (singleton)."""
    global _odoo_client
    if _odoo_client is None:
        _odoo_client = OdooClient()
    return _odoo_client
