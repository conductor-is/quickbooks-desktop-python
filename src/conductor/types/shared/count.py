# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["Count"]


class Count(BaseModel):
    count: int
    """The total number of objects that match the filters."""

    object_type: Literal["count"] = FieldInfo(alias="objectType")
    """The type of object. This value is always `"count"`."""
