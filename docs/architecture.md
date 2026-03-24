# Arquitectura del MVP

## Descripción general
La solución está organizada por módulos para separar responsabilidades y facilitar el crecimiento del sistema. La capa HTTP recibe solicitudes, la lógica del negocio ejecuta el flujo principal y el almacenamiento temporal se mantiene aislado en un repositorio en memoria.

## Bloques principales
- **Presentación**: recibe requests HTTP y devuelve responses JSON.
- **Aplicación**: coordina los casos de uso del sistema.
- **Dominio**: define entidades, estados y reglas del negocio.
- **Infraestructura**: implementa el repositorio temporal en memoria.

## Estructura técnica
- **app/main.py**: crea la aplicación FastAPI y registra handlers globales.
- **app/container.py**: centraliza la composición del servicio y repositorio.
- **app/domain/**: entidades y reglas del negocio.
- **app/application/**: validaciones, DTOs y flujo principal.
- **app/infrastructure/**: almacenamiento en memoria.
- **app/presentation/**: router HTTP y dependencias web.
- **docs/**: documentación funcional, técnica y contrato OpenAPI.

## Diagrama Mermaid
```mermaid
flowchart LR
    A[Cliente API / Swagger] --> B[Presentación API]
    B --> C[Aplicación Service]
    C --> D[Dominio Entities & Rules]
    C --> E[Repository Interface]
    E --> F[InMemory Repository]
```

## Responsabilidades por bloque
### Presentación
Expone endpoints, recibe headers y parámetros, y transforma errores de negocio en respuestas HTTP.

### Aplicación
Coordina creación, consulta, listado y cambio de estado sin depender de FastAPI ni del mecanismo de almacenamiento.

### Dominio
Contiene entidades y reglas centrales, como transiciones válidas y permisos por rol.

### Infraestructura
Implementa el almacenamiento temporal en memoria. En una fase futura puede reemplazarse por una base de datos sin cambiar los endpoints.

## Decisión arquitectónica justificada
### Decisión: separar la API, la lógica del negocio y el almacenamiento
Se eligió una organización modular para evitar que toda la lógica quede mezclada en un solo archivo. Esto mejora la mantenibilidad y facilita reemplazar el repositorio en memoria por persistencia real en una siguiente iteración.

## Otras decisiones técnicas
- **Framework:** FastAPI por su rapidez, tipado y generación automática de OpenAPI.
- **Documentación interactiva:** Swagger UI para pruebas locales y revisión del contrato.
- **Autenticación:** simulada mediante el header `X-User-Role` para mantener el MVP enfocado.
- **Persistencia:** en memoria para priorizar la funcionalidad pedida en la tarea.
