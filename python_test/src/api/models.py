from django.db import models


class MarcaVehiculo(models.Model):
    """Modelo para las marcas de vehículos"""
    nombre_marca = models.CharField(max_length=100, unique=True)
    pais = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'marca_vehiculos'
        verbose_name = 'Marca de Vehículo'
        verbose_name_plural = 'Marcas de Vehículos'
        ordering = ['nombre_marca']

    def __str__(self):
        return f"{self.nombre_marca} ({self.pais})"


class Persona(models.Model):
    """Modelo para las personas (propietarios)"""
    nombre = models.CharField(max_length=100)
    cedula = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'personas'
        verbose_name = 'Persona'
        verbose_name_plural = 'Personas'
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Vehiculo(models.Model):
    """Modelo para los vehículos"""
    modelo = models.CharField(max_length=100)
    marca = models.ForeignKey(
        MarcaVehiculo,
        on_delete=models.PROTECT,
        related_name='vehiculos'
    )
    numero_puertas = models.PositiveIntegerField()
    color = models.CharField(max_length=50)
    propietarios = models.ManyToManyField(
        Persona,
        through='PersonaVehiculo',
        related_name='vehiculos'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'vehiculos'
        verbose_name = 'Vehículo'
        verbose_name_plural = 'Vehículos'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.marca.nombre_marca} {self.modelo}"


class PersonaVehiculo(models.Model):
    """Tabla pivote para la relación many-to-many entre Persona y Vehiculo"""
    persona = models.ForeignKey(Persona, on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'persona_vehiculo'
        unique_together = ('persona', 'vehiculo')
        verbose_name = 'Relación Persona-Vehículo'
        verbose_name_plural = 'Relaciones Persona-Vehículo'

    def __str__(self):
        return f"{self.persona} - {self.vehiculo}"
