# Requerimientos del MVP

## Requerimientos funcionales
1. El sistema debe permitir crear una solicitud de compra.
2. El sistema debe permitir consultar una solicitud por ID.
3. El sistema debe permitir listar solicitudes.
4. El sistema debe permitir filtrar solicitudes por estado.
5. El sistema debe permitir cambiar el estado de una solicitud.
6. El sistema debe validar los datos de entrada.
7. El sistema debe devolver errores claros para casos inválidos.

## Requerimientos no funcionales
1. La API debe ejecutarse localmente.
2. La documentación debe estar en Markdown.
3. Debe existir contrato OpenAPI.
4. El proyecto debe estar organizado por módulos.

## Scope
- API REST mínima para solicitudes de compra.
- Validación de entrada con Pydantic.
- Respuestas JSON.
- Roles simulados por header.

## No-Scope
- Login real.
- Base de datos relacional.
- Interfaz web.
- Notificaciones.
- Integraciones externas.

## Historias priorizadas con MoSCoW
### Must
1. Como solicitante quiero crear una solicitud para registrar una necesidad de compra.
2. Como usuario quiero consultar una solicitud por ID para revisar su detalle.
3. Como aprobador quiero cambiar el estado a aprobado o rechazado para dar seguimiento.
4. Como usuario quiero listar solicitudes para revisar el trabajo pendiente.

### Should
5. Como usuario quiero filtrar solicitudes por estado para encontrar información más rápido.
6. Como bodega quiero marcar una solicitud como ordenada para reflejar avance operativo.

### Could
7. Como sistema quiero exponer un historial por solicitud para trazabilidad futura.

### Won't
8. Como usuario quiero autenticarme con cuentas reales en esta versión. No se implementará en el MVP.

## Criterios Given / When / Then
### Historia Must 1
**Given** que el solicitante tiene los datos mínimos de la compra,  
**When** envía una solicitud válida al endpoint de creación,  
**Then** la API registra la solicitud y devuelve el ID generado con estado `draft`.

### Historia Must 3
**Given** que existe una solicitud en estado `submitted`,  
**When** el aprobador envía un cambio de estado válido,  
**Then** la API actualiza el estado y registra el evento en el historial.
