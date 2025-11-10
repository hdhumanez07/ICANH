"""
Tests para las vistas/endpoints de la API
"""
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from api.models import MarcaVehiculo, Persona, Vehiculo


class MarcaVehiculoAPITest(TestCase):
    """Test cases para los endpoints de MarcaVehiculo"""

    def setUp(self):
        """Configuración inicial"""
        self.client = APIClient()
        self.marca = MarcaVehiculo.objects.create(nombre_marca='Ford', pais='USA')
        self.url_list = reverse('marca-list')
        self.url_detail = reverse('marca-detail', args=[self.marca.id])

    def test_listar_marcas(self):
        """Test: GET /api/marcas/ - Listar todas las marcas"""
        response = self.client.get(self.url_list)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 1)

    def test_crear_marca(self):
        """Test: POST /api/marcas/ - Crear una nueva marca"""
        data = {'nombre_marca': 'Chevrolet', 'pais': 'USA'}
        response = self.client.post(self.url_list, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MarcaVehiculo.objects.count(), 2)

    def test_obtener_marca_detalle(self):
        """Test: GET /api/marcas/{id}/ - Obtener detalle de una marca"""
        response = self.client.get(self.url_detail)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nombre_marca'], 'Ford')

    def test_actualizar_marca(self):
        """Test: PUT /api/marcas/{id}/ - Actualizar una marca"""
        data = {'nombre_marca': 'Ford Mustang', 'pais': 'USA'}
        response = self.client.put(self.url_detail, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.marca.refresh_from_db()
        self.assertEqual(self.marca.nombre_marca, 'Ford Mustang')

    def test_eliminar_marca(self):
        """Test: DELETE /api/marcas/{id}/ - Eliminar una marca"""
        response = self.client.delete(self.url_detail)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(MarcaVehiculo.objects.count(), 0)


class PersonaAPITest(TestCase):
    """Test cases para los endpoints de Persona"""

    def setUp(self):
        """Configuración inicial"""
        self.client = APIClient()
        self.persona = Persona.objects.create(
            nombre='Juan Pérez',
            cedula='123456789'
        )
        self.url_list = reverse('persona-list')
        self.url_detail = reverse('persona-detail', args=[self.persona.id])

    def test_listar_personas(self):
        """Test: GET /api/personas/ - Listar todas las personas"""
        response = self.client.get(self.url_list)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)

    def test_crear_persona(self):
        """Test: POST /api/personas/ - Crear una nueva persona"""
        data = {
            'nombre': 'María García',
            'cedula': '987654321'
        }
        response = self.client.post(self.url_list, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Persona.objects.count(), 2)

    def test_cedula_unique(self):
        """Test: La cédula debe ser única"""
        data = {
            'nombre': 'Pedro López',
            'cedula': '123456789'  # Cédula duplicada
        }
        response = self.client.post(self.url_list, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class VehiculoAPITest(TestCase):
    """Test cases para los endpoints de Vehiculo"""

    def setUp(self):
        """Configuración inicial"""
        self.client = APIClient()
        self.marca = MarcaVehiculo.objects.create(nombre_marca='Mazda', pais='Japón')
        self.persona = Persona.objects.create(
            nombre='Carlos Rodríguez',
            cedula='111222333'
        )
        self.vehiculo = Vehiculo.objects.create(
            modelo='CX-5',
            marca=self.marca,
            numero_puertas=5,
            color='Rojo'
        )
        self.url_list = reverse('vehiculo-list')
        self.url_detail = reverse('vehiculo-detail', args=[self.vehiculo.id])

    def test_crear_vehiculo(self):
        """Test: POST /api/vehiculos/ - Crear un nuevo vehículo"""
        data = {
            'modelo': 'Mazda 3',
            'marca': self.marca.id,
            'numero_puertas': 4,
            'color': 'Azul'
        }
        response = self.client.post(self.url_list, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Vehiculo.objects.count(), 2)

    def test_agregar_propietario(self):
        """Test: POST /api/vehiculos/{id}/add_propietario/ - Agregar propietario"""
        url = reverse('vehiculo-add-propietario', args=[self.vehiculo.id])
        data = {'persona_id': self.persona.id}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.vehiculo.propietarios.count(), 1)

    def test_eliminar_propietario(self):
        """Test: DELETE /api/vehiculos/{id}/remove_propietario/{persona_id}/ - Eliminar propietario"""
        # Primero agregar el propietario
        self.vehiculo.propietarios.add(self.persona)
        
        # Luego eliminarlo
        url = reverse('vehiculo-remove-propietario', args=[self.vehiculo.id, self.persona.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.vehiculo.propietarios.count(), 0)

    def test_agregar_propietario_duplicado(self):
        """Test: No se puede agregar el mismo propietario dos veces"""
        self.vehiculo.propietarios.add(self.persona)
        
        url = reverse('vehiculo-add-propietario', args=[self.vehiculo.id])
        data = {'persona_id': self.persona.id}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
