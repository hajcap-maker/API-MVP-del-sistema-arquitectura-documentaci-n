from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator


AllowedStatus = Literal["draft", "submitted", "approved", "rejected", "ordered", "received"]
AllowedPriority = Literal["Must", "Should", "Could", "Won't"]
AllowedRole = Literal["requester", "approver", "warehouse"]


class RequestItemCreate(BaseModel):
    item_name: str = Field(..., min_length=3, max_length=100)
    quantity: int = Field(..., ge=1, le=1000)
    unit: str = Field(..., min_length=1, max_length=20)
    estimated_unit_price: float = Field(..., gt=0, le=999999)


class SolicitudCompraCreate(BaseModel):
    area: str = Field(..., min_length=2, max_length=80)
    requester_name: str = Field(..., min_length=3, max_length=80)
    needed_by: date
    justification: str = Field(..., min_length=10, max_length=500)
    priority: AllowedPriority = "Must"
    items: list[RequestItemCreate] = Field(..., min_length=1, max_length=20)

    @field_validator("needed_by")
    @classmethod
    def needed_by_must_be_today_or_future(cls, value: date) -> date:
        if value < date.today():
            raise ValueError("needed_by must be today or a future date")
        return value


class SolicitudCompraStatusUpdate(BaseModel):
    new_status: AllowedStatus
    comment: str | None = Field(default=None, max_length=200)


class HistoryEntryResponse(BaseModel):
    timestamp: datetime
    action: str
    detail: str


class RequestItemResponse(BaseModel):
    item_name: str
    quantity: int
    unit: str
    estimated_unit_price: float


class SolicitudCompraResponse(BaseModel):
    request_id: str
    area: str
    requester_name: str
    needed_by: str
    justification: str
    status: AllowedStatus
    created_at: datetime
    updated_at: datetime
    total_estimated_amount: float
    items: list[RequestItemResponse]
    history: list[HistoryEntryResponse]


class SolicitudCompraListResponse(BaseModel):
    total: int
    items: list[SolicitudCompraResponse]


class ErrorResponse(BaseModel):
    detail: str


class HealthResponse(BaseModel):
    status: str
    service: str
