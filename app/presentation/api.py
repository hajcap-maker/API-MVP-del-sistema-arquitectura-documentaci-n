from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.application.schemas import (
    ErrorResponse,
    HealthResponse,
    SolicitudCompraCreate,
    SolicitudCompraListResponse,
    SolicitudCompraResponse,
    SolicitudCompraStatusUpdate,
)
from app.container import get_service
from app.presentation.dependencies import get_role

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Salud"])
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="api-solicitudes-compra")


@router.post(
    "/api/v1/solicitudes-compra",
    response_model=SolicitudCompraResponse,
    status_code=201,
    responses={400: {"model": ErrorResponse}},
    tags=["Solicitudes de Compra"],
)
def create_request(
    payload: SolicitudCompraCreate,
    role: str = Depends(get_role),
) -> SolicitudCompraResponse:
    return get_service().create_request(payload)


@router.get(
    "/api/v1/solicitudes-compra",
    response_model=SolicitudCompraListResponse,
    responses={400: {"model": ErrorResponse}},
    tags=["Solicitudes de Compra"],
)
def list_requests(
    status: str | None = Query(default=None, pattern="^(draft|submitted|approved|rejected|ordered|received)?$"),
    role: str = Depends(get_role),
) -> SolicitudCompraListResponse:
    items = get_service().list_requests(status=status)
    return SolicitudCompraListResponse(total=len(items), items=items)


@router.get(
    "/api/v1/solicitudes-compra/{request_id}",
    response_model=SolicitudCompraResponse,
    responses={404: {"model": ErrorResponse}},
    tags=["Solicitudes de Compra"],
)
def get_request(request_id: str, role: str = Depends(get_role)) -> SolicitudCompraResponse:
    return get_service().get_request(request_id)


@router.patch(
    "/api/v1/solicitudes-compra/{request_id}/status",
    response_model=SolicitudCompraResponse,
    responses={400: {"model": ErrorResponse}, 404: {"model": ErrorResponse}},
    tags=["Solicitudes de Compra"],
)
def change_request_status(
    request_id: str,
    payload: SolicitudCompraStatusUpdate,
    role: str = Depends(get_role),
) -> SolicitudCompraResponse:
    return get_service().change_status(request_id, payload, role)
