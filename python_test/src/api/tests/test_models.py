"""
Tests para el modelo MarcaVehiculo
"""
from django.test import TestCase
from django.db import IntegrityError
from api.models import MarcaVehiculo


class MarcaVehiculoModelTest(TestCase):
    """Test cases para el modelo MarcaVehiculo"""

    def setUp(self):
        """Configuración inicial para cada test"""
        self.marca = MarcaVehiculo.objects.create(nombre_marca='Toyota', pais='Japón')

    def test_crear_marca_vehiculo(self):
        """Test: Crear una marca de vehículo correctamente"""
        self.assertEqual(self.marca.nombre_marca, 'Toyota')
        self.assertEqual(self.marca.pais, 'Japón')
        self.assertIsNotNone(self.marca.id)

    def test_string_representation(self):
        """Test: Representación en string del modelo"""
        self.assertEqual(str(self.marca), 'Toyota (Japón)')

    def test_nombre_marca_unique(self):
        """Test: El nombre de marca debe ser único"""
        with self.assertRaises(IntegrityError):
            MarcaVehiculo.objects.create(nombre_marca='Toyota', pais='USA')

    def test_actualizar_marca(self):
        """Test: Actualizar una marca existente"""
        self.marca.nombre_marca = 'Honda'
        self.marca.save()
        marca_actualizada = MarcaVehiculo.objects.get(id=self.marca.id)
        self.assertEqual(marca_actualizada.nombre_marca, 'Honda')

    def test_eliminar_marca(self):
        """Test: Eliminar una marca"""
        marca_id = self.marca.id
        self.marca.delete()
        self.assertFalse(MarcaVehiculo.objects.filter(id=marca_id).exists())
