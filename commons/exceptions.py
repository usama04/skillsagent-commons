from __future__ import annotations

from typing import Any

from commons.codes import ErrorCodes, get_status_code


class ServiceError(Exception):
    def __init__(
        self,
        code: str,
        message: str,
        details: dict[str, Any] | None = None,
        status_code: int | None = None,
    ):
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details or {}
        self.status_code = status_code or get_status_code(code)

    def to_dict(self) -> dict[str, Any]:
        return {
            "error_code": self.code,
            "message": self.message,
            "details": self.details,
        }


class ValidationError(ServiceError):
    def __init__(self, message: str, details: dict[str, Any] | None = None):
        super().__init__(
            code=ErrorCodes.VALIDATION_ERROR,
            message=message,
            details=details,
            status_code=400,
        )


class NotFoundError(ServiceError):
    def __init__(
        self,
        message: str,
        resource_type: str = "Resource",
        resource_id: str | None = None,
    ):
        resolved_id = resource_id if resource_id is not None else message
        super().__init__(
            code=ErrorCodes.RESOURCE_NOT_FOUND,
            message=message,
            details={"resource_type": resource_type, "resource_id": resolved_id},
            status_code=404,
        )


class UnauthorizedError(ServiceError):
    def __init__(self, message: str = "Authentication required"):
        super().__init__(
            code=ErrorCodes.UNAUTHORIZED,
            message=message,
            status_code=401,
        )


class ForbiddenError(ServiceError):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(
            code=ErrorCodes.FORBIDDEN,
            message=message,
            status_code=403,
        )


class RateLimitError(ServiceError):
    def __init__(self, message: str = "Rate limit exceeded", retry_after: int | None = None):
        details: dict[str, Any] = {}
        if retry_after is not None:
            details["retry_after"] = retry_after
        super().__init__(
            code=ErrorCodes.RATE_LIMITED,
            message=message,
            details=details,
            status_code=429,
        )


class InternalError(ServiceError):
    def __init__(self, message: str = "Internal server error", details: dict[str, Any] | None = None):
        super().__init__(
            code=ErrorCodes.INTERNAL_ERROR,
            message=message,
            details=details,
            status_code=500,
        )


class ConflictError(ServiceError):
    def __init__(self, message: str = "Resource conflict", details: dict[str, Any] | None = None):
        super().__init__(
            code=ErrorCodes.CONFLICT,
            message=message,
            details=details,
            status_code=409,
        )
