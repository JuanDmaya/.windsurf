# Student Management API - Example

Este es un ejemplo completo de implementación del patrón **Model-Service-Controller** para una API de gestión de estudiantes usando FastAPI.

## 📁 Archivos Creados

- **`student_model.py`**: Modelos Pydantic con esquemas de validación
- **`student_service.py`**: Lógica de negocio y operaciones CRUD
- **`student_controller.py`**: Rutas de la API y manejo de peticiones
- **`main_example.py`**: Punto de entrada de la aplicación FastAPI

## 🚀 Cómo Usar

### 1. Instalar Dependencias

```bash
pip install fastapi uvicorn pydantic
```

### 2. Ejecutar la Aplicación

```bash
python main_example.py
```

O usando uvicorn directamente:

```bash
uvicorn main_example:app --reload
```

### 3. Acceder a la Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📋 Endpoints Disponibles

### Crear Estudiante
```http
POST /students/
Content-Type: application/json

{
  "name": "Juan Pérez",
  "age": 10
}
```

### Obtener Todos los Estudiantes
```http
GET /students/?skip=0&limit=100
```

### Obtener Estudiante por ID
```http
GET /students/{student_id}
```

### Actualizar Estudiante
```http
PUT /students/{student_id}
Content-Type: application/json

{
  "name": "Juan Carlos Pérez",
  "age": 11
}
```

### Eliminar Estudiante
```http
DELETE /students/{student_id}
```

### Buscar por Rango de Edad
```http
GET /students/search/by-age?min_age=8&max_age=12
```

### Buscar por Nombre
```http
GET /students/search/by-name?name=Juan
```

## 🏗️ Arquitectura

### Model (`student_model.py`)
- **StudentBase**: Esquema base con campos comunes
- **StudentCreate**: Esquema para crear estudiantes
- **StudentUpdate**: Esquema para actualizar (campos opcionales)
- **StudentResponse**: Esquema de respuesta con ID
- **StudentListResponse**: Esquema para lista de estudiantes

### Service (`student_service.py`)
Capa de lógica de negocio con métodos:
- `create_student()`: Crear nuevo estudiante
- `get_student()`: Obtener estudiante por ID
- `get_all_students()`: Obtener todos con paginación
- `update_student()`: Actualizar estudiante existente
- `delete_student()`: Eliminar estudiante
- `get_students_by_age_range()`: Filtrar por edad
- `search_students_by_name()`: Buscar por nombre
- `get_total_students()`: Contar total de estudiantes

### Controller (`student_controller.py`)
Define las rutas de la API y maneja:
- Validación de entrada
- Manejo de errores (404, 400, 500)
- Códigos de estado HTTP apropiados
- Documentación automática con OpenAPI

## ✨ Características

✅ **CRUD Completo**: Create, Read, Update, Delete
✅ **Validación de Datos**: Usando Pydantic
✅ **Búsqueda Avanzada**: Por edad y nombre
✅ **Paginación**: Para listados grandes
✅ **Manejo de Errores**: Respuestas HTTP apropiadas
✅ **Documentación Automática**: Swagger y ReDoc
✅ **Arquitectura Limpia**: Separación de responsabilidades

## 🔧 Validaciones Implementadas

- **Nombre**: 1-100 caracteres, no vacío
- **Edad**: 3-18 años
- **Búsquedas**: Case-insensitive, partial match

## 📝 Ejemplo de Uso

```python
# Crear estudiante
POST /students/
{
  "name": "María García",
  "age": 12
}

# Respuesta
{
  "id": 1,
  "name": "María García",
  "age": 12
}

# Buscar por nombre
GET /students/search/by-name?name=María

# Respuesta
[
  {
    "id": 1,
    "name": "María García",
    "age": 12
  }
]
```

## 🎯 Próximos Pasos

Para un proyecto completo, considera agregar:
- Base de datos (SQLAlchemy + PostgreSQL/MySQL)
- Autenticación y autorización (JWT)
- Tests unitarios y de integración
- Variables de entorno (.env)
- Logging estructurado
- Migraciones de base de datos (Alembic)
- Docker containerización
- CI/CD pipeline

## 📚 Recursos

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
