# API MVP de Solicitudes de Compra

Este repositorio contiene un MVP técnico funcional para el curso **Análisis de Sistemas I**. La API implementa una parte real del flujo principal del negocio: **crear, consultar, listar y cambiar el estado de solicitudes de compra**.

## 1. Nombre del sistema
**API MVP de Solicitudes de Compra**

## 2. Problema que resuelve
En muchos procesos internos las solicitudes de compra se manejan con hojas de cálculo, mensajes dispersos o registros manuales. Esto provoca pérdida de seguimiento, poca trazabilidad y retrasos en aprobación y abastecimiento. Este MVP centraliza el flujo mínimo para registrar y dar seguimiento a solicitudes de compra.

## 3. Scope / No-scope
### Scope
- Crear solicitudes de compra.
- Consultar una solicitud por ID.
- Listar solicitudes con filtro por estado.
- Cambiar el estado de una solicitud según el rol.
- Validar datos de entrada.
- Documentar respuestas exitosas y errores básicos.

### No-scope
- Autenticación real con usuarios y contraseñas.
- Persistencia permanente en base de datos.
- Integración con ERP, correo o mensajería.
- Gestión completa de órdenes de compra.
- Interfaz web.

## 4. Arquitectura propuesta
El proyecto está organizado por módulos para separar responsabilidades del dominio, la lógica del flujo, la capa HTTP y el almacenamiento temporal en memoria.

```text
app/
  main.py                    # punto de entrada FastAPI
  container.py               # composición de dependencias
  domain/                    # entidades y reglas del negocio
  application/               # modelos de entrada/salida y casos de uso
  infrastructure/            # repositorio en memoria
  presentation/              # endpoints HTTP y dependencias web

docs/
  system-brief.md
  requirements.md
  architecture.md
  api/openapi.yaml
  backlog/backlog.md
  backlog/github-project-import.csv
```

## 5. Endpoints implementados en el MVP
- `GET /health`
- `POST /api/v1/solicitudes-compra`
- `GET /api/v1/solicitudes-compra`
- `GET /api/v1/solicitudes-compra/{request_id}`
- `PATCH /api/v1/solicitudes-compra/{request_id}/status`

## 6. Validación y errores cubiertos
La API incluye validación básica de entrada con Pydantic y respuestas controladas para:
- operación exitosa,
- error `400`,
- error `404`.

## 7. Requisitos técnicos
- Python 3.11 o superior
- FastAPI
- Uvicorn
- Pydantic
- OpenAPI

## 8. Cómo ejecutar localmente
### Windows
Puede ejecutar directamente el archivo `run_api.bat`. La consola mostrará el enlace de Swagger UI para realizar las pruebas solicitadas.

```bat
run_api.bat
```

También puede ejecutarse manualmente:

```bat
python -m venv .venv
.venv\Scriptsctivate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Linux / macOS
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## 9. Documentación interactiva
- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`
- La ruta raíz `http://127.0.0.1:8000/` redirige automáticamente a Swagger UI.

## 10. Ejemplo rápido de creación
```json
{
  "area": "Bodega",
  "requester_name": "Anahi Ajca",
  "needed_by": "2030-12-31",
  "justification": "Compra de insumos críticos para abastecimiento.",
  "priority": "Must",
  "items": [
    {
      "item_name": "Guantes de látex",
      "quantity": 20,
      "unit": "cajas",
      "estimated_unit_price": 25.5
    }
  ]
}
```

## 11. Archivos de documentación requeridos
- `docs/system-brief.md`
- `docs/requirements.md`
- `docs/architecture.md`
- `docs/api/openapi.yaml`

## 12. Notas para la entrega
Para completar la entrega final del curso todavía debes publicar este proyecto en un repositorio público, crear el backlog en una herramienta real y agregar los enlaces reales al PDF y al video.
