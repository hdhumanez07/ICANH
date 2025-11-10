# -*- coding: utf-8 -*-
{
    'name': 'Gestión de Vehículos',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Sistema completo de gestión de vehículos, marcas y propietarios',
    'description': """
        Sistema de Gestión de Vehículos
        ================================
        
        Módulo personalizado para Odoo v18 que permite:
        
        * Gestionar marcas de vehículos con país de origen
        * Registrar personas (propietarios) con cédula única
        * Administrar vehículos con sus características
        * Asignar múltiples propietarios a cada vehículo (Many2many)
        * API REST integrada para operaciones CRUD
        
        Características principales:
        ---------------------------
        - Modelos ORM con relaciones Many2one y Many2many
        - Vistas Tree, Form y Kanban
        - Validaciones de unicidad y campos requeridos
        - Menús organizados en la interfaz de Odoo
        - API REST con controladores nativos
        
        Desarrollado para: ICANH - Prueba Técnica 2025
    """,
    'author': 'ICANH',
    'website': 'https://www.icanh.gov.co',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    'data': [
        # Seguridad
        'security/ir.model.access.csv',
        
        # Vistas (primero las vistas, luego los menús)
        'views/marca_vehiculo_views.xml',
        'views/persona_views.xml',
        'views/vehiculo_views.xml',
        'views/menu_views.xml',  # Debe cargarse al final
        
        # Datos de demostración (opcional)
        # 'data/demo_data.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'images': [],
    'qweb': [],
}
