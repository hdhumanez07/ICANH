Serializadores
==============

Este módulo contiene los serializadores para la API REST.

.. automodule:: api.serializers
   :members:
   :undoc-members:
   :show-inheritance:

MarcaVehiculoSerializer
-----------------------

.. autoclass:: api.serializers.MarcaVehiculoSerializer
   :members:
   :undoc-members:
   :show-inheritance:

   Serializador para el modelo MarcaVehiculo.

   **Campos incluidos:**

   * id
   * nombre_marca
   * pais
   * created_at
   * updated_at

PersonaSerializer
-----------------

.. autoclass:: api.serializers.PersonaSerializer
   :members:
   :undoc-members:
   :show-inheritance:

   Serializador completo para el modelo Persona.

   **Campos incluidos:**

   * id
   * nombre
   * cedula
   * created_at
   * updated_at

PersonaSimpleSerializer
-----------------------

.. autoclass:: api.serializers.PersonaSimpleSerializer
   :members:
   :undoc-members:
   :show-inheritance:

   Serializador simplificado para Persona, usado en relaciones anidadas.

   **Campos incluidos:**

   * id
   * nombre
   * cedula

VehiculoSerializer
------------------

.. autoclass:: api.serializers.VehiculoSerializer
   :members:
   :undoc-members:
   :show-inheritance:

   Serializador de lectura para el modelo Vehiculo con relaciones expandidas.

   **Campos incluidos:**

   * id
   * modelo
   * marca (objeto completo)
   * marca_nombre (solo nombre)
   * numero_puertas
   * color
   * propietarios (lista de personas)
   * created_at
   * updated_at

VehiculoCreateUpdateSerializer
-------------------------------

.. autoclass:: api.serializers.VehiculoCreateUpdateSerializer
   :members:
   :undoc-members:
   :show-inheritance:

   Serializador para crear y actualizar vehículos.

   **Campos incluidos:**

   * modelo
   * marca (solo ID)
   * numero_puertas
   * color
