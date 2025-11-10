# Odoo v18 - Gestión de Vehículos

Módulo Odoo personalizado con API REST para gestión de vehículos.

## Instalación

```bash
docker-compose up -d
```

## Configuración Inicial

1. Ir a http://localhost:8069
2. Crear base de datos:
   - **Master Password:** `admin`
   - **Database Name:** `icanh_odoo`
   - **Email:** `admin@example.com`
   - **Password:** `admin`
   - **Language:** Spanish
   - **Country:** Colombia
3. Activar **Modo Desarrollador**:
   - Ir a **Ajustes** (Settings)
   - Bajar hasta el final
   - Clic en **"Activar el modo de desarrollador"**
4. Ir a **Aplicaciones**
5. Clic en **"Actualizar lista de aplicaciones"** (ícono de actualización en la barra superior)
6. Confirmar
7. Buscar **"Gestión de Vehículos"**
8. Clic en **Activar**

## Acceso

- **Odoo:** http://localhost:8069
- **Usuario:** admin@example.com
- **Contraseña:** admin

## API REST Nativa

```bash
# Listar marcas
curl http://localhost:8069/api/v1/marcas

# Crear marca
curl -X POST http://localhost:8069/api/v1/marcas \
  -H "Content-Type: application/json" \
  -d '{"params": {"nombre_marca": "Toyota", "pais": "Japón"}}'
```

## API Externa (FastAPI - Opcional)

```bash
cd api_external
pip install -r requirements.txt
cp .env.example .env
# Editar .env con credenciales
uvicorn main:app --reload
```

**Swagger:** http://localhost:8000/docs

## Detener

```bash
docker-compose down
```
