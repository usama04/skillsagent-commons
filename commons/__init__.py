from __future__ import annotations

from commons.codes import ErrorCodes, get_status_code
from commons.exceptions import (
    ConflictError,
    ForbiddenError,
    InternalError,
    NotFoundError,
    RateLimitError,
    ServiceError,
    UnauthorizedError,
    ValidationError,
)
from commons.logging import get_structured_logger, setup_error_tracking, setup_logging
from commons.responses import (
    create_error_response,
    create_paginated_response,
    create_response,
    service_error_handler,
    wrap_response,
)
from commons.result import PaginatedResult, PaginationInfo, Result
from commons.services import ServiceNames, ServiceVersions

__all__ = [
    "ConflictError",
    "ErrorCodes",
    "ForbiddenError",
    "InternalError",
    "NotFoundError",
    "PaginatedResult",
    "PaginationInfo",
    "RateLimitError",
    "Result",
    "ServiceError",
    "ServiceNames",
    "ServiceVersions",
    "UnauthorizedError",
    "ValidationError",
    "create_error_response",
    "create_paginated_response",
    "create_response",
    "get_status_code",
    "get_structured_logger",
    "service_error_handler",
    "setup_error_tracking",
    "setup_logging",
    "wrap_response",
    "StandardResponse",
    "ListResponse",
]

# Backward-compatible aliases used by older response_model declarations.
StandardResponse = Result
ListResponse = Result

__version__ = "0.2.0"
