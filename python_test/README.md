# Python (Django) - Gestión de Vehículos

API REST con Django + Vue.js para gestión de vehículos.

## Instalación

```bash
docker-compose up -d
```

## Crear Superusuario

```bash
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

### Configurar permisos de base de datos (requerido para tests)

```bash
docker-compose exec db mysql -u root -proot_123 -e "GRANT ALL PRIVILEGES ON test_vehiculos_db.* TO 'django_user'@'%'; GRANT CREATE ON *.* TO 'django_user'@'%'; FLUSH PRIVILEGES;"
```

## Testing

### Ejecutar todos los tests

```bash
docker-compose exec web python manage.py test
```

### Ejecutar tests específicos

```bash
# Tests de un módulo específico
docker-compose exec web python manage.py test api.tests.test_views

# Tests de una clase específica
docker-compose exec web python manage.py test api.tests.test_views.VehiculoAPITest

# Test específico
docker-compose exec web python manage.py test api.tests.test_views.VehiculoAPITest.test_agregar_propietario
```

### Coverage

```bash
docker-compose exec web coverage run --source='api' manage.py test
docker-compose exec web coverage report
```

## Acceso

- **Frontend:** http://localhost:8001
- **API:** http://localhost:8001/api/
- **Admin:** http://localhost:8001/admin
- **Swagger:** http://localhost:8001/api/docs/
- **phpMyAdmin:** http://localhost:8091

## Credenciales

- **MySQL:** root / root_123
- **Base de datos:** icanh

## Detener

```bash
docker-compose down
```
