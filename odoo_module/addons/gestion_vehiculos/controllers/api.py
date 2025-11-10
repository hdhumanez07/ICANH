# -*- coding: utf-8 -*-

import json
import logging
from odoo import http
from odoo.http import request, Response

_logger = logging.getLogger(__name__)


class GestionVehiculosAPI(http.Controller):
    """
    Controlador API REST para el módulo de Gestión de Vehículos.
    
    Endpoints:
        - GET/POST /api/v1/marcas
        - GET/PUT/DELETE /api/v1/marcas/<id>
        - GET/POST /api/v1/personas
        - GET/PUT/DELETE /api/v1/personas/<id>
        - GET/POST /api/v1/vehiculos
        - GET/PUT/DELETE /api/v1/vehiculos/<id>
        - POST /api/v1/vehiculos/<id>/propietarios
        - DELETE /api/v1/vehiculos/<id>/propietarios/<persona_id>
    """
    
    def _json_response(self, data, status=200):
        """Helper para crear respuestas JSON."""
        return Response(
            json.dumps(data, ensure_ascii=False, indent=2),
            status=status,
            mimetype='application/json',
            headers=[('Content-Type', 'application/json; charset=utf-8')]
        )
    
    def _error_response(self, message, status=400):
        """Helper para crear respuestas de error."""
        return self._json_response({'error': message}, status=status)
    
    # ==================== MARCAS DE VEHÍCULOS ====================
    
    @http.route('/api/v1/marcas', type='http', auth='user', methods=['GET'], csrf=False)
    def get_marcas(self, **kwargs):
        """Listar todas las marcas de vehículos."""
        try:
            marcas = request.env['gestion.vehiculos.marca'].search([])
            data = []
            for marca in marcas:
                data.append({
                    'id': marca.id,
                    'nombre_marca': marca.nombre_marca,
                    'pais': marca.pais,
                    'vehiculo_count': marca.vehiculo_count,
                    'created_at': marca.create_date.isoformat() if marca.create_date else None,
                    'updated_at': marca.write_date.isoformat() if marca.write_date else None,
                })
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener marcas: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/marcas/<int:marca_id>', type='http', auth='user', methods=['GET'], csrf=False)
    def get_marca(self, marca_id, **kwargs):
        """Obtener una marca específica."""
        try:
            marca = request.env['gestion.vehiculos.marca'].browse(marca_id)
            if not marca.exists():
                return self._error_response('Marca no encontrada', 404)
            
            data = {
                'id': marca.id,
                'nombre_marca': marca.nombre_marca,
                'pais': marca.pais,
                'vehiculo_count': marca.vehiculo_count,
                'vehiculos': [{'id': v.id, 'modelo': v.modelo} for v in marca.vehiculo_ids],
                'created_at': marca.create_date.isoformat() if marca.create_date else None,
                'updated_at': marca.write_date.isoformat() if marca.write_date else None,
            }
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener marca {marca_id}: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/marcas', type='json', auth='user', methods=['POST'], csrf=False)
    def create_marca(self, **kwargs):
        """Crear una nueva marca."""
        try:
            data = request.jsonrequest
            marca = request.env['gestion.vehiculos.marca'].create({
                'nombre_marca': data.get('nombre_marca'),
                'pais': data.get('pais'),
            })
            return {
                'success': True,
                'data': {
                    'id': marca.id,
                    'nombre_marca': marca.nombre_marca,
                    'pais': marca.pais,
                }
            }
        except Exception as e:
            _logger.error(f"Error al crear marca: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/marcas/<int:marca_id>', type='json', auth='user', methods=['PUT'], csrf=False)
    def update_marca(self, marca_id, **kwargs):
        """Actualizar una marca existente."""
        try:
            marca = request.env['gestion.vehiculos.marca'].browse(marca_id)
            if not marca.exists():
                return {'success': False, 'error': 'Marca no encontrada'}
            
            data = request.jsonrequest
            marca.write({
                'nombre_marca': data.get('nombre_marca', marca.nombre_marca),
                'pais': data.get('pais', marca.pais),
            })
            return {
                'success': True,
                'data': {
                    'id': marca.id,
                    'nombre_marca': marca.nombre_marca,
                    'pais': marca.pais,
                }
            }
        except Exception as e:
            _logger.error(f"Error al actualizar marca {marca_id}: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/marcas/<int:marca_id>', type='json', auth='user', methods=['DELETE'], csrf=False)
    def delete_marca(self, marca_id, **kwargs):
        """Eliminar una marca."""
        try:
            marca = request.env['gestion.vehiculos.marca'].browse(marca_id)
            if not marca.exists():
                return {'success': False, 'error': 'Marca no encontrada'}
            
            marca.unlink()
            return {'success': True, 'message': 'Marca eliminada exitosamente'}
        except Exception as e:
            _logger.error(f"Error al eliminar marca {marca_id}: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    # ==================== PERSONAS ====================
    
    @http.route('/api/v1/personas', type='http', auth='user', methods=['GET'], csrf=False)
    def get_personas(self, **kwargs):
        """Listar todas las personas."""
        try:
            personas = request.env['gestion.vehiculos.persona'].search([])
            data = []
            for persona in personas:
                data.append({
                    'id': persona.id,
                    'nombre': persona.nombre,
                    'cedula': persona.cedula,
                    'vehiculo_count': persona.vehiculo_count,
                    'created_at': persona.create_date.isoformat() if persona.create_date else None,
                    'updated_at': persona.write_date.isoformat() if persona.write_date else None,
                })
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener personas: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/personas/<int:persona_id>', type='http', auth='user', methods=['GET'], csrf=False)
    def get_persona(self, persona_id, **kwargs):
        """Obtener una persona específica."""
        try:
            persona = request.env['gestion.vehiculos.persona'].browse(persona_id)
            if not persona.exists():
                return self._error_response('Persona no encontrada', 404)
            
            data = {
                'id': persona.id,
                'nombre': persona.nombre,
                'cedula': persona.cedula,
                'vehiculo_count': persona.vehiculo_count,
                'vehiculos': [{'id': v.id, 'modelo': v.modelo} for v in persona.vehiculo_ids],
                'created_at': persona.create_date.isoformat() if persona.create_date else None,
                'updated_at': persona.write_date.isoformat() if persona.write_date else None,
            }
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener persona {persona_id}: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/personas', type='json', auth='user', methods=['POST'], csrf=False)
    def create_persona(self, **kwargs):
        """Crear una nueva persona."""
        try:
            data = request.jsonrequest
            persona = request.env['gestion.vehiculos.persona'].create({
                'nombre': data.get('nombre'),
                'cedula': data.get('cedula'),
            })
            return {
                'success': True,
                'data': {
                    'id': persona.id,
                    'nombre': persona.nombre,
                    'cedula': persona.cedula,
                }
            }
        except Exception as e:
            _logger.error(f"Error al crear persona: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/personas/<int:persona_id>', type='json', auth='user', methods=['PUT'], csrf=False)
    def update_persona(self, persona_id, **kwargs):
        """Actualizar una persona existente."""
        try:
            persona = request.env['gestion.vehiculos.persona'].browse(persona_id)
            if not persona.exists():
                return {'success': False, 'error': 'Persona no encontrada'}
            
            data = request.jsonrequest
            persona.write({
                'nombre': data.get('nombre', persona.nombre),
                'cedula': data.get('cedula', persona.cedula),
            })
            return {
                'success': True,
                'data': {
                    'id': persona.id,
                    'nombre': persona.nombre,
                    'cedula': persona.cedula,
                }
            }
        except Exception as e:
            _logger.error(f"Error al actualizar persona {persona_id}: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/personas/<int:persona_id>', type='json', auth='user', methods=['DELETE'], csrf=False)
    def delete_persona(self, persona_id, **kwargs):
        """Eliminar una persona."""
        try:
            persona = request.env['gestion.vehiculos.persona'].browse(persona_id)
            if not persona.exists():
                return {'success': False, 'error': 'Persona no encontrada'}
            
            persona.unlink()
            return {'success': True, 'message': 'Persona eliminada exitosamente'}
        except Exception as e:
            _logger.error(f"Error al eliminar persona {persona_id}: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    # ==================== VEHÍCULOS ====================
    
    @http.route('/api/v1/vehiculos', type='http', auth='user', methods=['GET'], csrf=False)
    def get_vehiculos(self, **kwargs):
        """Listar todos los vehículos."""
        try:
            vehiculos = request.env['gestion.vehiculos.vehiculo'].search([])
            data = []
            for vehiculo in vehiculos:
                data.append({
                    'id': vehiculo.id,
                    'modelo': vehiculo.modelo,
                    'marca_id': vehiculo.marca_id.id,
                    'marca_nombre': vehiculo.marca_nombre,
                    'numero_puertas': vehiculo.numero_puertas,
                    'color': vehiculo.color,
                    'propietario_count': vehiculo.propietario_count,
                    'created_at': vehiculo.create_date.isoformat() if vehiculo.create_date else None,
                    'updated_at': vehiculo.write_date.isoformat() if vehiculo.write_date else None,
                })
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener vehículos: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/vehiculos/<int:vehiculo_id>', type='http', auth='user', methods=['GET'], csrf=False)
    def get_vehiculo(self, vehiculo_id, **kwargs):
        """Obtener un vehículo específico."""
        try:
            vehiculo = request.env['gestion.vehiculos.vehiculo'].browse(vehiculo_id)
            if not vehiculo.exists():
                return self._error_response('Vehículo no encontrado', 404)
            
            data = {
                'id': vehiculo.id,
                'modelo': vehiculo.modelo,
                'marca': {
                    'id': vehiculo.marca_id.id,
                    'nombre_marca': vehiculo.marca_nombre,
                    'pais': vehiculo.marca_pais,
                },
                'numero_puertas': vehiculo.numero_puertas,
                'color': vehiculo.color,
                'propietarios': [
                    {'id': p.id, 'nombre': p.nombre, 'cedula': p.cedula}
                    for p in vehiculo.propietario_ids
                ],
                'created_at': vehiculo.create_date.isoformat() if vehiculo.create_date else None,
                'updated_at': vehiculo.write_date.isoformat() if vehiculo.write_date else None,
            }
            return self._json_response({'data': data})
        except Exception as e:
            _logger.error(f"Error al obtener vehículo {vehiculo_id}: {str(e)}")
            return self._error_response(str(e), 500)
    
    @http.route('/api/v1/vehiculos', type='json', auth='user', methods=['POST'], csrf=False)
    def create_vehiculo(self, **kwargs):
        """Crear un nuevo vehículo."""
        try:
            data = request.jsonrequest
            vehiculo = request.env['gestion.vehiculos.vehiculo'].create({
                'modelo': data.get('modelo'),
                'marca_id': data.get('marca_id'),
                'numero_puertas': data.get('numero_puertas'),
                'color': data.get('color'),
                'propietario_ids': [(6, 0, data.get('propietario_ids', []))],
            })
            return {
                'success': True,
                'data': {
                    'id': vehiculo.id,
                    'modelo': vehiculo.modelo,
                    'marca_id': vehiculo.marca_id.id,
                    'numero_puertas': vehiculo.numero_puertas,
                    'color': vehiculo.color,
                }
            }
        except Exception as e:
            _logger.error(f"Error al crear vehículo: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/vehiculos/<int:vehiculo_id>/propietarios', type='json', auth='user', methods=['POST'], csrf=False)
    def add_propietario(self, vehiculo_id, **kwargs):
        """Agregar un propietario a un vehículo."""
        try:
            vehiculo = request.env['gestion.vehiculos.vehiculo'].browse(vehiculo_id)
            if not vehiculo.exists():
                return {'success': False, 'error': 'Vehículo no encontrado'}
            
            data = request.jsonrequest
            persona_id = data.get('persona_id')
            
            if persona_id in vehiculo.propietario_ids.ids:
                return {'success': False, 'error': 'Esta persona ya es propietaria del vehículo'}
            
            vehiculo.write({'propietario_ids': [(4, persona_id)]})
            return {'success': True, 'message': 'Propietario agregado exitosamente'}
        except Exception as e:
            _logger.error(f"Error al agregar propietario: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @http.route('/api/v1/vehiculos/<int:vehiculo_id>/propietarios/<int:persona_id>', type='json', auth='user', methods=['DELETE'], csrf=False)
    def remove_propietario(self, vehiculo_id, persona_id, **kwargs):
        """Remover un propietario de un vehículo."""
        try:
            vehiculo = request.env['gestion.vehiculos.vehiculo'].browse(vehiculo_id)
            if not vehiculo.exists():
                return {'success': False, 'error': 'Vehículo no encontrado'}
            
            if persona_id not in vehiculo.propietario_ids.ids:
                return {'success': False, 'error': 'Esta persona no es propietaria del vehículo'}
            
            vehiculo.write({'propietario_ids': [(3, persona_id)]})
            return {'success': True, 'message': 'Propietario removido exitosamente'}
        except Exception as e:
            _logger.error(f"Error al remover propietario: {str(e)}")
            return {'success': False, 'error': str(e)}
