from __future__ import annotations

import pytest
from commons.codes import ErrorCodes, ERROR_STATUS_CODES, get_status_code


class TestErrorCodes:
    """P0.S1: Verify every new domain code maps to the correct HTTP status."""

    def test_filesystem_codes(self) -> None:
        assert ErrorCodes.WORKSPACE_LIMIT_EXCEEDED == "WORKSPACE_LIMIT_EXCEEDED"
        assert ERROR_STATUS_CODES[ErrorCodes.WORKSPACE_LIMIT_EXCEEDED] == 400
        assert ErrorCodes.STORAGE_QUOTA_EXCEEDED == "STORAGE_QUOTA_EXCEEDED"
        assert ERROR_STATUS_CODES[ErrorCodes.STORAGE_QUOTA_EXCEEDED] == 413
        assert ErrorCodes.RECORD_NOT_FOUND == "RECORD_NOT_FOUND"
        assert ERROR_STATUS_CODES[ErrorCodes.RECORD_NOT_FOUND] == 404

    def test_microvm_codes(self) -> None:
        assert ErrorCodes.VM_BOOT_FAILURE == "VM_BOOT_FAILURE"
        assert ERROR_STATUS_CODES[ErrorCodes.VM_BOOT_FAILURE] == 500
        assert ErrorCodes.VM_EXECUTION_ERROR == "VM_EXECUTION_ERROR"
        assert ERROR_STATUS_CODES[ErrorCodes.VM_EXECUTION_ERROR] == 500
        assert ErrorCodes.PROFILE_NOT_FOUND == "PROFILE_NOT_FOUND"
        assert ERROR_STATUS_CODES[ErrorCodes.PROFILE_NOT_FOUND] == 404
        assert ErrorCodes.LOCK_ACQUISITION_FAILED == "LOCK_ACQUISITION_FAILED"
        assert ERROR_STATUS_CODES[ErrorCodes.LOCK_ACQUISITION_FAILED] == 409
        assert ErrorCodes.SCOPE_VIOLATION == "SCOPE_VIOLATION"
        assert ERROR_STATUS_CODES[ErrorCodes.SCOPE_VIOLATION] == 403
        assert ErrorCodes.UNSUPPORTED_PROVIDER == "UNSUPPORTED_PROVIDER"
        assert ERROR_STATUS_CODES[ErrorCodes.UNSUPPORTED_PROVIDER] == 422
        assert ErrorCodes.PROVIDER_ERROR == "PROVIDER_ERROR"
        assert ERROR_STATUS_CODES[ErrorCodes.PROVIDER_ERROR] == 502

    def test_existing_codes_unchanged(self) -> None:
        """Regression: core codes still map correctly."""
        assert ERROR_STATUS_CODES[ErrorCodes.VALIDATION_ERROR] == 400
        assert ERROR_STATUS_CODES[ErrorCodes.RESOURCE_NOT_FOUND] == 404
        assert ERROR_STATUS_CODES[ErrorCodes.UNAUTHORIZED] == 401
        assert ERROR_STATUS_CODES[ErrorCodes.FORBIDDEN] == 403
        assert ERROR_STATUS_CODES[ErrorCodes.CONFLICT] == 409
        assert ERROR_STATUS_CODES[ErrorCodes.INTERNAL_ERROR] == 500
        assert ERROR_STATUS_CODES[ErrorCodes.EXTERNAL_SERVICE_ERROR] == 502
        assert ERROR_STATUS_CODES[ErrorCodes.RATE_LIMITED] == 429

    def test_get_status_code_fallback(self) -> None:
        assert get_status_code("NONEXISTENT_CODE") == 500
        assert get_status_code(ErrorCodes.INTERNAL_ERROR) == 500
