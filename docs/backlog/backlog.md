# Backlog del MVP

> Este archivo deja el backlog listo para ser cargado en una herramienta web real como GitHub Projects, Trello, Jira o ClickUp.

## Evidencia requerida
- 8 historias mínimo.
- Prioridad Must / Should / Could / Won't.
- Columnas del tablero: To Do / In Progress / Done.
- Al menos 2 historias Must con criterios Given / When / Then.

## Historias
| ID | Historia | Prioridad | Estado tablero |
|---|---|---|---|
| US-01 | Como solicitante quiero crear una solicitud de compra para registrar una necesidad. | Must | Done |
| US-02 | Como usuario quiero consultar una solicitud por ID para ver su detalle. | Must | Done |
| US-03 | Como aprobador quiero aprobar o rechazar una solicitud para controlar el flujo. | Must | Done |
| US-04 | Como usuario quiero listar solicitudes para revisar el trabajo pendiente. | Must | Done |
| US-05 | Como usuario quiero filtrar solicitudes por estado para encontrar datos más rápido. | Should | In Progress |
| US-06 | Como bodega quiero marcar solicitudes como ordenadas o recibidas para reflejar avance. | Should | To Do |
| US-07 | Como sistema quiero registrar historial de cambios para trazabilidad. | Could | To Do |
| US-08 | Como usuario quiero autenticación real con credenciales institucionales. | Won't | To Do |

## Given / When / Then
### US-01
**Given** que el solicitante tiene área, justificación, fecha y artículos,  
**When** envía una solicitud válida,  
**Then** el sistema crea la solicitud en estado draft y devuelve el ID.

### US-03
**Given** que la solicitud ya fue enviada y existe en el sistema,  
**When** el aprobador cambia el estado a approved o rejected,  
**Then** el sistema actualiza la solicitud y guarda el evento en el historial.

## Columnas del tablero
- **To Do:** US-06, US-07, US-08
- **In Progress:** US-05
- **Done:** US-01, US-02, US-03, US-04
