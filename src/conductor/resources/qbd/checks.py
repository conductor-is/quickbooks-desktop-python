# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable
from datetime import date
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.qbd import (
    check_list_params,
    check_count_params,
    check_create_params,
    check_update_params,
    check_retrieve_params,
    check_set_custom_fields_params,
)
from ...pagination import SyncCursorPage, AsyncCursorPage
from ...types.count import Count
from ..._base_client import AsyncPaginator, make_request_options
from ...types.qbd.check import Check
from ...types.qbd.check_void_response import CheckVoidResponse
from ...types.qbd.check_delete_response import CheckDeleteResponse

__all__ = ["ChecksResource", "AsyncChecksResource"]


class ChecksResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChecksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return ChecksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChecksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return ChecksResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        bank_account_id: str,
        transaction_date: Union[str, date],
        conductor_end_user_id: str,
        address: check_create_params.Address | Omit = omit,
        apply_to_transactions: Iterable[check_create_params.ApplyToTransaction] | Omit = omit,
        exchange_rate: float | Omit = omit,
        expense_lines: Iterable[check_create_params.ExpenseLine] | Omit = omit,
        external_id: str | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        item_group_lines: Iterable[check_create_params.ItemGroupLine] | Omit = omit,
        item_line_order: List[Literal["item_line", "item_group_line"]] | Omit = omit,
        item_lines: Iterable[check_create_params.ItemLine] | Omit = omit,
        memo: str | Omit = omit,
        payee_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """Creates a non-payroll check from a bank account.

        QuickBooks uses this request
        for direct expense disbursements; to pay vendor bills or payroll liabilities you
        must use the dedicated bill-payment or payroll transactions instead.

        Args:
          bank_account_id: The bank account from which the funds are being drawn for this check; e.g.,
              Checking or Savings. This check will decrease the balance of this account.

          transaction_date: The date written on this check, in ISO 8601 format (YYYY-MM-DD).

          conductor_end_user_id: The ID of the End-User to receive this request.

          address: The address that is printed on the check.

          apply_to_transactions: Transactions to be paid by this check. This will create a link between this
              check and the specified transactions.

              **IMPORTANT**: By default, QuickBooks will not return any information about the
              linked transactions in this endpoint's response even when this request is
              successful. To see the transactions linked via this field, refetch the check and
              check the `linkedTransactions` response field. If fetching a list of checks, you
              must also specify the parameter `includeLinkedTransactions=true` to see the
              `linkedTransactions` response field.

          exchange_rate: The market exchange rate between this check's currency and the home currency in
              QuickBooks at the time of this transaction. Represented as a decimal value
              (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          expense_lines: The check's expense lines, each representing one line in this expense.

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          is_queued_for_print: Indicates whether this check is included in the queue of documents for
              QuickBooks to print.

          item_group_lines: The check's item group lines, each representing a predefined set of items
              bundled together because they are commonly purchased together or grouped for
              faster entry.

          item_line_order: Use this array to choose where item lines and groups appear on the check.
              `itemLineOrder` lists one value for each row, from top to bottom. `item_line`
              means the next row in `itemLines`. `item_group_line` means the next row in
              `itemGroupLines`.

              For example, `itemGroupLines` lists groups A and B. `itemLines` lists A's
              service charge, then B's. To put each charge directly below its group, set
              `itemLineOrder` to
              `["item_group_line", "item_line", "item_group_line", "item_line"]`. The four
              rows are `itemGroupLines[0]`, `itemLines[0]`, `itemGroupLines[1]`, and
              `itemLines[1]`.

              **IMPORTANT**: Include one `item_line` per row in `itemLines` and one
              `item_group_line` per group in `itemGroupLines`. Do not count `expenseLines` or
              lines inside groups. Conductor rejects other values or incorrect counts with
              HTTP `400` (`INVALID_PARAMETERS`) before contacting QuickBooks Desktop.

              **NOTE**: If you omit `itemLineOrder`, QuickBooks Desktop places all rows from
              `itemLines` before those from `itemGroupLines`. Check `itemLineOrder` in the
              response to verify the stored order.

          item_lines: The check's item lines, each representing the purchase of a specific item or
              service.

          memo: The memo that is printed on this check.

              Maximum length: 4095 characters.

          payee_id: The person or company who will receive this check.

          ref_number: The case-sensitive user-defined reference number for this check, which can be
              used to identify the transaction in QuickBooks. This value is not required to be
              unique and can be arbitrarily changed by the QuickBooks user. When left blank in
              this create request, this field will be left blank in QuickBooks (i.e., it does
              _not_ auto-increment).

              **IMPORTANT**: For checks, this field is the check number.

              Maximum length: 11 characters.

          sales_tax_code_id: The sales-tax code for this check, determining whether it is taxable or
              non-taxable. If set, this overrides any sales-tax codes defined on the payee.
              This can be overridden on the check's individual lines.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            "/quickbooks-desktop/checks",
            body=maybe_transform(
                {
                    "bank_account_id": bank_account_id,
                    "transaction_date": transaction_date,
                    "address": address,
                    "apply_to_transactions": apply_to_transactions,
                    "exchange_rate": exchange_rate,
                    "expense_lines": expense_lines,
                    "external_id": external_id,
                    "is_queued_for_print": is_queued_for_print,
                    "item_group_lines": item_group_lines,
                    "item_line_order": item_line_order,
                    "item_lines": item_lines,
                    "memo": memo,
                    "payee_id": payee_id,
                    "ref_number": ref_number,
                    "sales_tax_code_id": sales_tax_code_id,
                },
                check_create_params.CheckCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    def retrieve(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """
        Retrieves a check by ID.

        **IMPORTANT**: If you need to fetch multiple specific checks by ID, use the list
        endpoint instead with the `ids` parameter. It accepts an array of IDs so you can
        batch the request into a single call, which is significantly faster.

        **NOTE**: The response automatically includes any linked transactions.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on checks. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for checks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids}, check_retrieve_params.CheckRetrieveParams
                ),
            ),
            cast_to=Check,
        )

    def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        address: check_update_params.Address | Omit = omit,
        apply_to_transactions: Iterable[check_update_params.ApplyToTransaction] | Omit = omit,
        bank_account_id: str | Omit = omit,
        clear_expense_lines: bool | Omit = omit,
        clear_item_lines: bool | Omit = omit,
        exchange_rate: float | Omit = omit,
        expense_lines: Iterable[check_update_params.ExpenseLine] | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        item_group_lines: Iterable[check_update_params.ItemGroupLine] | Omit = omit,
        item_line_order: List[Literal["item_line", "item_group_line"]] | Omit = omit,
        item_lines: Iterable[check_update_params.ItemLine] | Omit = omit,
        memo: str | Omit = omit,
        payee_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        transaction_date: Union[str, date] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """
        Updates a standard check so you can adjust the issuing account, payee details,
        memo, transaction date, or expense and item lines. This request cannot modify
        checks created through the bill-payment workflow.

        **IMPORTANT**:

        1. The check's item lines (`itemLines`) and item group lines (`itemGroupLines`)
           share one list. If you include either array in your update, QuickBooks
           Desktop removes every entry in that list whose `id` you omit. **Sending
           `itemLines` without `itemGroupLines` removes all existing item group lines.**
           **Sending `itemGroupLines` without `itemLines` removes all existing item
           lines.** To keep a line or group unchanged, include an object with just its
           `id` in the corresponding array. You do not need to list the lines inside an
           unchanged group.

        2. To add a new item line or item group line, include it in the corresponding
           array with the `id` field set to `-1`.

        3. To leave the entire list unchanged, omit both `itemLines` and
           `itemGroupLines`.

        4. Expense lines form a separate list that QuickBooks Desktop replaces only if
           you include `expenseLines`.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to update.

          revision_number: The current QuickBooks-assigned revision number of the check object you are
              updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          address: The address that is printed on the check.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          apply_to_transactions: Transactions to be paid by this check. This will create a link between this
              check and the specified transactions.

              **IMPORTANT**: By default, QuickBooks will not return any information about the
              linked transactions in this endpoint's response even when this request is
              successful. To see the transactions linked via this field, refetch the check and
              check the `linkedTransactions` response field. If fetching a list of checks, you
              must also specify the parameter `includeLinkedTransactions=true` to see the
              `linkedTransactions` response field.

          bank_account_id: The bank account from which the funds are being drawn for this check; e.g.,
              Checking or Savings. This check will decrease the balance of this account.

          clear_expense_lines: When `true`, removes all existing expense lines associated with this check. To
              modify or add individual expense lines, use the field `expenseLines` instead.

          clear_item_lines: When `true`, removes all existing item lines associated with this check. To
              modify or add individual item lines, use the field `itemLines` instead.

          exchange_rate: The market exchange rate between this check's currency and the home currency in
              QuickBooks at the time of this transaction. Represented as a decimal value
              (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          expense_lines: The check's expense lines, each representing one line in this expense.

              **IMPORTANT**:

              1. Including this array in your update request will **REPLACE** all existing
                 expense lines for the check with this array. To keep any existing expense
                 lines, you must include them in this array even if they have not changed.
                 **Any expense lines not included will be removed.**

              2. To add a new expense line, include it here with the `id` field set to `-1`.

              3. If you do not wish to modify any expense lines, omit this field entirely to
                 keep them unchanged.

          is_queued_for_print: Indicates whether this check is included in the queue of documents for
              QuickBooks to print.

          item_group_lines: The check's item group lines, each representing a predefined set of items
              bundled together because they are commonly purchased together or grouped for
              faster entry.

              **IMPORTANT**:

              1. The check's item group lines (`itemGroupLines`) and item lines (`itemLines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `itemGroupLines` without `itemLines` removes all existing item lines.** To
                 keep a line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new item group line, include it here with the `id` field set to
                 `-1`.

              3. To leave the entire list unchanged, omit both `itemGroupLines` and
                 `itemLines`.

          item_line_order: Use this array to choose where new item lines and groups appear on the check.
              `itemLineOrder` lists one value per row you keep or add, from top to bottom.
              `item_line` means the next row in `itemLines`. `item_group_line` means the next
              row in `itemGroupLines`.

              For example, `itemGroupLines` lists groups A and B. `itemLines` lists A's
              service charge, then B's. Set each charge's `id` to `-1`. To put each charge
              directly below its group, set `itemLineOrder` to
              `["item_group_line", "item_line", "item_group_line", "item_line"]`. The four
              rows are `itemGroupLines[0]`, `itemLines[0]`, `itemGroupLines[1]`, and
              `itemLines[1]`.

              **IMPORTANT**: You choose only where new rows go. Keep existing rows in the
              relative order last returned in `itemLineOrder`. Otherwise, QuickBooks Desktop
              rejects the entire update (error `3290`, HTTP `502`, `QBD_REQUEST_ERROR`). Each
              group counts once. Do not count its lines or `expenseLines`. Invalid values or
              counts return HTTP `400` (`INVALID_PARAMETERS`).

              **NOTE**: Without `itemLineOrder`, a new line immediately follows the line you
              list before it in `itemLines`. If listed first in `itemLines`, it goes first. A
              new group goes directly before the next existing group you list in
              `itemGroupLines`. If there is none, it goes last.

          item_lines: The check's item lines, each representing the purchase of a specific item or
              service.

              **IMPORTANT**:

              1. The check's item lines (`itemLines`) and item group lines (`itemGroupLines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `itemLines` without `itemGroupLines` removes all existing item group lines.**
                 To keep a line or group unchanged, include an object with just its `id` in
                 the corresponding array. You do not need to list the lines inside an
                 unchanged group.

              2. To add a new item line, include it here with the `id` field set to `-1`.

              3. To leave the entire list unchanged, omit both `itemLines` and
                 `itemGroupLines`.

          memo: The memo that is printed on this check.

              Maximum length: 4095 characters.

          payee_id: The person or company who will receive this check.

          ref_number: The case-sensitive user-defined reference number for this check, which can be
              used to identify the transaction in QuickBooks. This value is not required to be
              unique and can be arbitrarily changed by the QuickBooks user.

              **IMPORTANT**: For checks, this field is the check number.

              Maximum length: 11 characters.

          sales_tax_code_id: The sales-tax code for this check, determining whether it is taxable or
              non-taxable. If set, this overrides any sales-tax codes defined on the payee.
              This can be overridden on the check's individual lines.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          transaction_date: The date written on this check, in ISO 8601 format (YYYY-MM-DD).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            body=maybe_transform(
                {
                    "revision_number": revision_number,
                    "address": address,
                    "apply_to_transactions": apply_to_transactions,
                    "bank_account_id": bank_account_id,
                    "clear_expense_lines": clear_expense_lines,
                    "clear_item_lines": clear_item_lines,
                    "exchange_rate": exchange_rate,
                    "expense_lines": expense_lines,
                    "is_queued_for_print": is_queued_for_print,
                    "item_group_lines": item_group_lines,
                    "item_line_order": item_line_order,
                    "item_lines": item_lines,
                    "memo": memo,
                    "payee_id": payee_id,
                    "ref_number": ref_number,
                    "sales_tax_code_id": sales_tax_code_id,
                    "transaction_date": transaction_date,
                },
                check_update_params.CheckUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        include_line_items: bool | Omit = omit,
        include_linked_transactions: bool | Omit = omit,
        limit: int | Omit = omit,
        payee_ids: SequenceNotStr[str] | Omit = omit,
        ref_number_contains: str | Omit = omit,
        ref_number_ends_with: str | Omit = omit,
        ref_number_from: str | Omit = omit,
        ref_numbers: SequenceNotStr[str] | Omit = omit,
        ref_number_starts_with: str | Omit = omit,
        ref_number_to: str | Omit = omit,
        transaction_date_from: Union[str, date] | Omit = omit,
        transaction_date_to: Union[str, date] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[Check]:
        """Returns a list of checks.

        Use the `cursor` parameter to paginate through the
        results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for checks associated with these accounts.

          currency_ids: Filter for checks in these currencies.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor.

          custom_field_owner_ids: The owners whose custom fields to return on checks. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for checks.

          ids: Filter for specific checks by their QuickBooks-assigned unique identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          include_line_items: Whether to include line items in the response. Defaults to `true`.

          include_linked_transactions: Whether to include linked transactions in the response. Defaults to `false`. For
              example, a payment linked to the corresponding check.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          payee_ids: Filter for checks addressed to these payees. These are the people or companies
              who will receive these checks.

          ref_number_contains: Filter for checks whose `refNumber` contains this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for checks whose `refNumber` ends with this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for checks whose `refNumber` is greater than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will begin with
              the first number of the list. Uses a numerical comparison for values that
              contain only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_numbers: Filter for specific checks by their ref-number(s), case-sensitive. In
              QuickBooks, ref-numbers are not required to be unique and can be arbitrarily
              changed by the QuickBooks user.

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ref_number_starts_with: Filter for checks whose `refNumber` starts with this substring. (For checks,
              this field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for checks whose `refNumber` is less than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will end with the
              last number of the list. Uses a numerical comparison for values that contain
              only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for checks whose `date` field is on or after this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for checks whose `date` field is on or before this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for checks updated on or after this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for checks updated on or before this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **end of the specified day** in the local timezone of the end-user's computer
                (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get_api_list(
            "/quickbooks-desktop/checks",
            page=SyncCursorPage[Check],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "cursor": cursor,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "ids": ids,
                        "include_line_items": include_line_items,
                        "include_linked_transactions": include_linked_transactions,
                        "limit": limit,
                        "payee_ids": payee_ids,
                        "ref_number_contains": ref_number_contains,
                        "ref_number_ends_with": ref_number_ends_with,
                        "ref_number_from": ref_number_from,
                        "ref_numbers": ref_numbers,
                        "ref_number_starts_with": ref_number_starts_with,
                        "ref_number_to": ref_number_to,
                        "transaction_date_from": transaction_date_from,
                        "transaction_date_to": transaction_date_to,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    check_list_params.CheckListParams,
                ),
            ),
            model=Check,
        )

    def delete(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckDeleteResponse:
        """Permanently deletes a check.

        The deletion will fail if the check is currently in
        use or has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to delete.

          conductor_end_user_id: The ID of the End-User to receive this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._delete(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckDeleteResponse,
        )

    def count(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        payee_ids: SequenceNotStr[str] | Omit = omit,
        ref_number_contains: str | Omit = omit,
        ref_number_ends_with: str | Omit = omit,
        ref_number_from: str | Omit = omit,
        ref_number_starts_with: str | Omit = omit,
        ref_number_to: str | Omit = omit,
        transaction_date_from: Union[str, date] | Omit = omit,
        transaction_date_to: Union[str, date] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Count:
        """
        Returns the total number of checks that match your filters, without fetching the
        records themselves. It accepts only the list operation's filter parameters. Only
        paginated lists return `remainingCount`, the number of records left after the
        current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for checks associated with these accounts.

          currency_ids: Filter for checks in these currencies.

          payee_ids: Filter for checks addressed to these payees. These are the people or companies
              who will receive these checks.

          ref_number_contains: Filter for checks whose `refNumber` contains this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for checks whose `refNumber` ends with this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for checks whose `refNumber` is greater than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will begin with
              the first number of the list. Uses a numerical comparison for values that
              contain only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_number_starts_with: Filter for checks whose `refNumber` starts with this substring. (For checks,
              this field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for checks whose `refNumber` is less than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will end with the
              last number of the list. Uses a numerical comparison for values that contain
              only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for checks whose `date` field is on or after this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for checks whose `date` field is on or before this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for checks updated on or after this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for checks updated on or before this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **end of the specified day** in the local timezone of the end-user's computer
                (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get(
            "/quickbooks-desktop/checks/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "payee_ids": payee_ids,
                        "ref_number_contains": ref_number_contains,
                        "ref_number_ends_with": ref_number_ends_with,
                        "ref_number_from": ref_number_from,
                        "ref_number_starts_with": ref_number_starts_with,
                        "ref_number_to": ref_number_to,
                        "transaction_date_from": transaction_date_from,
                        "transaction_date_to": transaction_date_to,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    check_count_params.CheckCountParams,
                ),
            ),
            cast_to=Count,
        )

    def set_custom_fields(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_fields: Iterable[check_set_custom_fields_params.CustomField] | Omit = omit,
        lines: Iterable[check_set_custom_fields_params.Line] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """Sets or clears custom field values on a check and its lines.

        Custom fields
        defined for items go on the lines, and those defined for customers, vendors, and
        employees go on the check itself. Each value you send replaces the existing
        value of its custom field. To clear a custom field's existing value, send an
        empty string. Custom fields you omit from your request keep their existing
        values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the check's `revisionNumber`. Use the `revisionNumber` returned in the response
        for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to set custom fields on.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_fields: The custom field values to set or clear on the check itself, not on its lines.
              Custom fields you leave out keep their values.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a check.

          lines: The lines of the check whose custom field values to set or clear. Lines you
              leave out are not changed.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a check.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/checks/{id}/set-custom-fields", id=id),
            body=maybe_transform(
                {
                    "custom_fields": custom_fields,
                    "lines": lines,
                },
                check_set_custom_fields_params.CheckSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    def void(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckVoidResponse:
        """
        Voids a check by setting its amount to zero while keeping a record of it in
        QuickBooks. The void will fail if the check is currently in use or has any
        linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to void.

          conductor_end_user_id: The ID of the End-User to receive this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/checks/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckVoidResponse,
        )


class AsyncChecksResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChecksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return AsyncChecksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChecksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return AsyncChecksResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        bank_account_id: str,
        transaction_date: Union[str, date],
        conductor_end_user_id: str,
        address: check_create_params.Address | Omit = omit,
        apply_to_transactions: Iterable[check_create_params.ApplyToTransaction] | Omit = omit,
        exchange_rate: float | Omit = omit,
        expense_lines: Iterable[check_create_params.ExpenseLine] | Omit = omit,
        external_id: str | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        item_group_lines: Iterable[check_create_params.ItemGroupLine] | Omit = omit,
        item_line_order: List[Literal["item_line", "item_group_line"]] | Omit = omit,
        item_lines: Iterable[check_create_params.ItemLine] | Omit = omit,
        memo: str | Omit = omit,
        payee_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """Creates a non-payroll check from a bank account.

        QuickBooks uses this request
        for direct expense disbursements; to pay vendor bills or payroll liabilities you
        must use the dedicated bill-payment or payroll transactions instead.

        Args:
          bank_account_id: The bank account from which the funds are being drawn for this check; e.g.,
              Checking or Savings. This check will decrease the balance of this account.

          transaction_date: The date written on this check, in ISO 8601 format (YYYY-MM-DD).

          conductor_end_user_id: The ID of the End-User to receive this request.

          address: The address that is printed on the check.

          apply_to_transactions: Transactions to be paid by this check. This will create a link between this
              check and the specified transactions.

              **IMPORTANT**: By default, QuickBooks will not return any information about the
              linked transactions in this endpoint's response even when this request is
              successful. To see the transactions linked via this field, refetch the check and
              check the `linkedTransactions` response field. If fetching a list of checks, you
              must also specify the parameter `includeLinkedTransactions=true` to see the
              `linkedTransactions` response field.

          exchange_rate: The market exchange rate between this check's currency and the home currency in
              QuickBooks at the time of this transaction. Represented as a decimal value
              (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          expense_lines: The check's expense lines, each representing one line in this expense.

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          is_queued_for_print: Indicates whether this check is included in the queue of documents for
              QuickBooks to print.

          item_group_lines: The check's item group lines, each representing a predefined set of items
              bundled together because they are commonly purchased together or grouped for
              faster entry.

          item_line_order: Use this array to choose where item lines and groups appear on the check.
              `itemLineOrder` lists one value for each row, from top to bottom. `item_line`
              means the next row in `itemLines`. `item_group_line` means the next row in
              `itemGroupLines`.

              For example, `itemGroupLines` lists groups A and B. `itemLines` lists A's
              service charge, then B's. To put each charge directly below its group, set
              `itemLineOrder` to
              `["item_group_line", "item_line", "item_group_line", "item_line"]`. The four
              rows are `itemGroupLines[0]`, `itemLines[0]`, `itemGroupLines[1]`, and
              `itemLines[1]`.

              **IMPORTANT**: Include one `item_line` per row in `itemLines` and one
              `item_group_line` per group in `itemGroupLines`. Do not count `expenseLines` or
              lines inside groups. Conductor rejects other values or incorrect counts with
              HTTP `400` (`INVALID_PARAMETERS`) before contacting QuickBooks Desktop.

              **NOTE**: If you omit `itemLineOrder`, QuickBooks Desktop places all rows from
              `itemLines` before those from `itemGroupLines`. Check `itemLineOrder` in the
              response to verify the stored order.

          item_lines: The check's item lines, each representing the purchase of a specific item or
              service.

          memo: The memo that is printed on this check.

              Maximum length: 4095 characters.

          payee_id: The person or company who will receive this check.

          ref_number: The case-sensitive user-defined reference number for this check, which can be
              used to identify the transaction in QuickBooks. This value is not required to be
              unique and can be arbitrarily changed by the QuickBooks user. When left blank in
              this create request, this field will be left blank in QuickBooks (i.e., it does
              _not_ auto-increment).

              **IMPORTANT**: For checks, this field is the check number.

              Maximum length: 11 characters.

          sales_tax_code_id: The sales-tax code for this check, determining whether it is taxable or
              non-taxable. If set, this overrides any sales-tax codes defined on the payee.
              This can be overridden on the check's individual lines.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            "/quickbooks-desktop/checks",
            body=await async_maybe_transform(
                {
                    "bank_account_id": bank_account_id,
                    "transaction_date": transaction_date,
                    "address": address,
                    "apply_to_transactions": apply_to_transactions,
                    "exchange_rate": exchange_rate,
                    "expense_lines": expense_lines,
                    "external_id": external_id,
                    "is_queued_for_print": is_queued_for_print,
                    "item_group_lines": item_group_lines,
                    "item_line_order": item_line_order,
                    "item_lines": item_lines,
                    "memo": memo,
                    "payee_id": payee_id,
                    "ref_number": ref_number,
                    "sales_tax_code_id": sales_tax_code_id,
                },
                check_create_params.CheckCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    async def retrieve(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """
        Retrieves a check by ID.

        **IMPORTANT**: If you need to fetch multiple specific checks by ID, use the list
        endpoint instead with the `ids` parameter. It accepts an array of IDs so you can
        batch the request into a single call, which is significantly faster.

        **NOTE**: The response automatically includes any linked transactions.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on checks. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for checks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._get(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids}, check_retrieve_params.CheckRetrieveParams
                ),
            ),
            cast_to=Check,
        )

    async def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        address: check_update_params.Address | Omit = omit,
        apply_to_transactions: Iterable[check_update_params.ApplyToTransaction] | Omit = omit,
        bank_account_id: str | Omit = omit,
        clear_expense_lines: bool | Omit = omit,
        clear_item_lines: bool | Omit = omit,
        exchange_rate: float | Omit = omit,
        expense_lines: Iterable[check_update_params.ExpenseLine] | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        item_group_lines: Iterable[check_update_params.ItemGroupLine] | Omit = omit,
        item_line_order: List[Literal["item_line", "item_group_line"]] | Omit = omit,
        item_lines: Iterable[check_update_params.ItemLine] | Omit = omit,
        memo: str | Omit = omit,
        payee_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        transaction_date: Union[str, date] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """
        Updates a standard check so you can adjust the issuing account, payee details,
        memo, transaction date, or expense and item lines. This request cannot modify
        checks created through the bill-payment workflow.

        **IMPORTANT**:

        1. The check's item lines (`itemLines`) and item group lines (`itemGroupLines`)
           share one list. If you include either array in your update, QuickBooks
           Desktop removes every entry in that list whose `id` you omit. **Sending
           `itemLines` without `itemGroupLines` removes all existing item group lines.**
           **Sending `itemGroupLines` without `itemLines` removes all existing item
           lines.** To keep a line or group unchanged, include an object with just its
           `id` in the corresponding array. You do not need to list the lines inside an
           unchanged group.

        2. To add a new item line or item group line, include it in the corresponding
           array with the `id` field set to `-1`.

        3. To leave the entire list unchanged, omit both `itemLines` and
           `itemGroupLines`.

        4. Expense lines form a separate list that QuickBooks Desktop replaces only if
           you include `expenseLines`.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to update.

          revision_number: The current QuickBooks-assigned revision number of the check object you are
              updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          address: The address that is printed on the check.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          apply_to_transactions: Transactions to be paid by this check. This will create a link between this
              check and the specified transactions.

              **IMPORTANT**: By default, QuickBooks will not return any information about the
              linked transactions in this endpoint's response even when this request is
              successful. To see the transactions linked via this field, refetch the check and
              check the `linkedTransactions` response field. If fetching a list of checks, you
              must also specify the parameter `includeLinkedTransactions=true` to see the
              `linkedTransactions` response field.

          bank_account_id: The bank account from which the funds are being drawn for this check; e.g.,
              Checking or Savings. This check will decrease the balance of this account.

          clear_expense_lines: When `true`, removes all existing expense lines associated with this check. To
              modify or add individual expense lines, use the field `expenseLines` instead.

          clear_item_lines: When `true`, removes all existing item lines associated with this check. To
              modify or add individual item lines, use the field `itemLines` instead.

          exchange_rate: The market exchange rate between this check's currency and the home currency in
              QuickBooks at the time of this transaction. Represented as a decimal value
              (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          expense_lines: The check's expense lines, each representing one line in this expense.

              **IMPORTANT**:

              1. Including this array in your update request will **REPLACE** all existing
                 expense lines for the check with this array. To keep any existing expense
                 lines, you must include them in this array even if they have not changed.
                 **Any expense lines not included will be removed.**

              2. To add a new expense line, include it here with the `id` field set to `-1`.

              3. If you do not wish to modify any expense lines, omit this field entirely to
                 keep them unchanged.

          is_queued_for_print: Indicates whether this check is included in the queue of documents for
              QuickBooks to print.

          item_group_lines: The check's item group lines, each representing a predefined set of items
              bundled together because they are commonly purchased together or grouped for
              faster entry.

              **IMPORTANT**:

              1. The check's item group lines (`itemGroupLines`) and item lines (`itemLines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `itemGroupLines` without `itemLines` removes all existing item lines.** To
                 keep a line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new item group line, include it here with the `id` field set to
                 `-1`.

              3. To leave the entire list unchanged, omit both `itemGroupLines` and
                 `itemLines`.

          item_line_order: Use this array to choose where new item lines and groups appear on the check.
              `itemLineOrder` lists one value per row you keep or add, from top to bottom.
              `item_line` means the next row in `itemLines`. `item_group_line` means the next
              row in `itemGroupLines`.

              For example, `itemGroupLines` lists groups A and B. `itemLines` lists A's
              service charge, then B's. Set each charge's `id` to `-1`. To put each charge
              directly below its group, set `itemLineOrder` to
              `["item_group_line", "item_line", "item_group_line", "item_line"]`. The four
              rows are `itemGroupLines[0]`, `itemLines[0]`, `itemGroupLines[1]`, and
              `itemLines[1]`.

              **IMPORTANT**: You choose only where new rows go. Keep existing rows in the
              relative order last returned in `itemLineOrder`. Otherwise, QuickBooks Desktop
              rejects the entire update (error `3290`, HTTP `502`, `QBD_REQUEST_ERROR`). Each
              group counts once. Do not count its lines or `expenseLines`. Invalid values or
              counts return HTTP `400` (`INVALID_PARAMETERS`).

              **NOTE**: Without `itemLineOrder`, a new line immediately follows the line you
              list before it in `itemLines`. If listed first in `itemLines`, it goes first. A
              new group goes directly before the next existing group you list in
              `itemGroupLines`. If there is none, it goes last.

          item_lines: The check's item lines, each representing the purchase of a specific item or
              service.

              **IMPORTANT**:

              1. The check's item lines (`itemLines`) and item group lines (`itemGroupLines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `itemLines` without `itemGroupLines` removes all existing item group lines.**
                 To keep a line or group unchanged, include an object with just its `id` in
                 the corresponding array. You do not need to list the lines inside an
                 unchanged group.

              2. To add a new item line, include it here with the `id` field set to `-1`.

              3. To leave the entire list unchanged, omit both `itemLines` and
                 `itemGroupLines`.

          memo: The memo that is printed on this check.

              Maximum length: 4095 characters.

          payee_id: The person or company who will receive this check.

          ref_number: The case-sensitive user-defined reference number for this check, which can be
              used to identify the transaction in QuickBooks. This value is not required to be
              unique and can be arbitrarily changed by the QuickBooks user.

              **IMPORTANT**: For checks, this field is the check number.

              Maximum length: 11 characters.

          sales_tax_code_id: The sales-tax code for this check, determining whether it is taxable or
              non-taxable. If set, this overrides any sales-tax codes defined on the payee.
              This can be overridden on the check's individual lines.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          transaction_date: The date written on this check, in ISO 8601 format (YYYY-MM-DD).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "revision_number": revision_number,
                    "address": address,
                    "apply_to_transactions": apply_to_transactions,
                    "bank_account_id": bank_account_id,
                    "clear_expense_lines": clear_expense_lines,
                    "clear_item_lines": clear_item_lines,
                    "exchange_rate": exchange_rate,
                    "expense_lines": expense_lines,
                    "is_queued_for_print": is_queued_for_print,
                    "item_group_lines": item_group_lines,
                    "item_line_order": item_line_order,
                    "item_lines": item_lines,
                    "memo": memo,
                    "payee_id": payee_id,
                    "ref_number": ref_number,
                    "sales_tax_code_id": sales_tax_code_id,
                    "transaction_date": transaction_date,
                },
                check_update_params.CheckUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        include_line_items: bool | Omit = omit,
        include_linked_transactions: bool | Omit = omit,
        limit: int | Omit = omit,
        payee_ids: SequenceNotStr[str] | Omit = omit,
        ref_number_contains: str | Omit = omit,
        ref_number_ends_with: str | Omit = omit,
        ref_number_from: str | Omit = omit,
        ref_numbers: SequenceNotStr[str] | Omit = omit,
        ref_number_starts_with: str | Omit = omit,
        ref_number_to: str | Omit = omit,
        transaction_date_from: Union[str, date] | Omit = omit,
        transaction_date_to: Union[str, date] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Check, AsyncCursorPage[Check]]:
        """Returns a list of checks.

        Use the `cursor` parameter to paginate through the
        results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for checks associated with these accounts.

          currency_ids: Filter for checks in these currencies.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor.

          custom_field_owner_ids: The owners whose custom fields to return on checks. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for checks.

          ids: Filter for specific checks by their QuickBooks-assigned unique identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          include_line_items: Whether to include line items in the response. Defaults to `true`.

          include_linked_transactions: Whether to include linked transactions in the response. Defaults to `false`. For
              example, a payment linked to the corresponding check.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          payee_ids: Filter for checks addressed to these payees. These are the people or companies
              who will receive these checks.

          ref_number_contains: Filter for checks whose `refNumber` contains this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for checks whose `refNumber` ends with this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for checks whose `refNumber` is greater than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will begin with
              the first number of the list. Uses a numerical comparison for values that
              contain only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_numbers: Filter for specific checks by their ref-number(s), case-sensitive. In
              QuickBooks, ref-numbers are not required to be unique and can be arbitrarily
              changed by the QuickBooks user.

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ref_number_starts_with: Filter for checks whose `refNumber` starts with this substring. (For checks,
              this field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for checks whose `refNumber` is less than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will end with the
              last number of the list. Uses a numerical comparison for values that contain
              only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for checks whose `date` field is on or after this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for checks whose `date` field is on or before this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for checks updated on or after this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for checks updated on or before this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **end of the specified day** in the local timezone of the end-user's computer
                (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get_api_list(
            "/quickbooks-desktop/checks",
            page=AsyncCursorPage[Check],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "cursor": cursor,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "ids": ids,
                        "include_line_items": include_line_items,
                        "include_linked_transactions": include_linked_transactions,
                        "limit": limit,
                        "payee_ids": payee_ids,
                        "ref_number_contains": ref_number_contains,
                        "ref_number_ends_with": ref_number_ends_with,
                        "ref_number_from": ref_number_from,
                        "ref_numbers": ref_numbers,
                        "ref_number_starts_with": ref_number_starts_with,
                        "ref_number_to": ref_number_to,
                        "transaction_date_from": transaction_date_from,
                        "transaction_date_to": transaction_date_to,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    check_list_params.CheckListParams,
                ),
            ),
            model=Check,
        )

    async def delete(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckDeleteResponse:
        """Permanently deletes a check.

        The deletion will fail if the check is currently in
        use or has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to delete.

          conductor_end_user_id: The ID of the End-User to receive this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._delete(
            path_template("/quickbooks-desktop/checks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckDeleteResponse,
        )

    async def count(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        payee_ids: SequenceNotStr[str] | Omit = omit,
        ref_number_contains: str | Omit = omit,
        ref_number_ends_with: str | Omit = omit,
        ref_number_from: str | Omit = omit,
        ref_number_starts_with: str | Omit = omit,
        ref_number_to: str | Omit = omit,
        transaction_date_from: Union[str, date] | Omit = omit,
        transaction_date_to: Union[str, date] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Count:
        """
        Returns the total number of checks that match your filters, without fetching the
        records themselves. It accepts only the list operation's filter parameters. Only
        paginated lists return `remainingCount`, the number of records left after the
        current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for checks associated with these accounts.

          currency_ids: Filter for checks in these currencies.

          payee_ids: Filter for checks addressed to these payees. These are the people or companies
              who will receive these checks.

          ref_number_contains: Filter for checks whose `refNumber` contains this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for checks whose `refNumber` ends with this substring. (For checks, this
              field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for checks whose `refNumber` is greater than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will begin with
              the first number of the list. Uses a numerical comparison for values that
              contain only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_number_starts_with: Filter for checks whose `refNumber` starts with this substring. (For checks,
              this field is the check number.)

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for checks whose `refNumber` is less than or equal to this value. (For
              checks, this field is the check number.) If omitted, the range will end with the
              last number of the list. Uses a numerical comparison for values that contain
              only digits; otherwise, uses a lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for checks whose `date` field is on or after this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for checks whose `date` field is on or before this date, in ISO 8601
              format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for checks updated on or after this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for checks updated on or before this date/time. Accepts the following ISO
              8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **end of the specified day** in the local timezone of the end-user's computer
                (e.g., `2025-01-01` → `2025-01-01T23:59:59`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._get(
            "/quickbooks-desktop/checks/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "payee_ids": payee_ids,
                        "ref_number_contains": ref_number_contains,
                        "ref_number_ends_with": ref_number_ends_with,
                        "ref_number_from": ref_number_from,
                        "ref_number_starts_with": ref_number_starts_with,
                        "ref_number_to": ref_number_to,
                        "transaction_date_from": transaction_date_from,
                        "transaction_date_to": transaction_date_to,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    check_count_params.CheckCountParams,
                ),
            ),
            cast_to=Count,
        )

    async def set_custom_fields(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_fields: Iterable[check_set_custom_fields_params.CustomField] | Omit = omit,
        lines: Iterable[check_set_custom_fields_params.Line] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Check:
        """Sets or clears custom field values on a check and its lines.

        Custom fields
        defined for items go on the lines, and those defined for customers, vendors, and
        employees go on the check itself. Each value you send replaces the existing
        value of its custom field. To clear a custom field's existing value, send an
        empty string. Custom fields you omit from your request keep their existing
        values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the check's `revisionNumber`. Use the `revisionNumber` returned in the response
        for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to set custom fields on.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_fields: The custom field values to set or clear on the check itself, not on its lines.
              Custom fields you leave out keep their values.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a check.

          lines: The lines of the check whose custom field values to set or clear. Lines you
              leave out are not changed.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a check.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/checks/{id}/set-custom-fields", id=id),
            body=await async_maybe_transform(
                {
                    "custom_fields": custom_fields,
                    "lines": lines,
                },
                check_set_custom_fields_params.CheckSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Check,
        )

    async def void(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CheckVoidResponse:
        """
        Voids a check by setting its amount to zero while keeping a record of it in
        QuickBooks. The void will fail if the check is currently in use or has any
        linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the check to void.

          conductor_end_user_id: The ID of the End-User to receive this request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/checks/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CheckVoidResponse,
        )


class ChecksResourceWithRawResponse:
    def __init__(self, checks: ChecksResource) -> None:
        self._checks = checks

        self.create = to_raw_response_wrapper(
            checks.create,
        )
        self.retrieve = to_raw_response_wrapper(
            checks.retrieve,
        )
        self.update = to_raw_response_wrapper(
            checks.update,
        )
        self.list = to_raw_response_wrapper(
            checks.list,
        )
        self.delete = to_raw_response_wrapper(
            checks.delete,
        )
        self.count = to_raw_response_wrapper(
            checks.count,
        )
        self.set_custom_fields = to_raw_response_wrapper(
            checks.set_custom_fields,
        )
        self.void = to_raw_response_wrapper(
            checks.void,
        )


class AsyncChecksResourceWithRawResponse:
    def __init__(self, checks: AsyncChecksResource) -> None:
        self._checks = checks

        self.create = async_to_raw_response_wrapper(
            checks.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            checks.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            checks.update,
        )
        self.list = async_to_raw_response_wrapper(
            checks.list,
        )
        self.delete = async_to_raw_response_wrapper(
            checks.delete,
        )
        self.count = async_to_raw_response_wrapper(
            checks.count,
        )
        self.set_custom_fields = async_to_raw_response_wrapper(
            checks.set_custom_fields,
        )
        self.void = async_to_raw_response_wrapper(
            checks.void,
        )


class ChecksResourceWithStreamingResponse:
    def __init__(self, checks: ChecksResource) -> None:
        self._checks = checks

        self.create = to_streamed_response_wrapper(
            checks.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            checks.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            checks.update,
        )
        self.list = to_streamed_response_wrapper(
            checks.list,
        )
        self.delete = to_streamed_response_wrapper(
            checks.delete,
        )
        self.count = to_streamed_response_wrapper(
            checks.count,
        )
        self.set_custom_fields = to_streamed_response_wrapper(
            checks.set_custom_fields,
        )
        self.void = to_streamed_response_wrapper(
            checks.void,
        )


class AsyncChecksResourceWithStreamingResponse:
    def __init__(self, checks: AsyncChecksResource) -> None:
        self._checks = checks

        self.create = async_to_streamed_response_wrapper(
            checks.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            checks.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            checks.update,
        )
        self.list = async_to_streamed_response_wrapper(
            checks.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            checks.delete,
        )
        self.count = async_to_streamed_response_wrapper(
            checks.count,
        )
        self.set_custom_fields = async_to_streamed_response_wrapper(
            checks.set_custom_fields,
        )
        self.void = async_to_streamed_response_wrapper(
            checks.void,
        )
