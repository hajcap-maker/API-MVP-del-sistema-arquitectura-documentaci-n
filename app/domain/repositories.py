from __future__ import annotations

from typing import Protocol

from app.domain.entities import SolicitudCompra


class SolicitudCompraRepository(Protocol):
    def save(self, solicitud_compra: SolicitudCompra) -> None: ...

    def get_by_id(self, request_id: str) -> SolicitudCompra | None: ...

    def list_all(self) -> list[SolicitudCompra]: ...
