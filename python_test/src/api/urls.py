from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MarcaVehiculoViewSet, PersonaViewSet, VehiculoViewSet

router = DefaultRouter()
router.register(r'marcas', MarcaVehiculoViewSet, basename='marca')
router.register(r'personas', PersonaViewSet, basename='persona')
router.register(r'vehiculos', VehiculoViewSet, basename='vehiculo')

urlpatterns = [
    path('', include(router.urls)),
]
