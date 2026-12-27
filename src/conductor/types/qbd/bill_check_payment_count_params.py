# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import date
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["BillCheckPaymentCountParams"]


class BillCheckPaymentCountParams(TypedDict, total=False):
    conductor_end_user_id: Required[Annotated[str, PropertyInfo(alias="Conductor-End-User-Id")]]
    """The ID of the End-User to receive this request."""

    account_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="accountIds")]
    """Filter for bill check payments associated with these accounts."""

    currency_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="currencyIds")]
    """Filter for bill check payments in these currencies."""

    ref_number_contains: Annotated[str, PropertyInfo(alias="refNumberContains")]
    """Filter for bill check payments whose `refNumber` contains this substring.

    (For checks, this field is the check number.)

    **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
    or `refNumberEndsWith`.
    """

    ref_number_ends_with: Annotated[str, PropertyInfo(alias="refNumberEndsWith")]
    """Filter for bill check payments whose `refNumber` ends with this substring.

    (For checks, this field is the check number.)

    **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
    `refNumberStartsWith`.
    """

    ref_number_from: Annotated[str, PropertyInfo(alias="refNumberFrom")]
    """
    Filter for bill check payments whose `refNumber` is greater than or equal to
    this value. (For checks, this field is the check number.) If omitted, the range
    will begin with the first number of the list. Uses a numerical comparison for
    values that contain only digits; otherwise, uses a lexicographical comparison.

    **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
    `refNumberStartsWith`, or `refNumberEndsWith`.
    """

    ref_number_starts_with: Annotated[str, PropertyInfo(alias="refNumberStartsWith")]
    """Filter for bill check payments whose `refNumber` starts with this substring.

    (For checks, this field is the check number.)

    **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
    `refNumberEndsWith`.
    """

    ref_number_to: Annotated[str, PropertyInfo(alias="refNumberTo")]
    """
    Filter for bill check payments whose `refNumber` is less than or equal to this
    value. (For checks, this field is the check number.) If omitted, the range will
    end with the last number of the list. Uses a numerical comparison for values
    that contain only digits; otherwise, uses a lexicographical comparison.

    **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
    `refNumberStartsWith`, or `refNumberEndsWith`.
    """

    transaction_date_from: Annotated[Union[str, date], PropertyInfo(alias="transactionDateFrom", format="iso8601")]
    """
    Filter for bill check payments whose `date` field is on or after this date, in
    ISO 8601 format (YYYY-MM-DD).

    **NOTE**: QuickBooks Desktop interprets this date as the **start of the
    specified day** in the local timezone of the end-user's computer (e.g.,
    `2025-01-01` → `2025-01-01T00:00:00`).

    **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
    `updatedBefore`.
    """

    transaction_date_to: Annotated[Union[str, date], PropertyInfo(alias="transactionDateTo", format="iso8601")]
    """
    Filter for bill check payments whose `date` field is on or before this date, in
    ISO 8601 format (YYYY-MM-DD).

    **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
    day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
    `2025-01-01T23:59:59`).

    **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
    `updatedBefore`.
    """

    updated_after: Annotated[str, PropertyInfo(alias="updatedAfter")]
    """Filter for bill check payments updated on or after this date/time.

    Accepts the following ISO 8601 formats:

    - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
      **start of the specified day** in the local timezone of the end-user's
      computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
    - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
      interprets the timestamp in the local timezone of the end-user's computer.
    - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
      interprets the timestamp using the specified timezone.
    """

    updated_before: Annotated[str, PropertyInfo(alias="updatedBefore")]
    """Filter for bill check payments updated on or before this date/time.

    Accepts the following ISO 8601 formats:

    - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
      **end of the specified day** in the local timezone of the end-user's computer
      (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
    - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
      interprets the timestamp in the local timezone of the end-user's computer.
    - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
      interprets the timestamp using the specified timezone.
    """

    vendor_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="vendorIds")]
    """Filter for bill check payments sent to these vendors.

    These are the vendors who sent the bills paid by these checks.
    """
