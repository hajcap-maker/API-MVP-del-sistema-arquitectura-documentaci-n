from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class SolicitudCompraItem:
    item_name: str
    quantity: int
    unit: str
    estimated_unit_price: float


@dataclass(slots=True)
class HistoryEntry:
    timestamp: datetime
    action: str
    detail: str


@dataclass(slots=True)
class SolicitudCompra:
    request_id: str
    area: str
    requester_name: str
    needed_by: str
    justification: str
    status: str
    created_at: datetime
    updated_at: datetime
    total_estimated_amount: float
    items: list[SolicitudCompraItem] = field(default_factory=list)
    history: list[HistoryEntry] = field(default_factory=list)
