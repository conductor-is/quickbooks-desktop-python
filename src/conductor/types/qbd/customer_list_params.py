# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["CustomerListParams"]


class CustomerListParams(TypedDict, total=False):
    conductor_end_user_id: Required[Annotated[str, PropertyInfo(alias="Conductor-End-User-Id")]]
    """The ID of the End-User to receive this request."""

    class_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="classIds")]
    """Filter for customers of these classes.

    A class is a way end-users can categorize customers in QuickBooks.
    """

    currency_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="currencyIds")]
    """Filter for customers in these currencies."""

    cursor: str
    """
    The pagination token to fetch the next set of results when paginating with the
    `limit` parameter. Do not include this parameter on the first call. Use the
    `nextCursor` value returned in the previous response to request subsequent
    results.

    **IMPORTANT**: The cursor is the same value for every page, and requests that
    send it are not idempotent: each one returns the next page. Send each request
    within 20 seconds of the previous response. If you miss that window or a request
    fails, start over without a cursor. To make a run resumable, see
    [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).
    """

    custom_field_owner_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="customFieldOwnerIds")]
    """The owners whose custom fields to return on customers.

    Defaults to `["0"]`, the public custom fields people create and see in
    QuickBooks. For an application's private custom fields, list its owner ID, a
    GUID in braces. Only listed owners are returned, so keep `"0"` for the public
    ones. QuickBooks rejects the whole request if a listed private owner has no
    custom fields for customers.
    """

    exclude_alternate_shipping_addresses: Annotated[bool, PropertyInfo(alias="excludeAlternateShippingAddresses")]
    """
    Excludes alternate shipping addresses from each customer returned by the list
    request. When true, the response returns `alternateShippingAddresses` as `null`
    instead of fetching the address array. Use this when your integration does not
    need alternate shipping addresses. This significantly improves performance for
    company files where some customers have many saved shipping addresses (sometimes
    dozens or hundreds).
    """

    full_names: Annotated[SequenceNotStr[str], PropertyInfo(alias="fullNames")]
    """Filter for specific customers by their full-name(s), case-insensitive.

    Like `id`, `fullName` is a unique identifier for a customer, formed by by
    combining the names of its parent objects with its own `name`, separated by
    colons. For example, if a customer is under "ABC Corporation" and has the `name`
    "Website Redesign Project", its `fullName` would be "ABC Corporation:Website
    Redesign Project".

    **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
    query parameters for this request.

    **NOTE**: If any of the values you specify in this parameter are not found, the
    request will return an error.
    """

    ids: SequenceNotStr[str]
    """Filter for specific customers by their QuickBooks-assigned unique identifier(s).

    **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
    query parameters for this request.

    **NOTE**: If any of the values you specify in this parameter are not found, the
    request will return an error.
    """

    limit: int
    """The maximum number of objects to return.

    Accepts values ranging from 1 to 150, defaults to 150. When used with
    cursor-based pagination, this parameter controls how many results are returned
    per page. To paginate through results, combine this with the `cursor` parameter.
    Each response will include a `nextCursor` value that can be passed to subsequent
    requests to retrieve the next page of results.
    """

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

    When you set `nameFrom` or `nameTo`, QuickBooks returns customers sorted by
    `fullName` in that order; without either, the order is not guaranteed. To page
    through customers by name, see
    [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).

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

    When you set `nameFrom` or `nameTo`, QuickBooks returns customers sorted by
    `fullName` in that order; without either, the order is not guaranteed.

    **NOTE**: If you use this parameter, you cannot also use `nameContains`,
    `nameStartsWith`, or `nameEndsWith`.
    """

    status: Literal["active", "all", "inactive"]
    """Filter for customers that are active, inactive, or both."""

    total_balance: Annotated[str, PropertyInfo(alias="totalBalance")]
    """
    Filter for customers whose `totalBalance` equals this amount, represented as a
    decimal string. You can only use one total-balance filter at a time.

    Decimal string format: exactly 2 decimal places when cents are included and up
    to 13 digits before the decimal point (for example, "123.45").
    """

    total_balance_greater_than: Annotated[str, PropertyInfo(alias="totalBalanceGreaterThan")]
    """
    Filter for customers whose `totalBalance` is greater than this amount,
    represented as a decimal string. You can only use one total-balance filter at a
    time.

    Decimal string format: exactly 2 decimal places when cents are included and up
    to 13 digits before the decimal point (for example, "123.45").
    """

    total_balance_greater_than_or_equal_to: Annotated[str, PropertyInfo(alias="totalBalanceGreaterThanOrEqualTo")]
    """
    Filter for customers whose `totalBalance` is greater than or equal to this
    amount, represented as a decimal string. You can only use one total-balance
    filter at a time.

    Decimal string format: exactly 2 decimal places when cents are included and up
    to 13 digits before the decimal point (for example, "123.45").
    """

    total_balance_less_than: Annotated[str, PropertyInfo(alias="totalBalanceLessThan")]
    """
    Filter for customers whose `totalBalance` is less than this amount, represented
    as a decimal string. You can only use one total-balance filter at a time.

    Decimal string format: exactly 2 decimal places when cents are included and up
    to 13 digits before the decimal point (for example, "123.45").
    """

    total_balance_less_than_or_equal_to: Annotated[str, PropertyInfo(alias="totalBalanceLessThanOrEqualTo")]
    """
    Filter for customers whose `totalBalance` is less than or equal to this amount,
    represented as a decimal string. You can only use one total-balance filter at a
    time.

    Decimal string format: exactly 2 decimal places when cents are included and up
    to 13 digits before the decimal point (for example, "123.45").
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
