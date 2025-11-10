from django.contrib import admin
from .models import MarcaVehiculo, Persona, Vehiculo, PersonaVehiculo


@admin.register(MarcaVehiculo)
class MarcaVehiculoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre_marca', 'created_at', 'updated_at']
    search_fields = ['nombre_marca']
    list_filter = ['created_at']


@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'cedula', 'created_at']
    search_fields = ['nombre', 'cedula']
    list_filter = ['created_at']


class PersonaVehiculoInline(admin.TabularInline):
    model = PersonaVehiculo
    extra = 1


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ['id', 'modelo', 'marca', 'numero_puertas', 'color', 'created_at']
    search_fields = ['modelo', 'marca__nombre_marca', 'color']
    list_filter = ['marca', 'created_at']
    inlines = [PersonaVehiculoInline]


@admin.register(PersonaVehiculo)
class PersonaVehiculoAdmin(admin.ModelAdmin):
    list_display = ['id', 'persona', 'vehiculo', 'created_at']
    search_fields = ['persona__nombre', 'vehiculo__modelo']
    list_filter = ['created_at']
