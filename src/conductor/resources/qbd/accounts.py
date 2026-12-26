# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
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
    account_list_params,
    account_count_params,
    account_create_params,
    account_update_params,
    account_retrieve_params,
    account_set_custom_fields_params,
)
from ..._base_client import make_request_options
from ...types.qbd.account import Account
from ...types.shared.count import Count
from ...types.qbd.account_list_response import AccountListResponse

__all__ = ["AccountsResource", "AsyncAccountsResource"]


class AccountsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AccountsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return AccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return AccountsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ],
        name: str,
        conductor_end_user_id: str,
        account_number: str | Omit = omit,
        bank_account_number: str | Omit = omit,
        currency_id: str | Omit = omit,
        description: str | Omit = omit,
        is_active: bool | Omit = omit,
        opening_balance: str | Omit = omit,
        opening_balance_date: Union[str, date] | Omit = omit,
        parent_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        tax_line_id: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Creates a new financial account.

        QuickBooks requires you to pick a supported
        account type for the chart of accounts, and non-posting types can’t be created
        through the API.

        Args:
          account_type: The classification of this account, indicating its purpose within the chart of
              accounts.

              **NOTE**: You cannot create an account of type `non_posting` through the API
              because QuickBooks creates these accounts behind the scenes.

          name: The case-insensitive name of this account. Not guaranteed to be unique because
              it does not include the names of its hierarchical parent objects like `fullName`
              does. For example, two accounts could both have the `name` "Accounts-Payable",
              but they could have unique `fullName` values, such as
              "Corporate:Accounts-Payable" and "Finance:Accounts-Payable".

              Maximum length: 31 characters.

          conductor_end_user_id: The ID of the End-User to receive this request.

          account_number: The account's account number, which appears in the QuickBooks chart of accounts,
              reports, and graphs.

              Note that if the "Use Account Numbers" preference is turned off in QuickBooks,
              the account number may not be visible in the user interface, but it can still be
              set and retrieved through the API.

              Maximum length: 7 characters.

          bank_account_number: The bank account number or identifying note for this account. Access to this
              field may be restricted based on permissions.

              Maximum length: 25 characters.

          currency_id: The account's currency. For built-in currencies, the name and code are standard
              ISO 4217 international values. For user-defined currencies, all values are
              editable.

          description: A description of this account.

              Maximum length: 200 characters.

          is_active: Indicates whether this account is active. Inactive objects are typically hidden
              from views and reports in QuickBooks. Defaults to `true`.

          opening_balance: The amount of money in, or the value of, this account as of
              `openingBalanceDate`, represented as a decimal string. On a bank statement, this
              would be the amount of money in the account at the beginning of the statement
              period.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          opening_balance_date: The date of the opening balance of this account, in ISO 8601 format
              (YYYY-MM-DD).

          parent_id: The parent account one level above this one in the hierarchy. For example, if
              this account has a `fullName` of "Corporate:Accounts-Payable", its parent has a
              `fullName` of "Corporate". If this account is at the top level, this field will
              be `null`.

          sales_tax_code_id: The default sales-tax code for transactions with this account, determining
              whether the transactions are taxable or non-taxable. This can be overridden at
              the transaction or transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          tax_line_id: The identifier of the tax line associated with this account. You can see a list
              of all available values for this field by calling the endpoint for account tax
              lines.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            "/quickbooks-desktop/accounts",
            body=maybe_transform(
                {
                    "account_type": account_type,
                    "name": name,
                    "account_number": account_number,
                    "bank_account_number": bank_account_number,
                    "currency_id": currency_id,
                    "description": description,
                    "is_active": is_active,
                    "opening_balance": opening_balance,
                    "opening_balance_date": opening_balance_date,
                    "parent_id": parent_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "tax_line_id": tax_line_id,
                },
                account_create_params.AccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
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
    ) -> Account:
        """
        Retrieves an account by ID.

        **IMPORTANT:** If you need to fetch multiple specific accounts by ID, use the
        list endpoint instead with the `ids` parameter. It accepts an array of IDs so
        you can batch the request into a single call, which is significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on accounts. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for accounts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get(
            path_template("/quickbooks-desktop/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids}, account_retrieve_params.AccountRetrieveParams
                ),
            ),
            cast_to=Account,
        )

    def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        account_number: str | Omit = omit,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        bank_account_number: str | Omit = omit,
        currency_id: str | Omit = omit,
        description: str | Omit = omit,
        is_active: bool | Omit = omit,
        name: str | Omit = omit,
        opening_balance: str | Omit = omit,
        opening_balance_date: Union[str, date] | Omit = omit,
        parent_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        tax_line_id: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Updates an existing financial account.

        You can rename the account, adjust
        numbering, or change supported attributes, but QuickBooks won’t let you convert
        it to a non-posting type via the API.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to update.

          revision_number: The current QuickBooks-assigned revision number of the account object you are
              updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          account_number: The account's account number, which appears in the QuickBooks chart of accounts,
              reports, and graphs.

              Note that if the "Use Account Numbers" preference is turned off in QuickBooks,
              the account number may not be visible in the user interface, but it can still be
              set and retrieved through the API.

              Maximum length: 7 characters.

          account_type: The classification of this account, indicating its purpose within the chart of
              accounts.

              **NOTE**: You cannot create an account of type `non_posting` through the API
              because QuickBooks creates these accounts behind the scenes.

          bank_account_number: The bank account number or identifying note for this account. Access to this
              field may be restricted based on permissions.

              Maximum length: 25 characters.

          currency_id: The account's currency. For built-in currencies, the name and code are standard
              ISO 4217 international values. For user-defined currencies, all values are
              editable.

          description: A description of this account.

              Maximum length: 200 characters.

          is_active: Indicates whether this account is active. Inactive objects are typically hidden
              from views and reports in QuickBooks. Defaults to `true`.

          name: The case-insensitive name of this account. Not guaranteed to be unique because
              it does not include the names of its hierarchical parent objects like `fullName`
              does. For example, two accounts could both have the `name` "Accounts-Payable",
              but they could have unique `fullName` values, such as
              "Corporate:Accounts-Payable" and "Finance:Accounts-Payable".

              Maximum length: 31 characters.

          opening_balance: The amount of money in, or the value of, this account as of
              `openingBalanceDate`, represented as a decimal string. On a bank statement, this
              would be the amount of money in the account at the beginning of the statement
              period.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          opening_balance_date: The date of the opening balance of this account, in ISO 8601 format
              (YYYY-MM-DD).

          parent_id: The parent account one level above this one in the hierarchy. For example, if
              this account has a `fullName` of "Corporate:Accounts-Payable", its parent has a
              `fullName` of "Corporate". If this account is at the top level, this field will
              be `null`.

          sales_tax_code_id: The default sales-tax code for transactions with this account, determining
              whether the transactions are taxable or non-taxable. This can be overridden at
              the transaction or transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          tax_line_id: The identifier of the tax line associated with this account. You can see a list
              of all available values for this field by calling the endpoint for account tax
              lines.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/accounts/{id}", id=id),
            body=maybe_transform(
                {
                    "revision_number": revision_number,
                    "account_number": account_number,
                    "account_type": account_type,
                    "bank_account_number": bank_account_number,
                    "currency_id": currency_id,
                    "description": description,
                    "is_active": is_active,
                    "name": name,
                    "opening_balance": opening_balance,
                    "opening_balance_date": opening_balance_date,
                    "parent_id": parent_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "tax_line_id": tax_line_id,
                },
                account_update_params.AccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        full_names: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        name_contains: str | Omit = omit,
        name_ends_with: str | Omit = omit,
        name_from: str | Omit = omit,
        name_starts_with: str | Omit = omit,
        name_to: str | Omit = omit,
        status: Literal["active", "all", "inactive"] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountListResponse:
        """
        Returns a list of accounts.

        **NOTE:** QuickBooks Desktop does not support pagination for accounts; hence,
        there is no `cursor` parameter. Users typically have few accounts.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_type: Filter for accounts of this type.

          currency_ids: Filter for accounts in these currencies.

          custom_field_owner_ids: The owners whose custom fields to return on accounts. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for accounts.

          full_names: Filter for specific accounts by their full-name(s), case-insensitive. Like `id`,
              `fullName` is a unique identifier for an account, formed by by combining the
              names of its parent objects with its own `name`, separated by colons. For
              example, if an account is under "Corporate" and has the `name`
              "Accounts-Payable", its `fullName` would be "Corporate:Accounts-Payable".

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ids: Filter for specific accounts by their QuickBooks-assigned unique identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          limit: The maximum number of objects to return.

              **IMPORTANT**: QuickBooks Desktop does not support cursor-based pagination for
              accounts, so this parameter only limits the response size.

              When this parameter is omitted, the endpoint returns all accounts without limit,
              unlike paginated endpoints which default to 150 records.

          name_contains: Filter for accounts whose `fullName` contains this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for accounts whose `fullName` ends with this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for accounts whose `fullName` sorts at or after this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters.

              **IMPORTANT**: Even when you set `nameFrom` or `nameTo`, QuickBooks returns
              accounts in its own internal order, not sorted by name. Do not use these
              parameters to page through accounts.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for accounts whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for accounts whose `fullName` sorts at or before this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters. If you also set `nameFrom`, it must not sort after this
              value, or QuickBooks returns an error.

              **IMPORTANT**: Even when you set `nameFrom` or `nameTo`, QuickBooks returns
              accounts in its own internal order, not sorted by name. Do not use these
              parameters to page through accounts.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for accounts that are active, inactive, or both.

          updated_after: Filter for accounts updated on or after this date/time. Accepts the following
              ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for accounts updated on or before this date/time. Accepts the following
              ISO 8601 formats:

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
            "/quickbooks-desktop/accounts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_type": account_type,
                        "currency_ids": currency_ids,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "full_names": full_names,
                        "ids": ids,
                        "limit": limit,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            cast_to=AccountListResponse,
        )

    def count(
        self,
        *,
        conductor_end_user_id: str,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        name_contains: str | Omit = omit,
        name_ends_with: str | Omit = omit,
        name_from: str | Omit = omit,
        name_starts_with: str | Omit = omit,
        name_to: str | Omit = omit,
        status: Literal["active", "all", "inactive"] | Omit = omit,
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
        Returns the total number of accounts that match your filters, without fetching
        the records themselves. It accepts only the list operation's filter parameters.
        Only paginated lists return `remainingCount`, the number of records left after
        the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_type: Filter for accounts of this type.

          currency_ids: Filter for accounts in these currencies.

          name_contains: Filter for accounts whose `fullName` contains this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for accounts whose `fullName` ends with this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for accounts whose `fullName` sorts at or after this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for accounts whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for accounts whose `fullName` sorts at or before this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters. If you also set `nameFrom`, it must not sort after this
              value, or QuickBooks returns an error.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for accounts that are active, inactive, or both.

          updated_after: Filter for accounts updated on or after this date/time. Accepts the following
              ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for accounts updated on or before this date/time. Accepts the following
              ISO 8601 formats:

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
            "/quickbooks-desktop/accounts/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_type": account_type,
                        "currency_ids": currency_ids,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    account_count_params.AccountCountParams,
                ),
            ),
            cast_to=Count,
        )

    def set_custom_fields(
        self,
        id: str,
        *,
        custom_fields: Iterable[account_set_custom_fields_params.CustomField],
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Sets or clears custom field values on an account.

        Each value you send replaces
        the existing value of its custom field. To clear a custom field's existing
        value, send an empty string. Custom fields you omit from your request keep their
        existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the account's `revisionNumber`. Use the `revisionNumber` returned in the
        response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to set custom fields
              on.

          custom_fields: The custom field values to set or clear on the account. Custom fields you leave
              out keep their values.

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
            path_template("/quickbooks-desktop/accounts/{id}/set-custom-fields", id=id),
            body=maybe_transform(
                {"custom_fields": custom_fields}, account_set_custom_fields_params.AccountSetCustomFieldsParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )


class AsyncAccountsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAccountsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return AsyncAccountsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ],
        name: str,
        conductor_end_user_id: str,
        account_number: str | Omit = omit,
        bank_account_number: str | Omit = omit,
        currency_id: str | Omit = omit,
        description: str | Omit = omit,
        is_active: bool | Omit = omit,
        opening_balance: str | Omit = omit,
        opening_balance_date: Union[str, date] | Omit = omit,
        parent_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        tax_line_id: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Creates a new financial account.

        QuickBooks requires you to pick a supported
        account type for the chart of accounts, and non-posting types can’t be created
        through the API.

        Args:
          account_type: The classification of this account, indicating its purpose within the chart of
              accounts.

              **NOTE**: You cannot create an account of type `non_posting` through the API
              because QuickBooks creates these accounts behind the scenes.

          name: The case-insensitive name of this account. Not guaranteed to be unique because
              it does not include the names of its hierarchical parent objects like `fullName`
              does. For example, two accounts could both have the `name` "Accounts-Payable",
              but they could have unique `fullName` values, such as
              "Corporate:Accounts-Payable" and "Finance:Accounts-Payable".

              Maximum length: 31 characters.

          conductor_end_user_id: The ID of the End-User to receive this request.

          account_number: The account's account number, which appears in the QuickBooks chart of accounts,
              reports, and graphs.

              Note that if the "Use Account Numbers" preference is turned off in QuickBooks,
              the account number may not be visible in the user interface, but it can still be
              set and retrieved through the API.

              Maximum length: 7 characters.

          bank_account_number: The bank account number or identifying note for this account. Access to this
              field may be restricted based on permissions.

              Maximum length: 25 characters.

          currency_id: The account's currency. For built-in currencies, the name and code are standard
              ISO 4217 international values. For user-defined currencies, all values are
              editable.

          description: A description of this account.

              Maximum length: 200 characters.

          is_active: Indicates whether this account is active. Inactive objects are typically hidden
              from views and reports in QuickBooks. Defaults to `true`.

          opening_balance: The amount of money in, or the value of, this account as of
              `openingBalanceDate`, represented as a decimal string. On a bank statement, this
              would be the amount of money in the account at the beginning of the statement
              period.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          opening_balance_date: The date of the opening balance of this account, in ISO 8601 format
              (YYYY-MM-DD).

          parent_id: The parent account one level above this one in the hierarchy. For example, if
              this account has a `fullName` of "Corporate:Accounts-Payable", its parent has a
              `fullName` of "Corporate". If this account is at the top level, this field will
              be `null`.

          sales_tax_code_id: The default sales-tax code for transactions with this account, determining
              whether the transactions are taxable or non-taxable. This can be overridden at
              the transaction or transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          tax_line_id: The identifier of the tax line associated with this account. You can see a list
              of all available values for this field by calling the endpoint for account tax
              lines.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            "/quickbooks-desktop/accounts",
            body=await async_maybe_transform(
                {
                    "account_type": account_type,
                    "name": name,
                    "account_number": account_number,
                    "bank_account_number": bank_account_number,
                    "currency_id": currency_id,
                    "description": description,
                    "is_active": is_active,
                    "opening_balance": opening_balance,
                    "opening_balance_date": opening_balance_date,
                    "parent_id": parent_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "tax_line_id": tax_line_id,
                },
                account_create_params.AccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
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
    ) -> Account:
        """
        Retrieves an account by ID.

        **IMPORTANT:** If you need to fetch multiple specific accounts by ID, use the
        list endpoint instead with the `ids` parameter. It accepts an array of IDs so
        you can batch the request into a single call, which is significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on accounts. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for accounts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._get(
            path_template("/quickbooks-desktop/accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids}, account_retrieve_params.AccountRetrieveParams
                ),
            ),
            cast_to=Account,
        )

    async def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        account_number: str | Omit = omit,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        bank_account_number: str | Omit = omit,
        currency_id: str | Omit = omit,
        description: str | Omit = omit,
        is_active: bool | Omit = omit,
        name: str | Omit = omit,
        opening_balance: str | Omit = omit,
        opening_balance_date: Union[str, date] | Omit = omit,
        parent_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        tax_line_id: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Updates an existing financial account.

        You can rename the account, adjust
        numbering, or change supported attributes, but QuickBooks won’t let you convert
        it to a non-posting type via the API.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to update.

          revision_number: The current QuickBooks-assigned revision number of the account object you are
              updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          account_number: The account's account number, which appears in the QuickBooks chart of accounts,
              reports, and graphs.

              Note that if the "Use Account Numbers" preference is turned off in QuickBooks,
              the account number may not be visible in the user interface, but it can still be
              set and retrieved through the API.

              Maximum length: 7 characters.

          account_type: The classification of this account, indicating its purpose within the chart of
              accounts.

              **NOTE**: You cannot create an account of type `non_posting` through the API
              because QuickBooks creates these accounts behind the scenes.

          bank_account_number: The bank account number or identifying note for this account. Access to this
              field may be restricted based on permissions.

              Maximum length: 25 characters.

          currency_id: The account's currency. For built-in currencies, the name and code are standard
              ISO 4217 international values. For user-defined currencies, all values are
              editable.

          description: A description of this account.

              Maximum length: 200 characters.

          is_active: Indicates whether this account is active. Inactive objects are typically hidden
              from views and reports in QuickBooks. Defaults to `true`.

          name: The case-insensitive name of this account. Not guaranteed to be unique because
              it does not include the names of its hierarchical parent objects like `fullName`
              does. For example, two accounts could both have the `name` "Accounts-Payable",
              but they could have unique `fullName` values, such as
              "Corporate:Accounts-Payable" and "Finance:Accounts-Payable".

              Maximum length: 31 characters.

          opening_balance: The amount of money in, or the value of, this account as of
              `openingBalanceDate`, represented as a decimal string. On a bank statement, this
              would be the amount of money in the account at the beginning of the statement
              period.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          opening_balance_date: The date of the opening balance of this account, in ISO 8601 format
              (YYYY-MM-DD).

          parent_id: The parent account one level above this one in the hierarchy. For example, if
              this account has a `fullName` of "Corporate:Accounts-Payable", its parent has a
              `fullName` of "Corporate". If this account is at the top level, this field will
              be `null`.

          sales_tax_code_id: The default sales-tax code for transactions with this account, determining
              whether the transactions are taxable or non-taxable. This can be overridden at
              the transaction or transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          tax_line_id: The identifier of the tax line associated with this account. You can see a list
              of all available values for this field by calling the endpoint for account tax
              lines.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/accounts/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "revision_number": revision_number,
                    "account_number": account_number,
                    "account_type": account_type,
                    "bank_account_number": bank_account_number,
                    "currency_id": currency_id,
                    "description": description,
                    "is_active": is_active,
                    "name": name,
                    "opening_balance": opening_balance,
                    "opening_balance_date": opening_balance_date,
                    "parent_id": parent_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "tax_line_id": tax_line_id,
                },
                account_update_params.AccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )

    async def list(
        self,
        *,
        conductor_end_user_id: str,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        full_names: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        limit: int | Omit = omit,
        name_contains: str | Omit = omit,
        name_ends_with: str | Omit = omit,
        name_from: str | Omit = omit,
        name_starts_with: str | Omit = omit,
        name_to: str | Omit = omit,
        status: Literal["active", "all", "inactive"] | Omit = omit,
        updated_after: str | Omit = omit,
        updated_before: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AccountListResponse:
        """
        Returns a list of accounts.

        **NOTE:** QuickBooks Desktop does not support pagination for accounts; hence,
        there is no `cursor` parameter. Users typically have few accounts.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_type: Filter for accounts of this type.

          currency_ids: Filter for accounts in these currencies.

          custom_field_owner_ids: The owners whose custom fields to return on accounts. Defaults to `["0"]`, the
              public custom fields people create and see in QuickBooks. For an application's
              private custom fields, list its owner ID, a GUID in braces. Only listed owners
              are returned, so keep `"0"` for the public ones. QuickBooks rejects the whole
              request if a listed private owner has no custom fields for accounts.

          full_names: Filter for specific accounts by their full-name(s), case-insensitive. Like `id`,
              `fullName` is a unique identifier for an account, formed by by combining the
              names of its parent objects with its own `name`, separated by colons. For
              example, if an account is under "Corporate" and has the `name`
              "Accounts-Payable", its `fullName` would be "Corporate:Accounts-Payable".

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ids: Filter for specific accounts by their QuickBooks-assigned unique identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          limit: The maximum number of objects to return.

              **IMPORTANT**: QuickBooks Desktop does not support cursor-based pagination for
              accounts, so this parameter only limits the response size.

              When this parameter is omitted, the endpoint returns all accounts without limit,
              unlike paginated endpoints which default to 150 records.

          name_contains: Filter for accounts whose `fullName` contains this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for accounts whose `fullName` ends with this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for accounts whose `fullName` sorts at or after this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters.

              **IMPORTANT**: Even when you set `nameFrom` or `nameTo`, QuickBooks returns
              accounts in its own internal order, not sorted by name. Do not use these
              parameters to page through accounts.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for accounts whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for accounts whose `fullName` sorts at or before this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters. If you also set `nameFrom`, it must not sort after this
              value, or QuickBooks returns an error.

              **IMPORTANT**: Even when you set `nameFrom` or `nameTo`, QuickBooks returns
              accounts in its own internal order, not sorted by name. Do not use these
              parameters to page through accounts.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for accounts that are active, inactive, or both.

          updated_after: Filter for accounts updated on or after this date/time. Accepts the following
              ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for accounts updated on or before this date/time. Accepts the following
              ISO 8601 formats:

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
            "/quickbooks-desktop/accounts",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "account_type": account_type,
                        "currency_ids": currency_ids,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "full_names": full_names,
                        "ids": ids,
                        "limit": limit,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    account_list_params.AccountListParams,
                ),
            ),
            cast_to=AccountListResponse,
        )

    async def count(
        self,
        *,
        conductor_end_user_id: str,
        account_type: Literal[
            "accounts_payable",
            "accounts_receivable",
            "bank",
            "cost_of_goods_sold",
            "credit_card",
            "equity",
            "expense",
            "fixed_asset",
            "income",
            "long_term_liability",
            "non_posting",
            "other_asset",
            "other_current_asset",
            "other_current_liability",
            "other_expense",
            "other_income",
        ]
        | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        name_contains: str | Omit = omit,
        name_ends_with: str | Omit = omit,
        name_from: str | Omit = omit,
        name_starts_with: str | Omit = omit,
        name_to: str | Omit = omit,
        status: Literal["active", "all", "inactive"] | Omit = omit,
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
        Returns the total number of accounts that match your filters, without fetching
        the records themselves. It accepts only the list operation's filter parameters.
        Only paginated lists return `remainingCount`, the number of records left after
        the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_type: Filter for accounts of this type.

          currency_ids: Filter for accounts in these currencies.

          name_contains: Filter for accounts whose `fullName` contains this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for accounts whose `fullName` ends with this substring, case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for accounts whose `fullName` sorts at or after this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for accounts whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for accounts whose `fullName` sorts at or before this value (inclusive),
              compared case-insensitively in QuickBooks' sort order: punctuation first, then
              digits, then letters. If you also set `nameFrom`, it must not sort after this
              value, or QuickBooks returns an error.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for accounts that are active, inactive, or both.

          updated_after: Filter for accounts updated on or after this date/time. Accepts the following
              ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for accounts updated on or before this date/time. Accepts the following
              ISO 8601 formats:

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
            "/quickbooks-desktop/accounts/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "account_type": account_type,
                        "currency_ids": currency_ids,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    account_count_params.AccountCountParams,
                ),
            ),
            cast_to=Count,
        )

    async def set_custom_fields(
        self,
        id: str,
        *,
        custom_fields: Iterable[account_set_custom_fields_params.CustomField],
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Account:
        """Sets or clears custom field values on an account.

        Each value you send replaces
        the existing value of its custom field. To clear a custom field's existing
        value, send an empty string. Custom fields you omit from your request keep their
        existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the account's `revisionNumber`. Use the `revisionNumber` returned in the
        response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the account to set custom fields
              on.

          custom_fields: The custom field values to set or clear on the account. Custom fields you leave
              out keep their values.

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
            path_template("/quickbooks-desktop/accounts/{id}/set-custom-fields", id=id),
            body=await async_maybe_transform(
                {"custom_fields": custom_fields}, account_set_custom_fields_params.AccountSetCustomFieldsParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Account,
        )


class AccountsResourceWithRawResponse:
    def __init__(self, accounts: AccountsResource) -> None:
        self._accounts = accounts

        self.create = to_raw_response_wrapper(
            accounts.create,
        )
        self.retrieve = to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.update = to_raw_response_wrapper(
            accounts.update,
        )
        self.list = to_raw_response_wrapper(
            accounts.list,
        )
        self.count = to_raw_response_wrapper(
            accounts.count,
        )
        self.set_custom_fields = to_raw_response_wrapper(
            accounts.set_custom_fields,
        )


class AsyncAccountsResourceWithRawResponse:
    def __init__(self, accounts: AsyncAccountsResource) -> None:
        self._accounts = accounts

        self.create = async_to_raw_response_wrapper(
            accounts.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            accounts.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            accounts.update,
        )
        self.list = async_to_raw_response_wrapper(
            accounts.list,
        )
        self.count = async_to_raw_response_wrapper(
            accounts.count,
        )
        self.set_custom_fields = async_to_raw_response_wrapper(
            accounts.set_custom_fields,
        )


class AccountsResourceWithStreamingResponse:
    def __init__(self, accounts: AccountsResource) -> None:
        self._accounts = accounts

        self.create = to_streamed_response_wrapper(
            accounts.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            accounts.update,
        )
        self.list = to_streamed_response_wrapper(
            accounts.list,
        )
        self.count = to_streamed_response_wrapper(
            accounts.count,
        )
        self.set_custom_fields = to_streamed_response_wrapper(
            accounts.set_custom_fields,
        )


class AsyncAccountsResourceWithStreamingResponse:
    def __init__(self, accounts: AsyncAccountsResource) -> None:
        self._accounts = accounts

        self.create = async_to_streamed_response_wrapper(
            accounts.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            accounts.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            accounts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            accounts.list,
        )
        self.count = async_to_streamed_response_wrapper(
            accounts.count,
        )
        self.set_custom_fields = async_to_streamed_response_wrapper(
            accounts.set_custom_fields,
        )
