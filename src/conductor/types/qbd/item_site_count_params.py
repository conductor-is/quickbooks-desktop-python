# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ItemSiteCountParams"]


class ItemSiteCountParams(TypedDict, total=False):
    conductor_end_user_id: Required[Annotated[str, PropertyInfo(alias="Conductor-End-User-Id")]]
    """The ID of the End-User to receive this request."""

    item_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="itemIds")]
    """Filter for item sites for these items.

    **NOTE**: If you use this parameter, you cannot also use `itemType`.
    """

    item_type: Annotated[
        Literal[
            "all_except_fixed_asset",
            "assembly",
            "discount",
            "fixed_asset",
            "inventory",
            "inventory_and_assembly",
            "non_inventory",
            "other_charge",
            "payment",
            "sales",
            "sales_tax",
            "service",
        ],
        PropertyInfo(alias="itemType"),
    ]
    """Filter for item sites that match this item type.

    **NOTE**: If you use this parameter, you cannot also use `itemIds` or `siteIds`.
    """

    site_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="siteIds")]
    """Filter for item sites at these sites.

    A site represents a physical location, such as a warehouse or store.

    **NOTE**: If you use this parameter, you cannot also use `itemType`.
    """

    status: Literal["active", "all", "inactive"]
    """Filter for item sites that are active, inactive, or both."""
