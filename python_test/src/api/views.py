from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from .models import MarcaVehiculo, Persona, Vehiculo, PersonaVehiculo
from .serializers import (
    MarcaVehiculoSerializer,
    PersonaSerializer,
    VehiculoSerializer,
    VehiculoCreateUpdateSerializer,
    PersonaVehiculoSerializer
)


@extend_schema_view(
    list=extend_schema(
        summary="Listar todas las marcas de vehículos",
        description="Obtiene un listado paginado de todas las marcas de vehículos registradas en el sistema.",
        tags=['Marcas']
    ),
    retrieve=extend_schema(
        summary="Obtener detalle de una marca",
        description="Obtiene la información detallada de una marca específica por su ID.",
        tags=['Marcas']
    ),
    create=extend_schema(
        summary="Crear una nueva marca",
        description="Registra una nueva marca de vehículo en el sistema.",
        tags=['Marcas']
    ),
    update=extend_schema(
        summary="Actualizar una marca",
        description="Actualiza completamente la información de una marca existente.",
        tags=['Marcas']
    ),
    partial_update=extend_schema(
        summary="Actualizar parcialmente una marca",
        description="Actualiza uno o más campos de una marca existente.",
        tags=['Marcas']
    ),
    destroy=extend_schema(
        summary="Eliminar una marca",
        description="Elimina una marca del sistema. Solo es posible si no tiene vehículos asociados.",
        tags=['Marcas']
    ),
)
class MarcaVehiculoViewSet(viewsets.ModelViewSet):
    """ViewSet para operaciones CRUD de MarcaVehiculo"""
    queryset = MarcaVehiculo.objects.all()
    serializer_class = MarcaVehiculoSerializer

    def destroy(self, request, *args, **kwargs):
        """Eliminar una marca verificando que no tenga vehículos asociados"""
        from django.db.models.deletion import ProtectedError
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {'error': 'No se puede eliminar la marca porque tiene vehículos asociados'},
                status=status.HTTP_400_BAD_REQUEST
            )


@extend_schema_view(
    list=extend_schema(
        summary="Listar todas las personas",
        description="Obtiene un listado paginado de todas las personas registradas.",
        tags=['Personas']
    ),
    retrieve=extend_schema(
        summary="Obtener detalle de una persona",
        description="Obtiene la información detallada de una persona específica.",
        tags=['Personas']
    ),
    create=extend_schema(
        summary="Crear una nueva persona",
        description="Registra una nueva persona en el sistema.",
        tags=['Personas']
    ),
    update=extend_schema(
        summary="Actualizar una persona",
        description="Actualiza completamente la información de una persona.",
        tags=['Personas']
    ),
    partial_update=extend_schema(
        summary="Actualizar parcialmente una persona",
        description="Actualiza uno o más campos de una persona.",
        tags=['Personas']
    ),
    destroy=extend_schema(
        summary="Eliminar una persona",
        description="Elimina una persona del sistema.",
        tags=['Personas']
    ),
)
class PersonaViewSet(viewsets.ModelViewSet):
    """ViewSet para operaciones CRUD de Persona"""
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer


@extend_schema_view(
    list=extend_schema(
        summary="Listar todos los vehículos",
        description="Obtiene un listado paginado de todos los vehículos con sus marcas y propietarios.",
        tags=['Vehículos']
    ),
    retrieve=extend_schema(
        summary="Obtener detalle de un vehículo",
        description="Obtiene la información completa de un vehículo incluyendo marca y propietarios.",
        tags=['Vehículos']
    ),
    create=extend_schema(
        summary="Crear un nuevo vehículo",
        description="Registra un nuevo vehículo en el sistema.",
        tags=['Vehículos']
    ),
    update=extend_schema(
        summary="Actualizar un vehículo",
        description="Actualiza completamente la información de un vehículo.",
        tags=['Vehículos']
    ),
    partial_update=extend_schema(
        summary="Actualizar parcialmente un vehículo",
        description="Actualiza uno o más campos de un vehículo.",
        tags=['Vehículos']
    ),
    destroy=extend_schema(
        summary="Eliminar un vehículo",
        description="Elimina un vehículo del sistema.",
        tags=['Vehículos']
    ),
)
class VehiculoViewSet(viewsets.ModelViewSet):
    """ViewSet para operaciones CRUD de Vehiculo"""
    queryset = Vehiculo.objects.select_related('marca').prefetch_related('propietarios').all()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return VehiculoCreateUpdateSerializer
        return VehiculoSerializer
    
    @extend_schema(
        summary="Agregar propietario a un vehículo",
        description="Asocia una persona como propietaria de un vehículo específico.",
        tags=['Vehículos'],
        request={
            'application/json': {
                'type': 'object',
                'properties': {
                    'persona_id': {'type': 'integer', 'description': 'ID de la persona a agregar como propietaria'}
                },
                'required': ['persona_id']
            }
        },
        examples=[
            OpenApiExample(
                'Ejemplo de solicitud',
                value={'persona_id': 1},
                request_only=True,
            ),
        ]
    )
    @action(detail=True, methods=['post'])
    def add_propietario(self, request, pk=None):
        """Agregar un propietario a un vehículo"""
        vehiculo = self.get_object()
        persona_id = request.data.get('persona_id')
        
        if not persona_id:
            return Response(
                {'error': 'persona_id es requerido'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        persona = get_object_or_404(Persona, pk=persona_id)
        
        # Verificar si ya existe la relación
        if PersonaVehiculo.objects.filter(persona=persona, vehiculo=vehiculo).exists():
            return Response(
                {'error': 'Esta persona ya es propietaria de este vehículo'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Crear la relación
        PersonaVehiculo.objects.create(persona=persona, vehiculo=vehiculo)
        
        serializer = self.get_serializer(vehiculo)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @extend_schema(
        summary="Remover propietario de un vehículo",
        description="Elimina la asociación entre una persona y un vehículo.",
        tags=['Vehículos'],
        parameters=[
            OpenApiParameter(
                name='persona_id',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.PATH,
                description='ID de la persona a remover como propietaria'
            ),
        ]
    )
    @action(detail=True, methods=['delete'], url_path='remove_propietario/(?P<persona_id>[^/.]+)')
    def remove_propietario(self, request, pk=None, persona_id=None):
        """Remover un propietario de un vehículo"""
        vehiculo = self.get_object()
        persona = get_object_or_404(Persona, pk=persona_id)
        
        # Buscar y eliminar la relación
        relacion = PersonaVehiculo.objects.filter(persona=persona, vehiculo=vehiculo).first()
        
        if not relacion:
            return Response(
                {'error': 'Esta persona no es propietaria de este vehículo'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        relacion.delete()
        
        serializer = self.get_serializer(vehiculo)
        return Response(serializer.data, status=status.HTTP_200_OK)
