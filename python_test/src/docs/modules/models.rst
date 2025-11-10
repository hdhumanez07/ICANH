Modelos de Datos
================

Este módulo contiene todos los modelos de la aplicación.

.. automodule:: api.models
   :members:
   :undoc-members:
   :show-inheritance:

MarcaVehiculo
-------------

.. autoclass:: api.models.MarcaVehiculo
   :members:
   :undoc-members:
   :show-inheritance:

   Modelo que representa una marca de vehículo.

   **Campos:**

   * ``nombre_marca`` (CharField): Nombre único de la marca
   * ``pais`` (CharField): País de origen de la marca
   * ``created_at`` (DateTimeField): Fecha de creación
   * ``updated_at`` (DateTimeField): Fecha de última actualización

   **Relaciones:**

   * ``vehiculos`` (reverse ForeignKey): Vehículos de esta marca

Persona
-------

.. autoclass:: api.models.Persona
   :members:
   :undoc-members:
   :show-inheritance:

   Modelo que representa una persona (propietario de vehículos).

   **Campos:**

   * ``nombre`` (CharField): Nombre de la persona
   * ``cedula`` (CharField): Cédula única de identificación
   * ``created_at`` (DateTimeField): Fecha de creación
   * ``updated_at`` (DateTimeField): Fecha de última actualización

   **Relaciones:**

   * ``vehiculos`` (ManyToMany): Vehículos de los que es propietario

Vehiculo
--------

.. autoclass:: api.models.Vehiculo
   :members:
   :undoc-members:
   :show-inheritance:

   Modelo que representa un vehículo.

   **Campos:**

   * ``modelo`` (CharField): Modelo del vehículo
   * ``marca`` (ForeignKey): Marca del vehículo
   * ``numero_puertas`` (PositiveIntegerField): Número de puertas
   * ``color`` (CharField): Color del vehículo
   * ``created_at`` (DateTimeField): Fecha de creación
   * ``updated_at`` (DateTimeField): Fecha de última actualización

   **Relaciones:**

   * ``marca`` (ForeignKey): Relación con MarcaVehiculo
   * ``propietarios`` (ManyToMany): Personas propietarias del vehículo

PersonaVehiculo
---------------

.. autoclass:: api.models.PersonaVehiculo
   :members:
   :undoc-members:
   :show-inheritance:

   Modelo intermedio para la relación many-to-many entre Persona y Vehiculo.

   **Campos:**

   * ``persona`` (ForeignKey): Persona propietaria
   * ``vehiculo`` (ForeignKey): Vehículo propiedad
   * ``fecha_asignacion`` (DateTimeField): Fecha de asignación
