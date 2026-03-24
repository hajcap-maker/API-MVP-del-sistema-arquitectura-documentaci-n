from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.application.exceptions import (
    ForbiddenStatusChangeError,
    InvalidStatusTransitionError,
    SolicitudCompraNoEncontradaError,
)
from app.application.schemas import (
    SolicitudCompraCreate,
    SolicitudCompraResponse,
    SolicitudCompraStatusUpdate,
)
from app.domain.constants import ALLOWED_TRANSITIONS, ROLE_PERMISSIONS
from app.domain.entities import HistoryEntry, SolicitudCompra, SolicitudCompraItem
from app.domain.repositories import SolicitudCompraRepository


class SolicitudCompraService:
    def __init__(self, repository: SolicitudCompraRepository) -> None:
        self.repository = repository

    def create_request(self, payload: SolicitudCompraCreate) -> SolicitudCompraResponse:
        request_id = f"REQ-{uuid4().hex[:8].upper()}"
        now = datetime.now(timezone.utc)
        items = [SolicitudCompraItem(**item.model_dump()) for item in payload.items]
        total = round(sum(item.quantity * item.estimated_unit_price for item in items), 2)

        entity = SolicitudCompra(
            request_id=request_id,
            area=payload.area,
            requester_name=payload.requester_name,
            needed_by=payload.needed_by.isoformat(),
            justification=payload.justification,
            status="draft",
            created_at=now,
            updated_at=now,
            total_estimated_amount=total,
            items=items,
            history=[
                HistoryEntry(
                    timestamp=now,
                    action="created",
                    detail="Solicitud creada en estado draft",
                )
            ],
        )
        self.repository.save(entity)
        return self._to_response(entity)

    def list_requests(self, status: str | None = None) -> list[SolicitudCompraResponse]:
        records = self.repository.list_all()
        if status:
            records = [record for record in records if record.status == status]
        records.sort(key=lambda record: record.created_at, reverse=True)
        return [self._to_response(record) for record in records]

    def get_request(self, request_id: str) -> SolicitudCompraResponse:
        entity = self.repository.get_by_id(request_id)
        if not entity:
            raise SolicitudCompraNoEncontradaError("Solicitud de compra no encontrada")
        return self._to_response(entity)

    def change_status(
        self,
        request_id: str,
        payload: SolicitudCompraStatusUpdate,
        role: str,
    ) -> SolicitudCompraResponse:
        entity = self.repository.get_by_id(request_id)
        if not entity:
            raise SolicitudCompraNoEncontradaError("Solicitud de compra no encontrada")

        if payload.new_status not in ROLE_PERMISSIONS[role]:
            raise ForbiddenStatusChangeError("Este rol no puede aplicar el estado solicitado")

        if payload.new_status not in ALLOWED_TRANSITIONS.get(entity.status, set()):
            raise InvalidStatusTransitionError(
                f"Transición inválida de {entity.status} a {payload.new_status}"
            )

        entity.status = payload.new_status
        entity.updated_at = datetime.now(timezone.utc)
        entity.history.append(
            HistoryEntry(
                timestamp=entity.updated_at,
                action=payload.new_status,
                detail=payload.comment or f"Estado cambiado a {payload.new_status}",
            )
        )
        self.repository.save(entity)
        return self._to_response(entity)

    def seed_example_data(self) -> None:
        if self.repository.list_all():
            return

        seeded_request = self.create_request(
            SolicitudCompraCreate(
                area="Bodega",
                requester_name="Anahi Ajca",
                needed_by="2030-12-31",
                justification="Compra inicial de insumos críticos para abastecer la bodega médica.",
                priority="Must",
                items=[
                    {
                        "item_name": "Guantes de látex",
                        "quantity": 50,
                        "unit": "cajas",
                        "estimated_unit_price": 25.0,
                    },
                    {
                        "item_name": "Mascarillas N95",
                        "quantity": 20,
                        "unit": "cajas",
                        "estimated_unit_price": 80.0,
                    },
                ],
            )
        )
        entity = self.repository.get_by_id(seeded_request.request_id)
        if entity is None:
            return
        entity.status = "submitted"
        entity.updated_at = datetime.now(timezone.utc)
        entity.history.append(
            HistoryEntry(
                timestamp=entity.updated_at,
                action="submitted",
                detail="Solicitud enviada para aprobación",
            )
        )
        self.repository.save(entity)

    @staticmethod
    def _to_response(entity: SolicitudCompra) -> SolicitudCompraResponse:
        return SolicitudCompraResponse(
            request_id=entity.request_id,
            area=entity.area,
            requester_name=entity.requester_name,
            needed_by=entity.needed_by,
            justification=entity.justification,
            status=entity.status,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
            total_estimated_amount=entity.total_estimated_amount,
            items=[{
                "item_name": item.item_name,
                "quantity": item.quantity,
                "unit": item.unit,
                "estimated_unit_price": item.estimated_unit_price,
            } for item in entity.items],
            history=[{
                "timestamp": entry.timestamp,
                "action": entry.action,
                "detail": entry.detail,
            } for entry in entity.history],
        )
