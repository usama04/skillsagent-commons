from __future__ import annotations

import pytest
from commons.result import Result, PaginatedResult, PaginationInfo
from commons import StandardResponse, ListResponse


class TestResult:
    """P0.S3: Verify canonical envelope shapes."""

    def test_ok_default(self) -> None:
        r = Result.ok(data="hello")
        d = r.to_dict()
        assert d == {"code": 200, "message": "Success", "data": "hello"}

    def test_ok_custom_code_message(self) -> None:
        r = Result.ok(data=None, code=201, message="Created")
        d = r.to_dict()
        assert d["code"] == 201
        assert d["message"] == "Created"
        assert "data" not in d  # None excluded by exclude_none

    def test_ok_no_data(self) -> None:
        r = Result.ok()
        d = r.to_dict()
        assert d == {"code": 200, "message": "Success"}

    def test_error_default(self) -> None:
        r = Result.error()
        d = r.to_dict()
        assert d["code"] == 500
        assert d["message"] == "Internal Server Error"

    def test_error_custom(self) -> None:
        r = Result.error(code=404, message="Not found", data={"error_code": "X"})
        d = r.to_dict()
        assert d["code"] == 404
        assert d["message"] == "Not found"
        assert d["data"] == {"error_code": "X"}

    def test_model_dump_extra_forbidden(self) -> None:
        """Confirm extra fields are rejected (ConfigDict extra='forbid')."""
        with pytest.raises(ValueError):
            Result(code=200, message="ok", extra_field="nope")

    def test_pagination_info(self) -> None:
        p = PaginationInfo.from_pagination(page=1, limit=10, total=25)
        assert p.pages == 3
        assert p.has_next is True
        assert p.has_prev is False

    def test_pagination_info_last_page(self) -> None:
        p = PaginationInfo.from_pagination(page=3, limit=10, total=25)
        assert p.has_next is False
        assert p.has_prev is True

    def test_pagination_info_empty(self) -> None:
        p = PaginationInfo.from_pagination(page=1, limit=10, total=0)
        assert p.pages == 0
        assert p.has_next is False
        assert p.has_prev is False

    def test_paginated_result_round_trip(self) -> None:
        items = [{"a": 1}, {"a": 2}]
        p = PaginationInfo.from_pagination(page=1, limit=10, total=2)
        pr = PaginatedResult(items=items, pagination=p)
        outer = Result.ok(data=pr.model_dump())
        d = outer.to_dict()
        assert d["data"]["items"] == items
        assert d["data"]["pagination"]["total"] == 2

    def test_backward_compat_aliases(self) -> None:
        """StandardResponse and ListResponse are aliased to Result."""
        assert StandardResponse is Result
        assert ListResponse is Result


class TestVersion:
    def test_version_bumped(self) -> None:
        from commons import __version__
        assert __version__ == "0.2.0"
