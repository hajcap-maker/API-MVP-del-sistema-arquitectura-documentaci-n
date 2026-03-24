# Resumen del Sistema

## Nombre del sistema
**Sistema de Control de Solicitudes de Compra - MVP API**

## Descripción breve
Este sistema expone una API para gestionar el flujo mínimo de solicitudes de compra en una organización. Permite registrar solicitudes, consultarlas, listarlas y moverlas por estados clave del proceso.

## Problema principal
Las solicitudes gestionadas por archivos dispersos o mensajes informales dificultan el seguimiento, la aprobación y la trazabilidad. El sistema propone un flujo centralizado y documentado.

## Usuarios objetivo
- Solicitante
- Aprobador
- Bodega / abastecimiento

## Flujo principal cubierto
1. El solicitante crea una solicitud.
2. La solicitud se consulta o lista.
3. El aprobador cambia su estado.
4. Bodega continúa el flujo operativo con cambio de estado.

## Valor del MVP
- Reduce desorden operativo.
- Mejora trazabilidad.
- Define contrato API claro.
- Permite evolución futura con base de datos y frontend.
