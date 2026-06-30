from __future__ import annotations

from typing import Any, Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class Result(BaseModel, Generic[T]):
    """Canonical API response envelope for SkillsAgent microservices."""

    model_config = ConfigDict(extra="forbid")

    code: int
    message: str
    data: T | None = None

    @classmethod
    def ok(
        cls,
        data: T | None = None,
        *,
        code: int = 200,
        message: str = "Success",
    ) -> Result[T]:
        return cls(code=code, message=message, data=data)

    @classmethod
    def error(
        cls,
        *,
        code: int = 500,
        message: str = "Internal Server Error",
        data: Any | None = None,
    ) -> Result[Any]:
        return cls(code=code, message=message, data=data)

    def to_dict(self) -> dict[str, Any]:
        return self.model_dump(exclude_none=True)


class PaginationInfo(BaseModel):
    page: int = Field(..., ge=1)
    limit: int = Field(..., ge=1, le=1000)
    total: int = Field(..., ge=0)
    pages: int = Field(..., ge=0)
    has_next: bool
    has_prev: bool

    @classmethod
    def from_pagination(cls, page: int, limit: int, total: int) -> PaginationInfo:
        pages = (total + limit - 1) // limit if total > 0 else 0
        return cls(
            page=page,
            limit=limit,
            total=total,
            pages=pages,
            has_next=page < pages,
            has_prev=page > 1,
        )


class PaginatedResult(BaseModel, Generic[T]):
    """List responses include pagination metadata inside data."""

    model_config = ConfigDict(extra="forbid")

    items: list[T]
    pagination: PaginationInfo
