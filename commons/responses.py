from __future__ import annotations

from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse

from commons.codes import get_status_code
from commons.exceptions import ServiceError
from commons.result import PaginatedResult, PaginationInfo, Result


def create_response(
    data: Any,
    service: str,
    request: Request | None = None,
    *,
    code: int = 200,
    message: str = "Success",
) -> dict[str, Any]:
    _ = service, request
    return Result.ok(data=data, code=code, message=message).to_dict()


def create_error_response(
    code: str,
    message: str,
    service: str,
    details: dict[str, Any] | None = None,
    request: Request | None = None,
) -> JSONResponse:
    _ = service, request
    status_code = get_status_code(code)
    payload = Result.error(
        code=status_code,
        message=message,
        data={"error_code": code, "details": details or {}},
    ).to_dict()
    return JSONResponse(content=payload, status_code=status_code)


def create_paginated_response(
    data: list[Any],
    page: int,
    limit: int,
    total: int,
    service: str,
    request: Request | None = None,
) -> dict[str, Any]:
    _ = service, request
    pagination = PaginationInfo.from_pagination(page=page, limit=limit, total=total)
    payload = PaginatedResult(items=data, pagination=pagination)
    return Result.ok(data=payload.model_dump()).to_dict()


def wrap_response(
    result: Any,
    service: str,
    request: Request | None = None,
    pagination: dict[str, int] | None = None,
) -> dict[str, Any] | JSONResponse:
    if isinstance(result, ServiceError):
        return create_error_response(
            code=result.code,
            message=result.message,
            service=service,
            details=result.details,
            request=request,
        )

    if isinstance(result, list) and pagination:
        return create_paginated_response(
            data=result,
            page=pagination.get("page", 1),
            limit=pagination.get("limit", 20),
            total=pagination.get("total", len(result)),
            service=service,
            request=request,
        )

    return create_response(data=result, service=service, request=request)


def service_error_handler(exc: ServiceError) -> JSONResponse:
    payload = Result.error(
        code=exc.status_code,
        message=exc.message,
        data={"error_code": exc.code, "details": exc.details},
    ).to_dict()
    return JSONResponse(content=payload, status_code=exc.status_code)
