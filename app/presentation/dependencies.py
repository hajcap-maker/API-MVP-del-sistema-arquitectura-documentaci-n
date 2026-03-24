from __future__ import annotations

from fastapi import Header, HTTPException

from app.application.schemas import AllowedRole


def get_role(x_user_role: AllowedRole = Header(..., alias="X-User-Role")) -> str:
    if x_user_role not in {"requester", "approver", "warehouse"}:
        raise HTTPException(status_code=400, detail="Valor inválido en X-User-Role")
    return x_user_role
