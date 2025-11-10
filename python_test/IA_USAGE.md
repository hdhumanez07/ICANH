# Informe de Uso de IA - Proyecto Python (Django)

**Herramienta utilizada:** Claude Sonnet 4.5

Durante el desarrollo de este proyecto, utilicé Claude Sonnet 4.5 como asistente para acelerar tareas específicas y resolver consultas técnicas puntuales.

---

## Prompts Clave y Análisis Crítico

### 1. Generación de Serializers para DRF

**Prompt:**

> "Genera serializers de Django REST Framework para los modelos MarcaVehiculo, Persona y Vehiculo. MarcaVehiculo tiene nombre_marca y pais. Persona tiene nombre y cedula. Vehiculo tiene modelo, marca (ForeignKey), numero_puertas, color y propietarios (ManyToMany con Persona). Incluye validaciones básicas y campos relacionados."

**Respuesta de la IA:**
La IA generó los serializers con `ModelSerializer`, incluyó `StringRelatedField` para mostrar representaciones legibles de las relaciones y añadió validaciones en el método `validate()`.

**Modificaciones realizadas:**

- Cambié `StringRelatedField` por `PrimaryKeyRelatedField` con `queryset` para las relaciones Many-to-Many, permitiendo operaciones de escritura
- Agregué validación personalizada para el campo `cedula` en `PersonaSerializer` usando expresiones regulares
- Incluí campos computados como `total_vehiculos` y `total_propietarios` con `SerializerMethodField`

**Reflexión:**
La IA proporcionó una base sólida, pero fue necesario ajustar el enfoque para manejar correctamente las operaciones CRUD en relaciones complejas. El código generado inicialmente era de solo lectura.

---

### 2. Configuración de ViewSets con Acciones Personalizadas

**Prompt:**

> "Crea viewsets para la API REST. VehiculoViewSet debe tener acciones personalizadas para agregar y remover propietarios usando el decorador @action. Implementa manejo de errores y validaciones."

**Respuesta de la IA:**
Generó viewsets básicos con `ModelViewSet` y dos acciones custom usando `@action(detail=True, methods=['post'])`.

**Modificaciones realizadas:**

- Cambié el método HTTP de `remove_propietario` de POST a DELETE para seguir convenciones REST
- Agregué validación para evitar duplicados al agregar propietarios
- Implementé respuestas HTTP más descriptivas (200, 201, 400, 404) con mensajes personalizados
- Añadí manejo de errores con try-except para casos edge (propietario ya existe, no existe, etc.)

**Reflexión:**
La IA sugirió usar POST para todas las acciones, pero aplicando mejores prácticas REST, DELETE es más semántico para operaciones de remoción. También faltaban validaciones de negocio importantes.

---

### 3. Configuración de Docker Compose Multi-servicio

**Prompt:**

> "Configura docker-compose.yml para Django con MySQL, Vite para desarrollo de Vue.js y phpMyAdmin. Incluye health checks, variables de entorno y volúmenes persistentes."

**Respuesta de la IA:**
Proporcionó una configuración básica con 4 servicios: web (Django), mysql, vite y phpmyadmin, con depends_on y volumes.

**Modificaciones realizadas:**

- Agregué `healthcheck` al servicio MySQL para asegurar que esté listo antes de que Django intente conectarse
- Configuré `condition: service_healthy` en `depends_on` para sincronización adecuada
- Añadí variables de entorno desde archivo `.env` para mayor seguridad
- Incluí volúmenes para `static_volume` y `media_volume` para persistencia de archivos generados
- Cambié el comando de Django a `python manage.py runserver 0.0.0.0:8000` para acceso externo

**Reflexión:**
La configuración inicial no manejaba el problema de race condition donde Django intenta conectarse a MySQL antes de que esté listo. Los health checks fueron esenciales.

---

## Uso en Desafíos Opcionales

### Testing Automatizado

**Contexto:** Necesitaba crear tests unitarios y de integración para los modelos y API.

**Prompt:**

> "Genera tests con pytest para Django que cubran: creación de modelos, validaciones de unicidad, relaciones Many-to-Many, y endpoints de API (GET, POST, PUT, DELETE). Usa APIClient de DRF."

**Modificaciones:**

- La IA usó `pytest` pero el proyecto usa `unittest.TestCase` de Django, así que adapté todo a `django.test.TestCase`
- Agregué tests adicionales para casos edge: eliminar marca con vehículos asociados, agregar propietario duplicado
- Implementé fixtures más realistas con datos de prueba específicos del dominio colombiano

### Documentación con Sphinx

**Contexto:** Implementar documentación automática del código fuente.

**Prompt:**

> "Configura Sphinx para generar documentación automática de un proyecto Django. Incluye autodoc para extraer docstrings y configura para formato HTML."

**Modificaciones:**

- Ajusté el `sys.path` en `conf.py` para que encuentre los módulos de Django
- Agregué extensiones como `sphinx.ext.napoleon` para docstrings estilo Google
- Personalicé el tema con `sphinx_rtd_theme`
- Creé estructura de documentación manual para complementar la generada automáticamente

---

## Configuraciones Personalizadas

**Instrucción global en Claude:**

> "Al generar código Python/Django, sigue PEP 8 estrictamente, usa type hints cuando sea posible, incluye docstrings estilo Google en funciones y clases, maneja errores con try-except específicos (nunca bare except), y prefiere list comprehensions sobre loops cuando mejore la legibilidad."

Esta configuración me ayudó a mantener consistencia en el estilo de código a lo largo del proyecto.

---

## Reflexión General

Claude Sonnet 4.5 fue útil como acelerador para:

- **Código repetitivo:** Serializers, ViewSets básicos, configuraciones de Docker
- **Consultas técnicas:** Sintaxis específica de Django ORM, mejores prácticas de DRF
- **Estructura inicial:** Configuraciones de testing, documentación

**Sin embargo, fue necesario:**

- Revisar y ajustar toda la lógica de negocio
- Implementar validaciones específicas del dominio
- Corregir patrones que no seguían mejores prácticas REST/Django
- Agregar manejo de errores robusto
- Optimizar consultas de base de datos (select_related, prefetch_related)

La IA es una herramienta poderosa para acelerar el desarrollo, pero **no reemplaza el conocimiento del desarrollador** en arquitectura, seguridad y mejores prácticas. Cada sugerencia debe ser evaluada críticamente.
