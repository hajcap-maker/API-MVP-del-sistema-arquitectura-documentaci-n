from __future__ import annotations

from app.application.use_cases import SolicitudCompraService
from app.infrastructure.repositories import InMemorySolicitudCompraRepository

_repository = InMemorySolicitudCompraRepository()
_service = SolicitudCompraService(_repository)


def get_service() -> SolicitudCompraService:
    return _service


def reset_repository() -> None:
    _repository.clear()
