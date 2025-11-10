# Informe de Uso de IA - Proyecto Odoo v18

**Herramienta utilizada:** Claude Sonnet 4.5

Durante el desarrollo de este módulo Odoo, utilicé Claude Sonnet 4.5 para acelerar tareas específicas relacionadas con la estructura y sintaxis particular de Odoo v18.

---

## Configuración Global

**Instrucción personalizada en Claude:**

> "Al generar código Odoo v18, usa la estructura estándar de módulos con **manifest**.py, sigue convenciones de nombres (snake_case para modelos, PascalCase para clases Python), implementa seguridad con ir.model.access.csv, y usa campos computados con @api.depends cuando sea necesario."

---

## Prompts Clave y Análisis Crítico

### 1. Arquitectura de Módulo Odoo con Relaciones Many2many

**Prompt:**

> "Crea un módulo Odoo v18 llamado 'gestion_vehiculos' con tres modelos: MarcaVehiculo (nombre_marca único, pais), Persona (nombre, cedula única), y Vehiculo (modelo, marca_id Many2one, propietarios Many2many). Define la estructura de carpetas y sintaxis correcta de relaciones."

**Respuesta de la IA:**
Proporcionó estructura básica con `models/`, `views/`, `security/`, y sintaxis de `fields.Many2one()` y `fields.Many2many()`.

**Modificaciones realizadas:**

```python
# IA sugirió:
propietario_ids = fields.Many2many('gestion.vehiculos.persona')

# Yo especifiqué nombres explícitos:
propietario_ids = fields.Many2many(
    'gestion.vehiculos.persona',
    'gestion_vehiculos_persona_vehiculo_rel',
    'vehiculo_id', 'persona_id',
    string='Propietarios'
)
```

Agregué nombre explícito de tabla intermedia y columnas para control total sobre la base de datos.

---

### 2. Controladores HTTP Nativos de Odoo (type='http' vs type='json')

**Prompt:**

> "En Odoo, crea controladores HTTP para API REST con endpoints GET/POST/PUT/DELETE. ¿Cuál es la diferencia entre type='http' y type='json'? ¿Cómo manejo respuestas JSON y códigos de estado?"

**Respuesta de la IA:**
Explicó que `type='json'` devuelve JSON automáticamente y `type='http'` requiere Response manual. Sugirió usar solo `type='json'`.

**Modificaciones realizadas:**

```python
# Usé type='http' para GET (control de status codes):
@http.route('/api/v1/marcas', type='http', auth='public',
            methods=['GET'], csrf=False)
def get_marcas(self):
    try:
        marcas = request.env['gestion.vehiculos.marca'].sudo().search([])
        return request.make_json_response([...])
    except Exception as e:
        return request.make_json_response({'error': str(e)}, status=500)

# Usé type='json' para POST/PUT/DELETE (body parsing automático):
@http.route('/api/v1/marcas', type='json', auth='public',
            methods=['POST'], csrf=False)
def create_marca(self, **kwargs):
    data = request.jsonrequest
    marca = request.env['gestion.vehiculos.marca'].sudo().create(data)
    return {'id': marca.id, 'nombre_marca': marca.nombre_marca}
```

**Reflexión:**
La IA no explicó cuándo usar cada tipo. Descubrí que `type='http'` es mejor para GET (control de status) y `type='json'` para POST/PUT/DELETE (parsing automático del body).

---

### 3. Cliente XML-RPC para API Externa (FastAPI)

**Prompt:**

> "Crea una aplicación FastAPI que se conecte a Odoo v18 mediante XML-RPC. ¿Cómo ejecutar operaciones CRUD? ¿Cómo manejo relaciones Many2many con comandos [(4, id), (3, id), (6, 0, [ids])]?"

**Respuesta de la IA:**
Explicó endpoints `/xmlrpc/2/common` y `/xmlrpc/2/object`, método `execute_kw()`, y comandos many2many teóricos.

**Modificaciones realizadas:**

```python
# IA no mostró conversión de datos, yo implementé:
def create_vehiculo(self, data: Dict) -> int:
    if 'propietario_ids' in data:
        # Convertir lista [1,2,3] a comando Odoo [(6, 0, [1,2,3])]
        data['propietario_ids'] = [(6, 0, data['propietario_ids'])]

    return self.execute_kw('gestion.vehiculos.vehiculo', 'create', [data])

def add_propietario(self, vehiculo_id: int, persona_id: int):
    # Comando (4, id) para agregar relación
    return self.execute_kw('gestion.vehiculos.vehiculo', 'write',
                          [[vehiculo_id], {'propietario_ids': [(4, persona_id)]}])
```

**Reflexión:**
La sintaxis de comandos Odoo `(6,0,[ids])`, `(4,id)`, `(3,id)` no es intuitiva. La IA explicó la teoría pero no mostró implementación completa de conversión de datos.

---

## Reflexión General

**La IA fue útil para:**

- ✅ Estructura base de módulos Odoo (carpetas, archivos)
- ✅ Sintaxis de ORM (Many2one, Many2many, @api.constrains)
- ✅ Explicar conceptos de XML-RPC y comandos de relaciones

**Requirió intervención manual:**

- ⚠️ Especificar nombres explícitos de tablas intermedias
- ⚠️ Decidir cuándo usar `type='http'` vs `type='json'`
- ⚠️ Implementar conversión de datos para comandos Odoo
- ⚠️ Agregar validaciones personalizadas y campos computados
- ⚠️ Optimizar vistas XML con filtros específicos

**Conclusión:**
La IA aceleró el desarrollo al proporcionar templates y sintaxis, pero el conocimiento del ecosistema Odoo fue crucial para decisiones arquitectónicas y conversión de código teórico a production-ready.
