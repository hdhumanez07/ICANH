"""
Tests de integración para el proyecto de vehículos
"""
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from api.models import MarcaVehiculo, Persona, Vehiculo


class IntegrationTest(TestCase):
    """Tests de integración para flujos completos"""

    def setUp(self):
        """Configuración inicial"""
        self.client = APIClient()

    def test_flujo_completo_vehiculo_con_propietario(self):
        """Test: Flujo completo - Crear marca, persona, vehículo y asignar propietario"""
        
        # 1. Crear marca
        marca_data = {'nombre_marca': 'Nissan', 'pais': 'Japón'}
        marca_response = self.client.post('/api/marcas/', marca_data, format='json')
        self.assertEqual(marca_response.status_code, status.HTTP_201_CREATED)
        marca_id = marca_response.data['id']
        
        # 2. Crear persona
        persona_data = {
            'nombre': 'Ana Martínez',
            'cedula': '555666777'
        }
        persona_response = self.client.post('/api/personas/', persona_data, format='json')
        self.assertEqual(persona_response.status_code, status.HTTP_201_CREATED)
        persona_id = persona_response.data['id']
        
        # 3. Crear vehículo
        vehiculo_data = {
            'modelo': 'Sentra',
            'marca': marca_id,
            'numero_puertas': 4,
            'color': 'Negro'
        }
        vehiculo_response = self.client.post('/api/vehiculos/', vehiculo_data, format='json')
        self.assertEqual(vehiculo_response.status_code, status.HTTP_201_CREATED)
        vehiculo_id = vehiculo_response.data['id']
        
        # 4. Asignar propietario al vehículo
        add_propietario_data = {'persona_id': persona_id}
        add_response = self.client.post(
            f'/api/vehiculos/{vehiculo_id}/add_propietario/',
            add_propietario_data,
            format='json'
        )
        self.assertEqual(add_response.status_code, status.HTTP_200_OK)
        
        # 5. Verificar que el vehículo tiene el propietario
        vehiculo_detail = self.client.get(f'/api/vehiculos/{vehiculo_id}/')
        self.assertEqual(len(vehiculo_detail.data['propietarios']), 1)
        self.assertEqual(vehiculo_detail.data['propietarios'][0]['id'], persona_id)

    def test_eliminar_marca_con_vehiculos_asociados(self):
        """Test: No se debería poder eliminar una marca que tiene vehículos asociados"""
        # Crear marca
        marca = MarcaVehiculo.objects.create(nombre_marca='Volkswagen', pais='Alemania')
        
        # Crear vehículo asociado
        Vehiculo.objects.create(
            modelo='Golf',
            marca=marca,
            numero_puertas=5,
            color='Blanco'
        )
        
        # Intentar eliminar la marca
        response = self.client.delete(f'/api/marcas/{marca.id}/')
        
        # Debería fallar debido a la restricción de clave foránea
        self.assertNotEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_multiples_propietarios_mismo_vehiculo(self):
        """Test: Un vehículo puede tener múltiples propietarios"""
        # Crear marca
        marca = MarcaVehiculo.objects.create(nombre_marca='Kia', pais='Corea del Sur')
        
        # Crear vehículo
        vehiculo = Vehiculo.objects.create(
            modelo='Sportage',
            marca=marca,
            numero_puertas=5,
            color='Gris'
        )
        
        # Crear dos personas
        persona1 = Persona.objects.create(
            nombre='Luis González',
            cedula='111111111'
        )
        persona2 = Persona.objects.create(
            nombre='Laura Hernández',
            cedula='222222222'
        )
        
        # Asignar ambos propietarios
        self.client.post(
            f'/api/vehiculos/{vehiculo.id}/add_propietario/',
            {'persona_id': persona1.id},
            format='json'
        )
        self.client.post(
            f'/api/vehiculos/{vehiculo.id}/add_propietario/',
            {'persona_id': persona2.id},
            format='json'
        )
        
        # Verificar que tiene 2 propietarios
        vehiculo_detail = self.client.get(f'/api/vehiculos/{vehiculo.id}/')
        self.assertEqual(len(vehiculo_detail.data['propietarios']), 2)
