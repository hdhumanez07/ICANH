Administración Django
=====================

Este módulo contiene las configuraciones del panel de administración de Django.

.. automodule:: api.admin
   :members:
   :undoc-members:
   :show-inheritance:

Clases de Administración
-------------------------

MarcaVehiculoAdmin
^^^^^^^^^^^^^^^^^^

.. autoclass:: api.admin.MarcaVehiculoAdmin
   :members:
   :undoc-members:
   :show-inheritance:

   Configuración del panel admin para MarcaVehiculo.

   **Características:**

   * Lista de campos mostrados: nombre_marca, pais, created_at
   * Campo de búsqueda: nombre_marca, pais
   * Filtros laterales: created_at
   * Solo lectura: created_at, updated_at

PersonaAdmin
^^^^^^^^^^^^

.. autoclass:: api.admin.PersonaAdmin
   :members:
   :undoc-members:
   :show-inheritance:

   Configuración del panel admin para Persona.

   **Características:**

   * Lista de campos mostrados: nombre, cedula, created_at
   * Campo de búsqueda: nombre, cedula
   * Filtros laterales: created_at
   * Solo lectura: created_at, updated_at

VehiculoAdmin
^^^^^^^^^^^^^

.. autoclass:: api.admin.VehiculoAdmin
   :members:
   :undoc-members:
   :show-inheritance:

   Configuración del panel admin para Vehiculo.

   **Características:**

   * Lista de campos mostrados: modelo, marca, numero_puertas, color, created_at
   * Campo de búsqueda: modelo, color
   * Filtros laterales: marca, created_at
   * Solo lectura: created_at, updated_at
   * Inline de propietarios

PersonaVehiculoInline
^^^^^^^^^^^^^^^^^^^^^

.. autoclass:: api.admin.PersonaVehiculoInline
   :members:
   :undoc-members:
   :show-inheritance:

   Inline para gestionar la relación Persona-Vehiculo desde el admin de Vehiculo.

   **Características:**

   * Tipo: TabularInline
   * Modelo: PersonaVehiculo
   * Campos extras: 1
   * Autocomplete: persona
