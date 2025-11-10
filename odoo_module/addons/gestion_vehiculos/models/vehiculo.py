# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Vehiculo(models.Model):
    """
    Modelo para gestionar vehículos con sus características y propietarios.
    
    Atributos:
        modelo (Char): Modelo del vehículo
        marca_id (Many2one): Marca del vehículo
        numero_puertas (Integer): Número de puertas
        color (Char): Color del vehículo
        propietario_ids (Many2many): Propietarios del vehículo
    """
    _name = 'gestion.vehiculos.vehiculo'
    _description = 'Vehículo'
    _order = 'create_date desc'
    _rec_name = 'modelo'
    
    # Campos básicos
    modelo = fields.Char(
        string='Modelo',
        required=True,
        index=True,
        help='Modelo del vehículo (ej: Corolla 2024, Civic Si)'
    )
    
    marca_id = fields.Many2one(
        comodel_name='gestion.vehiculos.marca',
        string='Marca',
        required=True,
        ondelete='restrict',
        index=True,
        help='Marca del vehículo'
    )
    
    numero_puertas = fields.Integer(
        string='Número de Puertas',
        required=True,
        help='Cantidad de puertas del vehículo'
    )
    
    color = fields.Char(
        string='Color',
        required=True,
        help='Color del vehículo'
    )
    
    # Relaciones
    propietario_ids = fields.Many2many(
        comodel_name='gestion.vehiculos.persona',
        relation='gestion_vehiculos_persona_vehiculo_rel',
        column1='vehiculo_id',
        column2='persona_id',
        string='Propietarios',
        help='Personas propietarias de este vehículo'
    )
    
    # Campos relacionados (para facilitar búsquedas)
    marca_nombre = fields.Char(
        related='marca_id.nombre_marca',
        string='Nombre de Marca',
        store=True,
        readonly=True
    )
    
    marca_pais = fields.Char(
        related='marca_id.pais',
        string='País de la Marca',
        store=True,
        readonly=True
    )
    
    # Campos computados
    propietario_count = fields.Integer(
        string='Número de Propietarios',
        compute='_compute_propietario_count',
        store=True
    )
    
    nombre_completo = fields.Char(
        string='Vehículo',
        compute='_compute_nombre_completo',
        store=True
    )
    
    # Campos de auditoría
    create_date = fields.Datetime(string='Fecha de Creación', readonly=True)
    write_date = fields.Datetime(string='Última Actualización', readonly=True)
    
    @api.depends('propietario_ids')
    def _compute_propietario_count(self):
        """Calcula el número de propietarios del vehículo."""
        for record in self:
            record.propietario_count = len(record.propietario_ids)
    
    @api.depends('marca_id', 'marca_id.nombre_marca', 'modelo')
    def _compute_nombre_completo(self):
        """Genera el nombre completo del vehículo."""
        for record in self:
            if record.marca_id and record.modelo:
                record.nombre_completo = f"{record.marca_id.nombre_marca} {record.modelo}"
            elif record.modelo:
                record.nombre_completo = record.modelo
            else:
                record.nombre_completo = 'Vehículo sin nombre'
    
    @api.constrains('modelo')
    def _check_modelo(self):
        """Valida que el modelo no esté vacío."""
        for record in self:
            if not record.modelo or not record.modelo.strip():
                raise ValidationError('El modelo no puede estar vacío.')
    
    @api.constrains('numero_puertas')
    def _check_numero_puertas(self):
        """Valida que el número de puertas sea positivo y razonable."""
        for record in self:
            if record.numero_puertas <= 0:
                raise ValidationError('El número de puertas debe ser mayor a cero.')
            if record.numero_puertas > 10:
                raise ValidationError('El número de puertas no puede ser mayor a 10.')
    
    @api.constrains('color')
    def _check_color(self):
        """Valida que el color no esté vacío."""
        for record in self:
            if not record.color or not record.color.strip():
                raise ValidationError('El color no puede estar vacío.')
    
    def name_get(self):
        """
        Personaliza la representación del nombre del registro.
        Muestra: "Marca Modelo (Color)"
        """
        result = []
        for record in self:
            if record.marca_id:
                name = f"{record.marca_id.nombre_marca} {record.modelo} ({record.color})"
            else:
                name = f"{record.modelo} ({record.color})"
            result.append((record.id, name))
        return result
    
    @api.model
    def _name_search(self, name, args=None, operator='ilike', limit=100, name_get_uid=None):
        """Permite buscar por modelo, marca o color."""
        args = args or []
        domain = []
        if name:
            domain = [
                '|', '|', '|',
                ('modelo', operator, name),
                ('color', operator, name),
                ('marca_nombre', operator, name),
                ('marca_pais', operator, name)
            ]
        return self._search(domain + args, limit=limit, access_rights_uid=name_get_uid)
    
    def action_add_propietario(self):
        """
        Acción para agregar propietarios desde la interfaz.
        Abre un wizard para seleccionar personas.
        """
        return {
            'name': 'Agregar Propietarios',
            'type': 'ir.actions.act_window',
            'res_model': 'gestion.vehiculos.persona',
            'view_mode': 'tree',
            'target': 'new',
            'domain': [('id', 'not in', self.propietario_ids.ids)],
        }
