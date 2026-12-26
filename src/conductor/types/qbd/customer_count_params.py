# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["CustomerCountParams"]


class CustomerCountParams(TypedDict, total=False):
    conductor_end_user_id: Required[Annotated[str, PropertyInfo(alias="Conductor-End-User-Id")]]
    """The ID of the End-User to receive this request."""

    class_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="classIds")]
    """Filter for customers of these classes.

    A class is a way end-users can categorize customers in QuickBooks.
    """

    currency_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="currencyIds")]
    """Filter for customers in these currencies."""

    name_contains: Annotated[str, PropertyInfo(alias="nameContains")]
    """Filter for customers whose `fullName` contains this substring, case-insensitive.

    **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
    `nameEndsWith`.
    """

    name_ends_with: Annotated[str, PropertyInfo(alias="nameEndsWith")]
    """
    Filter for customers whose `fullName` ends with this substring,
    case-insensitive.

    **NOTE**: If you use this parameter, you cannot also use `nameContains` or
    `nameStartsWith`.
    """

    name_from: Annotated[str, PropertyInfo(alias="nameFrom")]
    """
    Filter for customers whose `fullName` sorts at or after this value (inclusive),
    compared case-insensitively in QuickBooks' sort order: punctuation first, then
    digits, then letters.

    **NOTE**: If you use this parameter, you cannot also use `nameContains`,
    `nameStartsWith`, or `nameEndsWith`.
    """

    name_starts_with: Annotated[str, PropertyInfo(alias="nameStartsWith")]
    """
    Filter for customers whose `fullName` starts with this substring,
    case-insensitive. To get everything under a parent, pass the parent's `fullName`
    followed by a colon, such as "ABC:". Records under a parent are not matched by
    the start of their own `name`; use `nameContains`.

    **NOTE**: If you use this parameter, you cannot also use `nameContains` or
    `nameEndsWith`.
    """

    name_to: Annotated[str, PropertyInfo(alias="nameTo")]
    """
    Filter for customers whose `fullName` sorts at or before this value (inclusive),
    compared case-insensitively in QuickBooks' sort order: punctuation first, then
    digits, then letters. If you also set `nameFrom`, it must not sort after this
    value, or QuickBooks returns an error.

    **NOTE**: If you use this parameter, you cannot also use `nameContains`,
    `nameStartsWith`, or `nameEndsWith`.
    """

    status: Literal["active", "all", "inactive"]
    """Filter for customers that are active, inactive, or both."""

    total_balance: Annotated[str, PropertyInfo(alias="totalBalance")]
    """
    Filter for customers whose `totalBalance` equals this amount, represented as a
    decimal string. You can only use one total-balance filter at a time.
    """

    total_balance_greater_than: Annotated[str, PropertyInfo(alias="totalBalanceGreaterThan")]
    """
    Filter for customers whose `totalBalance` is greater than this amount,
    represented as a decimal string. You can only use one total-balance filter at a
    time.
    """

    total_balance_greater_than_or_equal_to: Annotated[str, PropertyInfo(alias="totalBalanceGreaterThanOrEqualTo")]
    """
    Filter for customers whose `totalBalance` is greater than or equal to this
    amount, represented as a decimal string. You can only use one total-balance
    filter at a time.
    """

    total_balance_less_than: Annotated[str, PropertyInfo(alias="totalBalanceLessThan")]
    """
    Filter for customers whose `totalBalance` is less than this amount, represented
    as a decimal string. You can only use one total-balance filter at a time.
    """

    total_balance_less_than_or_equal_to: Annotated[str, PropertyInfo(alias="totalBalanceLessThanOrEqualTo")]
    """
    Filter for customers whose `totalBalance` is less than or equal to this amount,
    represented as a decimal string. You can only use one total-balance filter at a
    time.
    """

    updated_after: Annotated[str, PropertyInfo(alias="updatedAfter")]
    """Filter for customers updated on or after this date/time.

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
    """Filter for customers updated on or before this date/time.

    Accepts the following ISO 8601 formats:

    - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
      **end of the specified day** in the local timezone of the end-user's computer
      (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
    - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
      interprets the timestamp in the local timezone of the end-user's computer.
    - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
      interprets the timestamp using the specified timezone.
    """
