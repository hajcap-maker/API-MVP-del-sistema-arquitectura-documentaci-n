from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse

from app.application.exceptions import (
    ForbiddenStatusChangeError,
    InvalidStatusTransitionError,
    SolicitudCompraNoEncontradaError,
)
from app.container import get_service
from app.presentation.api import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_service().seed_example_data()
    yield


app = FastAPI(
    title="API MVP de Solicitudes de Compra",
    description="API del MVP para registrar y dar seguimiento a solicitudes de compra.",
    version="1.3.0",
    lifespan=lifespan,
    redoc_url=None,
)
app.include_router(router)


@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url="/docs")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0]
    message = first_error.get("msg", "Error de validación")
    return JSONResponse(status_code=400, content={"detail": message})


@app.exception_handler(SolicitudCompraNoEncontradaError)
async def not_found_handler(request: Request, exc: SolicitudCompraNoEncontradaError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(InvalidStatusTransitionError)
async def invalid_transition_handler(request: Request, exc: InvalidStatusTransitionError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.exception_handler(ForbiddenStatusChangeError)
async def forbidden_status_handler(request: Request, exc: ForbiddenStatusChangeError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})
