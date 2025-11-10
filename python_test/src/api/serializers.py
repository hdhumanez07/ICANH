from rest_framework import serializers
from .models import MarcaVehiculo, Persona, Vehiculo, PersonaVehiculo


class MarcaVehiculoSerializer(serializers.ModelSerializer):
    """Serializer para MarcaVehiculo"""
    
    class Meta:
        model = MarcaVehiculo
        fields = ['id', 'nombre_marca', 'pais', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class PersonaSerializer(serializers.ModelSerializer):
    """Serializer para Persona"""
    
    class Meta:
        model = Persona
        fields = ['id', 'nombre', 'cedula', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class PersonaSimpleSerializer(serializers.ModelSerializer):
    """Serializer simplificado para Persona (para relaciones)"""
    
    class Meta:
        model = Persona
        fields = ['id', 'nombre', 'cedula']


class VehiculoSerializer(serializers.ModelSerializer):
    """Serializer para Vehiculo con propietarios"""
    propietarios = PersonaSimpleSerializer(many=True, read_only=True)
    marca_nombre = serializers.CharField(source='marca.nombre_marca', read_only=True)
    
    class Meta:
        model = Vehiculo
        fields = [
            'id', 'modelo', 'marca', 'marca_nombre', 'numero_puertas', 
            'color', 'propietarios', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class VehiculoCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer para crear/actualizar Vehiculo"""
    
    class Meta:
        model = Vehiculo
        fields = ['id', 'modelo', 'marca', 'numero_puertas', 'color']


class PersonaVehiculoSerializer(serializers.ModelSerializer):
    """Serializer para la relación Persona-Vehiculo"""
    
    class Meta:
        model = PersonaVehiculo
        fields = ['id', 'persona', 'vehiculo', 'created_at']
        read_only_fields = ['created_at']
