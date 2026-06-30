from __future__ import annotations

import pytest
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
from commons.codes import ErrorCodes


class TestServiceError:
    def test_base(self) -> None:
        e = ServiceError(code="ERR", message="boom", status_code=400)
        assert e.code == "ERR"
        assert e.message == "boom"
        assert e.status_code == 400
        d = e.to_dict()
        assert d == {"error_code": "ERR", "message": "boom", "details": {}}

    def test_auto_status_from_code(self) -> None:
        e = ServiceError(code=ErrorCodes.VALIDATION_ERROR, message="bad")
        assert e.status_code == 400

    def test_fallback_status(self) -> None:
        e = ServiceError(code="NONEXISTENT", message="x")
        assert e.status_code == 500


class TestValidationError:
    def test_defaults(self) -> None:
        e = ValidationError("bad input")
        assert e.code == ErrorCodes.VALIDATION_ERROR
        assert e.status_code == 400
        assert e.message == "bad input"

    def test_with_details(self) -> None:
        e = ValidationError("bad", {"field": "x"})
        assert e.details == {"field": "x"}


class TestNotFoundError:
    def test_defaults(self) -> None:
        e = NotFoundError("missing", resource_type="Thing", resource_id="123")
        assert e.code == ErrorCodes.RESOURCE_NOT_FOUND
        assert e.status_code == 404
        assert e.details["resource_type"] == "Thing"
        assert e.details["resource_id"] == "123"


class TestUnauthorizedError:
    def test_defaults(self) -> None:
        e = UnauthorizedError()
        assert e.code == ErrorCodes.UNAUTHORIZED
        assert e.status_code == 401


class TestForbiddenError:
    def test_defaults(self) -> None:
        e = ForbiddenError()
        assert e.code == ErrorCodes.FORBIDDEN
        assert e.status_code == 403


class TestConflictError:
    """P0.S2: Verify ConflictError with correct code and status."""

    def test_defaults(self) -> None:
        e = ConflictError()
        assert e.code == ErrorCodes.CONFLICT
        assert e.status_code == 409

    def test_custom_message(self) -> None:
        e = ConflictError("duplicate workspace", {"workspace_id": "ws_1"})
        assert e.message == "duplicate workspace"
        assert e.details == {"workspace_id": "ws_1"}


class TestRateLimitError:
    def test_defaults(self) -> None:
        e = RateLimitError()
        assert e.code == ErrorCodes.RATE_LIMITED
        assert e.status_code == 429

    def test_with_retry(self) -> None:
        e = RateLimitError(retry_after=30)
        assert e.details["retry_after"] == 30


class TestInternalError:
    def test_defaults(self) -> None:
        e = InternalError()
        assert e.code == ErrorCodes.INTERNAL_ERROR
        assert e.status_code == 500
