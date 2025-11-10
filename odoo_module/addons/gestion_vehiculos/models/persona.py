# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Persona(models.Model):
    """
    Modelo para gestionar personas (propietarios de vehículos).
    
    Atributos:
        nombre (Char): Nombre completo de la persona
        cedula (Char): Cédula de identificación única
        vehiculo_ids (Many2many): Vehículos de los que es propietario
    """
    _name = 'gestion.vehiculos.persona'
    _description = 'Persona (Propietario)'
    _order = 'nombre'
    _rec_name = 'nombre'
    
    # Campos básicos
    nombre = fields.Char(
        string='Nombre Completo',
        required=True,
        index=True,
        help='Nombre completo de la persona'
    )
    
    cedula = fields.Char(
        string='Cédula',
        required=True,
        index=True,
        help='Número de cédula de identificación (debe ser único)'
    )
    
    # Relaciones
    vehiculo_ids = fields.Many2many(
        comodel_name='gestion.vehiculos.vehiculo',
        relation='gestion_vehiculos_persona_vehiculo_rel',
        column1='persona_id',
        column2='vehiculo_id',
        string='Vehículos',
        help='Vehículos de los que esta persona es propietaria'
    )
    
    # Campos computados
    vehiculo_count = fields.Integer(
        string='Número de Vehículos',
        compute='_compute_vehiculo_count',
        store=True
    )
    
    # Campos de auditoría
    create_date = fields.Datetime(string='Fecha de Creación', readonly=True)
    write_date = fields.Datetime(string='Última Actualización', readonly=True)
    
    # Restricciones SQL
    _sql_constraints = [
        ('cedula_unique', 'UNIQUE(cedula)', 
         'La cédula debe ser única. Esta cédula ya está registrada.'),
    ]
    
    @api.depends('vehiculo_ids')
    def _compute_vehiculo_count(self):
        """Calcula el número de vehículos asociados a la persona."""
        for record in self:
            record.vehiculo_count = len(record.vehiculo_ids)
    
    @api.constrains('nombre')
    def _check_nombre(self):
        """Valida que el nombre no esté vacío."""
        for record in self:
            if not record.nombre or not record.nombre.strip():
                raise ValidationError('El nombre no puede estar vacío.')
    
    @api.constrains('cedula')
    def _check_cedula(self):
        """Valida que la cédula no esté vacía y tenga formato válido."""
        for record in self:
            if not record.cedula or not record.cedula.strip():
                raise ValidationError('La cédula no puede estar vacía.')
            
            # Validación adicional: solo números y guiones
            if not all(c.isdigit() or c == '-' for c in record.cedula.strip()):
                raise ValidationError('La cédula debe contener solo números y guiones.')
    
    def name_get(self):
        """
        Personaliza la representación del nombre del registro.
        Muestra: "Nombre (Cédula)"
        """
        result = []
        for record in self:
            name = f"{record.nombre} (C.C. {record.cedula})"
            result.append((record.id, name))
        return result
    
    @api.model
    def _name_search(self, name, args=None, operator='ilike', limit=100, name_get_uid=None):
        """Permite buscar por nombre o cédula."""
        args = args or []
        domain = []
        if name:
            domain = ['|', ('nombre', operator, name), ('cedula', operator, name)]
        return self._search(domain + args, limit=limit, access_rights_uid=name_get_uid)
