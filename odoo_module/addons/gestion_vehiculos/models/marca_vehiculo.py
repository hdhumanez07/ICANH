# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class MarcaVehiculo(models.Model):
    """
    Modelo para gestionar marcas de vehículos con país de origen.
    
    Atributos:
        nombre_marca (Char): Nombre único de la marca
        pais (Char): País de origen de la marca
        vehiculo_ids (One2many): Vehículos asociados a esta marca
    """
    _name = 'gestion.vehiculos.marca'
    _description = 'Marca de Vehículo'
    _order = 'nombre_marca'
    _rec_name = 'nombre_marca'
    
    # Campos básicos
    nombre_marca = fields.Char(
        string='Nombre de Marca',
        required=True,
        index=True,
        help='Nombre de la marca de vehículo (debe ser único)'
    )
    
    pais = fields.Char(
        string='País de Origen',
        required=True,
        help='País donde se originó la marca'
    )
    
    # Relaciones
    vehiculo_ids = fields.One2many(
        comodel_name='gestion.vehiculos.vehiculo',
        inverse_name='marca_id',
        string='Vehículos',
        help='Vehículos de esta marca'
    )
    
    # Campos computados
    vehiculo_count = fields.Integer(
        string='Número de Vehículos',
        compute='_compute_vehiculo_count',
        store=True
    )
    
    # Campos de auditoría (automáticos en Odoo)
    create_date = fields.Datetime(string='Fecha de Creación', readonly=True)
    write_date = fields.Datetime(string='Última Actualización', readonly=True)
    
    # Restricciones SQL
    _sql_constraints = [
        ('nombre_marca_unique', 'UNIQUE(nombre_marca)', 
         'El nombre de la marca debe ser único. Esta marca ya existe.'),
    ]
    
    @api.depends('vehiculo_ids')
    def _compute_vehiculo_count(self):
        """Calcula el número de vehículos asociados a la marca."""
        for record in self:
            record.vehiculo_count = len(record.vehiculo_ids)
    
    @api.constrains('nombre_marca')
    def _check_nombre_marca(self):
        """Valida que el nombre de la marca no esté vacío."""
        for record in self:
            if not record.nombre_marca or not record.nombre_marca.strip():
                raise ValidationError('El nombre de la marca no puede estar vacío.')
    
    @api.constrains('pais')
    def _check_pais(self):
        """Valida que el país no esté vacío."""
        for record in self:
            if not record.pais or not record.pais.strip():
                raise ValidationError('El país no puede estar vacío.')
    
    def name_get(self):
        """
        Personaliza la representación del nombre del registro.
        Muestra: "Nombre Marca (País)"
        """
        result = []
        for record in self:
            name = f"{record.nombre_marca} ({record.pais})"
            result.append((record.id, name))
        return result
    
    @api.model
    def _name_search(self, name, args=None, operator='ilike', limit=100, name_get_uid=None):
        """Permite buscar por nombre de marca o país."""
        args = args or []
        domain = []
        if name:
            domain = ['|', ('nombre_marca', operator, name), ('pais', operator, name)]
        return self._search(domain + args, limit=limit, access_rights_uid=name_get_uid)
