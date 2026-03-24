from __future__ import annotations

from app.domain.entities import SolicitudCompra
from app.domain.repositories import SolicitudCompraRepository


class InMemorySolicitudCompraRepository(SolicitudCompraRepository):
    def __init__(self) -> None:
        self._storage: dict[str, SolicitudCompra] = {}

    def save(self, solicitud_compra: SolicitudCompra) -> None:
        self._storage[solicitud_compra.request_id] = solicitud_compra

    def get_by_id(self, request_id: str) -> SolicitudCompra | None:
        return self._storage.get(request_id)

    def list_all(self) -> list[SolicitudCompra]:
        return list(self._storage.values())

    def clear(self) -> None:
        self._storage.clear()
