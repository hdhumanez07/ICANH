# PHP (Laravel) - Gestión de Vehículos

API REST con Laravel + Vue.js para gestión de vehículos.

## Instalación

```bash
docker-compose up -d
```

## Ejecutar Migraciones y Seeders

```bash
docker-compose exec php php artisan migrate
docker-compose exec php php artisan db:seed
```

## Testing

### Ejecutar todos los tests

```bash
docker-compose exec php php artisan test
```

### Ejecutar tests específicos

```bash
# Tests de una clase específica
docker-compose exec php php artisan test --filter=VehiculoApiTest

# Test específico
docker-compose exec php php artisan test --filter=test_puede_listar_vehiculos
```

## Acceso

- **Frontend:** http://localhost:8080
- **API:** http://localhost:8080/api/
- **Documentación API (Swagger):** http://localhost:8080/api/documentation
- **phpMyAdmin:** http://localhost:8090

## Documentación

### API REST (Swagger/OpenAPI)

```bash
# Generar documentación Swagger
docker-compose exec php php artisan l5-swagger:generate
```

Luego acceder a: http://localhost:8080/api/documentation

### Código Fuente (phpDocumentor)

Los controladores tienen docblocks profesionales con anotaciones OpenAPI integradas.

## Credenciales

- **MySQL:** root / root_123
- **Base de datos:** icanh

## Detener

```bash
docker-compose down
```
