Vistas y Endpoints
==================

Este módulo contiene los ViewSets que exponen la API REST.

.. automodule:: api.views
   :members:
   :undoc-members:
   :show-inheritance:

MarcaVehiculoViewSet
--------------------

.. autoclass:: api.views.MarcaVehiculoViewSet
   :members:
   :undoc-members:
   :show-inheritance:

   ViewSet para operaciones CRUD de MarcaVehiculo.

   **Endpoints disponibles:**

   * ``GET /api/marcas/`` - Listar todas las marcas
   * ``POST /api/marcas/`` - Crear nueva marca
   * ``GET /api/marcas/{id}/`` - Obtener detalle de marca
   * ``PUT /api/marcas/{id}/`` - Actualizar marca
   * ``PATCH /api/marcas/{id}/`` - Actualizar parcialmente marca
   * ``DELETE /api/marcas/{id}/`` - Eliminar marca

PersonaViewSet
--------------

.. autoclass:: api.views.PersonaViewSet
   :members:
   :undoc-members:
   :show-inheritance:

   ViewSet para operaciones CRUD de Persona.

   **Endpoints disponibles:**

   * ``GET /api/personas/`` - Listar todas las personas
   * ``POST /api/personas/`` - Crear nueva persona
   * ``GET /api/personas/{id}/`` - Obtener detalle de persona
   * ``PUT /api/personas/{id}/`` - Actualizar persona
   * ``PATCH /api/personas/{id}/`` - Actualizar parcialmente persona
   * ``DELETE /api/personas/{id}/`` - Eliminar persona

VehiculoViewSet
---------------

.. autoclass:: api.views.VehiculoViewSet
   :members:
   :undoc-members:
   :show-inheritance:

   ViewSet para operaciones CRUD de Vehiculo con acciones personalizadas.

   **Endpoints disponibles:**

   * ``GET /api/vehiculos/`` - Listar todos los vehículos
   * ``POST /api/vehiculos/`` - Crear nuevo vehículo
   * ``GET /api/vehiculos/{id}/`` - Obtener detalle de vehículo
   * ``PUT /api/vehiculos/{id}/`` - Actualizar vehículo
   * ``PATCH /api/vehiculos/{id}/`` - Actualizar parcialmente vehículo
   * ``DELETE /api/vehiculos/{id}/`` - Eliminar vehículo
   * ``POST /api/vehiculos/{id}/add_propietario/`` - Agregar propietario
   * ``DELETE /api/vehiculos/{id}/remove_propietario/{persona_id}/`` - Remover propietario

   **Métodos personalizados:**

add_propietario
^^^^^^^^^^^^^^^

.. automethod:: api.views.VehiculoViewSet.add_propietario

   Agrega una persona como propietaria de un vehículo.

   **Parámetros:**
   
   * ``persona_id`` (int): ID de la persona a agregar

   **Respuestas:**

   * 200: Propietario agregado exitosamente
   * 400: Error de validación (propietario ya existe)
   * 404: Persona o vehículo no encontrado

remove_propietario
^^^^^^^^^^^^^^^^^^

.. automethod:: api.views.VehiculoViewSet.remove_propietario

   Remueve una persona como propietaria de un vehículo.

   **Parámetros:**
   
   * ``persona_id`` (int): ID de la persona a remover

   **Respuestas:**

   * 200: Propietario removido exitosamente
   * 404: Relación no encontrada
