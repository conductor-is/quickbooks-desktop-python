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
    sales_receipt_list_params,
    sales_receipt_count_params,
    sales_receipt_create_params,
    sales_receipt_update_params,
    sales_receipt_retrieve_params,
    sales_receipt_set_custom_fields_params,
)
from ...pagination import SyncCursorPage, AsyncCursorPage
from ...types.count import Count
from ..._base_client import AsyncPaginator, make_request_options
from ...types.qbd.sales_receipt import SalesReceipt
from ...types.qbd.sales_receipt_void_response import SalesReceiptVoidResponse
from ...types.qbd.sales_receipt_delete_response import SalesReceiptDeleteResponse

__all__ = ["SalesReceiptsResource", "AsyncSalesReceiptsResource"]


class SalesReceiptsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SalesReceiptsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return SalesReceiptsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SalesReceiptsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return SalesReceiptsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        transaction_date: Union[str, date],
        conductor_end_user_id: str,
        billing_address: sales_receipt_create_params.BillingAddress | Omit = omit,
        check_number: str | Omit = omit,
        class_id: str | Omit = omit,
        credit_card_transaction: sales_receipt_create_params.CreditCardTransaction | Omit = omit,
        customer_id: str | Omit = omit,
        customer_message_id: str | Omit = omit,
        deposit_to_account_id: str | Omit = omit,
        document_template_id: str | Omit = omit,
        due_date: Union[str, date] | Omit = omit,
        exchange_rate: float | Omit = omit,
        external_id: str | Omit = omit,
        is_pending: bool | Omit = omit,
        is_queued_for_email: bool | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        line_groups: Iterable[sales_receipt_create_params.LineGroup] | Omit = omit,
        line_order: List[Literal["line", "line_group"]] | Omit = omit,
        lines: Iterable[sales_receipt_create_params.Line] | Omit = omit,
        memo: str | Omit = omit,
        other_custom_field: str | Omit = omit,
        payment_method_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_representative_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sales_tax_item_id: str | Omit = omit,
        shipment_origin: str | Omit = omit,
        shipping_address: sales_receipt_create_params.ShippingAddress | Omit = omit,
        shipping_date: Union[str, date] | Omit = omit,
        shipping_method_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Creates a sales receipt for a sale paid in full.

        If you include credit card
        transaction details, QuickBooks requires the payment method to reference a
        credit card type and automatically deposits the funds to Undeposited Funds
        rather than a specific bank account.

        Args:
          transaction_date: The date of this sales receipt, in ISO 8601 format (YYYY-MM-DD).

          conductor_end_user_id: The ID of the End-User to receive this request.

          billing_address: The sales receipt's billing address.

          check_number: The check number of a check received for this sales receipt.

              Maximum length: 25 characters.

          class_id: The sales receipt's class. Classes can be used to categorize objects into
              meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default. A class defined here is
              automatically used in this sales receipt's line items unless overridden at the
              line item level.

          credit_card_transaction: The credit card transaction data for this sales receipt's payment when using
              QuickBooks Merchant Services (QBMS). If specifying this field, you must also
              specify the `paymentMethod` field.

          customer_id: The customer or customer-job to which the payment for this sales receipt is
              credited.

          customer_message_id: The message to display to the customer on the sales receipt.

          deposit_to_account_id: The account where the funds for this sales receipt will be or have been
              deposited.

          document_template_id: The predefined template in QuickBooks that determines the layout and formatting
              for this sales receipt when printed or displayed.

          due_date: The date by which this sales receipt must be paid, in ISO 8601 format
              (YYYY-MM-DD).

              **NOTE**: For sales receipts, this field is often `null` because sales receipts
              are generally used for point-of-sale payments, where full payment is received at
              the time of purchase.

          exchange_rate: The market exchange rate between this sales receipt's currency and the home
              currency in QuickBooks at the time of this transaction. Represented as a decimal
              value (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          is_pending: Indicates whether this sales receipt has not been completed.

          is_queued_for_email: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to email to the customer.

          is_queued_for_print: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to print.

          line_groups: The sales receipt's line item groups, each representing a predefined set of
              related items.

              **IMPORTANT**: You must specify `lines`, `lineGroups`, or both when creating a
              sales receipt.

          line_order: Use this array to choose where line items and groups appear on the sales
              receipt. `lineOrder` lists one value for each row, from top to bottom. `line`
              means the next row in `lines`. `line_group` means the next row in `lineGroups`.

              For example, `lineGroups` lists groups A and B. `lines` lists A's service
              charge, then B's. To put each charge directly below its group, set `lineOrder`
              to `["line_group", "line", "line_group", "line"]`. The four rows are
              `lineGroups[0]`, `lines[0]`, `lineGroups[1]`, and `lines[1]`.

              **IMPORTANT**: Include one `line` per row in `lines` and one `line_group` per
              group in `lineGroups`. Do not count lines inside groups. Conductor rejects other
              values or incorrect counts with HTTP `400` (`INVALID_PARAMETERS`) before
              contacting QuickBooks Desktop.

              **NOTE**: If you omit `lineOrder`, QuickBooks Desktop places all rows from
              `lines` before those from `lineGroups`. Check `lineOrder` in the response to
              verify the stored order.

          lines: The sales receipt's line items, each representing a single product or service
              sold.

              **IMPORTANT**: You must specify `lines`, `lineGroups`, or both when creating a
              sales receipt.

          memo: A memo or note for this sales receipt that appears in reports, but not on the
              sales receipt.

              Maximum length: 4095 characters.

          other_custom_field: A built-in custom field for additional information specific to this sales
              receipt. Unlike the user-defined fields in the `customFields` array, this is a
              standard QuickBooks field that exists for all sales receipts for convenience.
              Developers often use this field for tracking information that doesn't fit into
              other standard QuickBooks fields. Unlike `otherCustomField1` and
              `otherCustomField2`, which are line item fields, this exists at the transaction
              level. Hidden by default in the QuickBooks UI.

              Maximum length: 29 characters.

          payment_method_id: The sales receipt's payment method (e.g., cash, check, credit card).

              **NOTE**: If this sales receipt contains credit card transaction data supplied
              from QuickBooks Merchant Services (QBMS) transaction responses, you must specify
              a credit card payment method (e.g., "Visa", "MasterCard", etc.).

          ref_number: The case-sensitive user-defined reference number for this sales receipt, which
              can be used to identify the transaction in QuickBooks. This value is not
              required to be unique and can be arbitrarily changed by the QuickBooks user.
              When left blank in this create request, this field will be left blank in
              QuickBooks (i.e., it does _not_ auto-increment).

              Maximum length: 11 characters.

          sales_representative_id: The sales receipt's sales representative. Sales representatives can be
              employees, vendors, or other names in QuickBooks.

          sales_tax_code_id: The sales-tax code for this sales receipt, determining whether it is taxable or
              non-taxable. This can be overridden at the transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sales_tax_item_id: The sales-tax item used to calculate the actual tax amount for this sales
              receipt's transactions by applying a specific tax rate collected for a single
              tax agency. Unlike `salesTaxCode`, which only indicates general taxability, this
              field drives the actual tax calculation and reporting.

              For sales receipts, while using this field to specify a single tax item/group
              that applies uniformly is recommended, complex tax scenarios may require
              alternative approaches. In such cases, you can set this field to a 0% tax item
              (conventionally named "Tax Calculated On Invoice") and handle tax calculations
              through line items instead. When using line items for taxes, note that only
              individual tax items (not tax groups) can be used, subtotals can help apply a
              tax to multiple items but only the first tax line after a subtotal is calculated
              automatically (subsequent tax lines require manual amounts), and the rate column
              will always display the actual tax amount rather than the rate percentage.

          shipment_origin: The origin location from where the product associated with this sales receipt is
              shipped. This is the point at which ownership and liability for goods transfer
              from seller to buyer. Internally, QuickBooks uses the term "FOB" for this field,
              which stands for "freight on board". This field is informational and has no
              accounting implications.

              Maximum length: 13 characters.

          shipping_address: The sales receipt's shipping address.

          shipping_date: The date when the products or services for this sales receipt were shipped or
              are expected to be shipped, in ISO 8601 format (YYYY-MM-DD).

          shipping_method_id: The shipping method used for this sales receipt, such as standard mail or
              overnight delivery.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            "/quickbooks-desktop/sales-receipts",
            body=maybe_transform(
                {
                    "transaction_date": transaction_date,
                    "billing_address": billing_address,
                    "check_number": check_number,
                    "class_id": class_id,
                    "credit_card_transaction": credit_card_transaction,
                    "customer_id": customer_id,
                    "customer_message_id": customer_message_id,
                    "deposit_to_account_id": deposit_to_account_id,
                    "document_template_id": document_template_id,
                    "due_date": due_date,
                    "exchange_rate": exchange_rate,
                    "external_id": external_id,
                    "is_pending": is_pending,
                    "is_queued_for_email": is_queued_for_email,
                    "is_queued_for_print": is_queued_for_print,
                    "line_groups": line_groups,
                    "line_order": line_order,
                    "lines": lines,
                    "memo": memo,
                    "other_custom_field": other_custom_field,
                    "payment_method_id": payment_method_id,
                    "ref_number": ref_number,
                    "sales_representative_id": sales_representative_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sales_tax_item_id": sales_tax_item_id,
                    "shipment_origin": shipment_origin,
                    "shipping_address": shipping_address,
                    "shipping_date": shipping_date,
                    "shipping_method_id": shipping_method_id,
                },
                sales_receipt_create_params.SalesReceiptCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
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
    ) -> SalesReceipt:
        """
        Retrieves a sales receipt by ID.

        **IMPORTANT**: If you need to fetch multiple specific sales receipts by ID, use
        the list endpoint instead with the `ids` parameter. It accepts an array of IDs
        so you can batch the request into a single call, which is significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on sales receipts. Defaults to `["0"]`,
              the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              sales receipts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get(
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids},
                    sales_receipt_retrieve_params.SalesReceiptRetrieveParams,
                ),
            ),
            cast_to=SalesReceipt,
        )

    def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        billing_address: sales_receipt_update_params.BillingAddress | Omit = omit,
        check_number: str | Omit = omit,
        class_id: str | Omit = omit,
        customer_id: str | Omit = omit,
        customer_message_id: str | Omit = omit,
        deposit_to_account_id: str | Omit = omit,
        document_template_id: str | Omit = omit,
        due_date: Union[str, date] | Omit = omit,
        exchange_rate: float | Omit = omit,
        is_pending: bool | Omit = omit,
        is_queued_for_email: bool | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        line_groups: Iterable[sales_receipt_update_params.LineGroup] | Omit = omit,
        line_order: List[Literal["line", "line_group"]] | Omit = omit,
        lines: Iterable[sales_receipt_update_params.Line] | Omit = omit,
        memo: str | Omit = omit,
        other_custom_field: str | Omit = omit,
        payment_method_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_representative_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sales_tax_item_id: str | Omit = omit,
        shipment_origin: str | Omit = omit,
        shipping_address: sales_receipt_update_params.ShippingAddress | Omit = omit,
        shipping_date: Union[str, date] | Omit = omit,
        shipping_method_id: str | Omit = omit,
        transaction_date: Union[str, date] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Updates an existing sales receipt.

        Credit card payments still have to use a
        credit-card payment method and remain deposited to Undeposited Funds, so don’t
        switch the deposit account in those scenarios.

        **IMPORTANT**:

        1. The sales receipt's line items (`lines`) and line item groups (`lineGroups`)
           share one list. If you include either array in your update, QuickBooks
           Desktop removes every entry in that list whose `id` you omit. **Sending
           `lines` without `lineGroups` removes all existing line item groups.**
           **Sending `lineGroups` without `lines` removes all existing line items.** To
           keep a line or group unchanged, include an object with just its `id` in the
           corresponding array. You do not need to list the lines inside an unchanged
           group.

        2. To add a new line item or line item group, include it in the corresponding
           array with the `id` field set to `-1`.

        3. To leave the entire list unchanged, omit both `lines` and `lineGroups`.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to update.

          revision_number: The current QuickBooks-assigned revision number of the sales receipt object you
              are updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          billing_address: The sales receipt's billing address.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          check_number: The check number of a check received for this sales receipt.

              Maximum length: 25 characters.

          class_id: The sales receipt's class. Classes can be used to categorize objects into
              meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default. A class defined here is
              automatically used in this sales receipt's line items unless overridden at the
              line item level.

          customer_id: The customer or customer-job to which the payment for this sales receipt is
              credited.

          customer_message_id: The message to display to the customer on the sales receipt.

          deposit_to_account_id: The account where the funds for this sales receipt will be or have been
              deposited.

          document_template_id: The predefined template in QuickBooks that determines the layout and formatting
              for this sales receipt when printed or displayed.

          due_date: The date by which this sales receipt must be paid, in ISO 8601 format
              (YYYY-MM-DD).

              **NOTE**: For sales receipts, this field is often `null` because sales receipts
              are generally used for point-of-sale payments, where full payment is received at
              the time of purchase.

          exchange_rate: The market exchange rate between this sales receipt's currency and the home
              currency in QuickBooks at the time of this transaction. Represented as a decimal
              value (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          is_pending: Indicates whether this sales receipt has not been completed.

          is_queued_for_email: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to email to the customer.

          is_queued_for_print: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to print.

          line_groups: The sales receipt's line item groups, each representing a predefined set of
              related items.

              **IMPORTANT**:

              1. The sales receipt's line item groups (`lineGroups`) and line items (`lines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `lineGroups` without `lines` removes all existing line items.** To keep a
                 line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new line item group, include it here with the `id` field set to
                 `-1`.

              3. To leave the entire list unchanged, omit both `lineGroups` and `lines`.

          line_order: Use this array to choose where new line items and groups appear on the sales
              receipt. `lineOrder` lists one value per row you keep or add, from top to
              bottom. `line` means the next row in `lines`. `line_group` means the next row in
              `lineGroups`.

              For example, `lineGroups` lists groups A and B. `lines` lists A's service
              charge, then B's. Set each charge's `id` to `-1`. To put each charge directly
              below its group, set `lineOrder` to
              `["line_group", "line", "line_group", "line"]`. The four rows are
              `lineGroups[0]`, `lines[0]`, `lineGroups[1]`, and `lines[1]`.

              **IMPORTANT**: You choose only where new rows go. Keep existing rows in the
              relative order last returned in `lineOrder`. Otherwise, QuickBooks Desktop
              rejects the entire update (error `3290`, HTTP `502`, `QBD_REQUEST_ERROR`). Each
              group counts once. Do not count its lines. Invalid values or counts return HTTP
              `400` (`INVALID_PARAMETERS`).

              **NOTE**: Without `lineOrder`, a new line immediately follows the line you list
              before it in `lines`. If listed first in `lines`, it goes first. A new group
              goes directly before the next existing group you list in `lineGroups`. If there
              is none, it goes last.

          lines: The sales receipt's line items, each representing a single product or service
              sold.

              **IMPORTANT**:

              1. The sales receipt's line items (`lines`) and line item groups (`lineGroups`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `lines` without `lineGroups` removes all existing line item groups.** To keep
                 a line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new line item, include it here with the `id` field set to `-1`.

              3. To leave the entire list unchanged, omit both `lines` and `lineGroups`.

          memo: A memo or note for this sales receipt that appears in reports, but not on the
              sales receipt.

              Maximum length: 4095 characters.

          other_custom_field: A built-in custom field for additional information specific to this sales
              receipt. Unlike the user-defined fields in the `customFields` array, this is a
              standard QuickBooks field that exists for all sales receipts for convenience.
              Developers often use this field for tracking information that doesn't fit into
              other standard QuickBooks fields. Unlike `otherCustomField1` and
              `otherCustomField2`, which are line item fields, this exists at the transaction
              level. Hidden by default in the QuickBooks UI.

              Maximum length: 29 characters.

          payment_method_id: The sales receipt's payment method (e.g., cash, check, credit card).

          ref_number: The case-sensitive user-defined reference number for this sales receipt, which
              can be used to identify the transaction in QuickBooks. This value is not
              required to be unique and can be arbitrarily changed by the QuickBooks user.

              Maximum length: 11 characters.

          sales_representative_id: The sales receipt's sales representative. Sales representatives can be
              employees, vendors, or other names in QuickBooks.

          sales_tax_code_id: The sales-tax code for this sales receipt, determining whether it is taxable or
              non-taxable. This can be overridden at the transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sales_tax_item_id: The sales-tax item used to calculate the actual tax amount for this sales
              receipt's transactions by applying a specific tax rate collected for a single
              tax agency. Unlike `salesTaxCode`, which only indicates general taxability, this
              field drives the actual tax calculation and reporting.

              For sales receipts, while using this field to specify a single tax item/group
              that applies uniformly is recommended, complex tax scenarios may require
              alternative approaches. In such cases, you can set this field to a 0% tax item
              (conventionally named "Tax Calculated On Invoice") and handle tax calculations
              through line items instead. When using line items for taxes, note that only
              individual tax items (not tax groups) can be used, subtotals can help apply a
              tax to multiple items but only the first tax line after a subtotal is calculated
              automatically (subsequent tax lines require manual amounts), and the rate column
              will always display the actual tax amount rather than the rate percentage.

          shipment_origin: The origin location from where the product associated with this sales receipt is
              shipped. This is the point at which ownership and liability for goods transfer
              from seller to buyer. Internally, QuickBooks uses the term "FOB" for this field,
              which stands for "freight on board". This field is informational and has no
              accounting implications.

              Maximum length: 13 characters.

          shipping_address: The sales receipt's shipping address.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          shipping_date: The date when the products or services for this sales receipt were shipped or
              are expected to be shipped, in ISO 8601 format (YYYY-MM-DD).

          shipping_method_id: The shipping method used for this sales receipt, such as standard mail or
              overnight delivery.

          transaction_date: The date of this sales receipt, in ISO 8601 format (YYYY-MM-DD).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            body=maybe_transform(
                {
                    "revision_number": revision_number,
                    "billing_address": billing_address,
                    "check_number": check_number,
                    "class_id": class_id,
                    "customer_id": customer_id,
                    "customer_message_id": customer_message_id,
                    "deposit_to_account_id": deposit_to_account_id,
                    "document_template_id": document_template_id,
                    "due_date": due_date,
                    "exchange_rate": exchange_rate,
                    "is_pending": is_pending,
                    "is_queued_for_email": is_queued_for_email,
                    "is_queued_for_print": is_queued_for_print,
                    "line_groups": line_groups,
                    "line_order": line_order,
                    "lines": lines,
                    "memo": memo,
                    "other_custom_field": other_custom_field,
                    "payment_method_id": payment_method_id,
                    "ref_number": ref_number,
                    "sales_representative_id": sales_representative_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sales_tax_item_id": sales_tax_item_id,
                    "shipment_origin": shipment_origin,
                    "shipping_address": shipping_address,
                    "shipping_date": shipping_date,
                    "shipping_method_id": shipping_method_id,
                    "transaction_date": transaction_date,
                },
                sales_receipt_update_params.SalesReceiptUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        customer_ids: SequenceNotStr[str] | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        include_line_items: bool | Omit = omit,
        limit: int | Omit = omit,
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
    ) -> SyncCursorPage[SalesReceipt]:
        """Returns a list of sales receipts.

        Use the `cursor` parameter to paginate through
        the results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for sales receipts associated with these accounts.

          currency_ids: Filter for sales receipts in these currencies.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor.

          customer_ids: Filter for sales receipts created for these customers.

          custom_field_owner_ids: The owners whose custom fields to return on sales receipts. Defaults to `["0"]`,
              the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              sales receipts.

          ids: Filter for specific sales receipts by their QuickBooks-assigned unique
              identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          include_line_items: Whether to include line items in the response. Defaults to `true`.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          ref_number_contains: Filter for sales receipts whose `refNumber` contains this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for sales receipts whose `refNumber` ends with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for sales receipts whose `refNumber` is greater than or equal to this
              value. If omitted, the range will begin with the first number of the list. Uses
              a numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_numbers: Filter for specific sales receipts by their ref-number(s), case-sensitive. In
              QuickBooks, ref-numbers are not required to be unique and can be arbitrarily
              changed by the QuickBooks user.

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ref_number_starts_with: Filter for sales receipts whose `refNumber` starts with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for sales receipts whose `refNumber` is less than or equal to this value.
              If omitted, the range will end with the last number of the list. Uses a
              numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for sales receipts whose `date` field is on or after this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for sales receipts whose `date` field is on or before this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for sales receipts updated on or after this date/time. Accepts the
              following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for sales receipts updated on or before this date/time. Accepts the
              following ISO 8601 formats:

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
            "/quickbooks-desktop/sales-receipts",
            page=SyncCursorPage[SalesReceipt],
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
                        "customer_ids": customer_ids,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "ids": ids,
                        "include_line_items": include_line_items,
                        "limit": limit,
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
                    sales_receipt_list_params.SalesReceiptListParams,
                ),
            ),
            model=SalesReceipt,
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
    ) -> SalesReceiptDeleteResponse:
        """Permanently deletes a sales receipt.

        The deletion will fail if the sales receipt
        is currently in use or has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to delete.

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
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceiptDeleteResponse,
        )

    def count(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        customer_ids: SequenceNotStr[str] | Omit = omit,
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
        Returns the total number of sales receipts that match your filters, without
        fetching the records themselves. It accepts only the list operation's filter
        parameters. Only paginated lists return `remainingCount`, the number of records
        left after the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for sales receipts associated with these accounts.

          currency_ids: Filter for sales receipts in these currencies.

          customer_ids: Filter for sales receipts created for these customers.

          ref_number_contains: Filter for sales receipts whose `refNumber` contains this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for sales receipts whose `refNumber` ends with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for sales receipts whose `refNumber` is greater than or equal to this
              value. If omitted, the range will begin with the first number of the list. Uses
              a numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_number_starts_with: Filter for sales receipts whose `refNumber` starts with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for sales receipts whose `refNumber` is less than or equal to this value.
              If omitted, the range will end with the last number of the list. Uses a
              numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for sales receipts whose `date` field is on or after this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for sales receipts whose `date` field is on or before this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for sales receipts updated on or after this date/time. Accepts the
              following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for sales receipts updated on or before this date/time. Accepts the
              following ISO 8601 formats:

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
            "/quickbooks-desktop/sales-receipts/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "customer_ids": customer_ids,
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
                    sales_receipt_count_params.SalesReceiptCountParams,
                ),
            ),
            cast_to=Count,
        )

    def set_custom_fields(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_fields: Iterable[sales_receipt_set_custom_fields_params.CustomField] | Omit = omit,
        lines: Iterable[sales_receipt_set_custom_fields_params.Line] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Sets or clears custom field values on a sales receipt and its lines.

        Custom
        fields defined for items go on the lines, and those defined for customers,
        vendors, and employees go on the sales receipt itself. Each value you send
        replaces the existing value of its custom field. To clear a custom field's
        existing value, send an empty string. Custom fields you omit from your request
        keep their existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the sales receipt's `revisionNumber`. Use the `revisionNumber` returned in the
        response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to set custom
              fields on.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_fields: The custom field values to set or clear on the sales receipt itself, not on its
              lines. Custom fields you leave out keep their values.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a sales receipt.

          lines: The lines of the sales receipt whose custom field values to set or clear. Lines
              you leave out are not changed.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a sales receipt.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/sales-receipts/{id}/set-custom-fields", id=id),
            body=maybe_transform(
                {
                    "custom_fields": custom_fields,
                    "lines": lines,
                },
                sales_receipt_set_custom_fields_params.SalesReceiptSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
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
    ) -> SalesReceiptVoidResponse:
        """
        Voids a sales receipt by setting its amount to zero while keeping a record of it
        in QuickBooks. The void will fail if the sales receipt is currently in use or
        has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to void.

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
            path_template("/quickbooks-desktop/sales-receipts/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceiptVoidResponse,
        )


class AsyncSalesReceiptsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSalesReceiptsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSalesReceiptsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSalesReceiptsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return AsyncSalesReceiptsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        transaction_date: Union[str, date],
        conductor_end_user_id: str,
        billing_address: sales_receipt_create_params.BillingAddress | Omit = omit,
        check_number: str | Omit = omit,
        class_id: str | Omit = omit,
        credit_card_transaction: sales_receipt_create_params.CreditCardTransaction | Omit = omit,
        customer_id: str | Omit = omit,
        customer_message_id: str | Omit = omit,
        deposit_to_account_id: str | Omit = omit,
        document_template_id: str | Omit = omit,
        due_date: Union[str, date] | Omit = omit,
        exchange_rate: float | Omit = omit,
        external_id: str | Omit = omit,
        is_pending: bool | Omit = omit,
        is_queued_for_email: bool | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        line_groups: Iterable[sales_receipt_create_params.LineGroup] | Omit = omit,
        line_order: List[Literal["line", "line_group"]] | Omit = omit,
        lines: Iterable[sales_receipt_create_params.Line] | Omit = omit,
        memo: str | Omit = omit,
        other_custom_field: str | Omit = omit,
        payment_method_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_representative_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sales_tax_item_id: str | Omit = omit,
        shipment_origin: str | Omit = omit,
        shipping_address: sales_receipt_create_params.ShippingAddress | Omit = omit,
        shipping_date: Union[str, date] | Omit = omit,
        shipping_method_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Creates a sales receipt for a sale paid in full.

        If you include credit card
        transaction details, QuickBooks requires the payment method to reference a
        credit card type and automatically deposits the funds to Undeposited Funds
        rather than a specific bank account.

        Args:
          transaction_date: The date of this sales receipt, in ISO 8601 format (YYYY-MM-DD).

          conductor_end_user_id: The ID of the End-User to receive this request.

          billing_address: The sales receipt's billing address.

          check_number: The check number of a check received for this sales receipt.

              Maximum length: 25 characters.

          class_id: The sales receipt's class. Classes can be used to categorize objects into
              meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default. A class defined here is
              automatically used in this sales receipt's line items unless overridden at the
              line item level.

          credit_card_transaction: The credit card transaction data for this sales receipt's payment when using
              QuickBooks Merchant Services (QBMS). If specifying this field, you must also
              specify the `paymentMethod` field.

          customer_id: The customer or customer-job to which the payment for this sales receipt is
              credited.

          customer_message_id: The message to display to the customer on the sales receipt.

          deposit_to_account_id: The account where the funds for this sales receipt will be or have been
              deposited.

          document_template_id: The predefined template in QuickBooks that determines the layout and formatting
              for this sales receipt when printed or displayed.

          due_date: The date by which this sales receipt must be paid, in ISO 8601 format
              (YYYY-MM-DD).

              **NOTE**: For sales receipts, this field is often `null` because sales receipts
              are generally used for point-of-sale payments, where full payment is received at
              the time of purchase.

          exchange_rate: The market exchange rate between this sales receipt's currency and the home
              currency in QuickBooks at the time of this transaction. Represented as a decimal
              value (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          is_pending: Indicates whether this sales receipt has not been completed.

          is_queued_for_email: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to email to the customer.

          is_queued_for_print: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to print.

          line_groups: The sales receipt's line item groups, each representing a predefined set of
              related items.

              **IMPORTANT**: You must specify `lines`, `lineGroups`, or both when creating a
              sales receipt.

          line_order: Use this array to choose where line items and groups appear on the sales
              receipt. `lineOrder` lists one value for each row, from top to bottom. `line`
              means the next row in `lines`. `line_group` means the next row in `lineGroups`.

              For example, `lineGroups` lists groups A and B. `lines` lists A's service
              charge, then B's. To put each charge directly below its group, set `lineOrder`
              to `["line_group", "line", "line_group", "line"]`. The four rows are
              `lineGroups[0]`, `lines[0]`, `lineGroups[1]`, and `lines[1]`.

              **IMPORTANT**: Include one `line` per row in `lines` and one `line_group` per
              group in `lineGroups`. Do not count lines inside groups. Conductor rejects other
              values or incorrect counts with HTTP `400` (`INVALID_PARAMETERS`) before
              contacting QuickBooks Desktop.

              **NOTE**: If you omit `lineOrder`, QuickBooks Desktop places all rows from
              `lines` before those from `lineGroups`. Check `lineOrder` in the response to
              verify the stored order.

          lines: The sales receipt's line items, each representing a single product or service
              sold.

              **IMPORTANT**: You must specify `lines`, `lineGroups`, or both when creating a
              sales receipt.

          memo: A memo or note for this sales receipt that appears in reports, but not on the
              sales receipt.

              Maximum length: 4095 characters.

          other_custom_field: A built-in custom field for additional information specific to this sales
              receipt. Unlike the user-defined fields in the `customFields` array, this is a
              standard QuickBooks field that exists for all sales receipts for convenience.
              Developers often use this field for tracking information that doesn't fit into
              other standard QuickBooks fields. Unlike `otherCustomField1` and
              `otherCustomField2`, which are line item fields, this exists at the transaction
              level. Hidden by default in the QuickBooks UI.

              Maximum length: 29 characters.

          payment_method_id: The sales receipt's payment method (e.g., cash, check, credit card).

              **NOTE**: If this sales receipt contains credit card transaction data supplied
              from QuickBooks Merchant Services (QBMS) transaction responses, you must specify
              a credit card payment method (e.g., "Visa", "MasterCard", etc.).

          ref_number: The case-sensitive user-defined reference number for this sales receipt, which
              can be used to identify the transaction in QuickBooks. This value is not
              required to be unique and can be arbitrarily changed by the QuickBooks user.
              When left blank in this create request, this field will be left blank in
              QuickBooks (i.e., it does _not_ auto-increment).

              Maximum length: 11 characters.

          sales_representative_id: The sales receipt's sales representative. Sales representatives can be
              employees, vendors, or other names in QuickBooks.

          sales_tax_code_id: The sales-tax code for this sales receipt, determining whether it is taxable or
              non-taxable. This can be overridden at the transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sales_tax_item_id: The sales-tax item used to calculate the actual tax amount for this sales
              receipt's transactions by applying a specific tax rate collected for a single
              tax agency. Unlike `salesTaxCode`, which only indicates general taxability, this
              field drives the actual tax calculation and reporting.

              For sales receipts, while using this field to specify a single tax item/group
              that applies uniformly is recommended, complex tax scenarios may require
              alternative approaches. In such cases, you can set this field to a 0% tax item
              (conventionally named "Tax Calculated On Invoice") and handle tax calculations
              through line items instead. When using line items for taxes, note that only
              individual tax items (not tax groups) can be used, subtotals can help apply a
              tax to multiple items but only the first tax line after a subtotal is calculated
              automatically (subsequent tax lines require manual amounts), and the rate column
              will always display the actual tax amount rather than the rate percentage.

          shipment_origin: The origin location from where the product associated with this sales receipt is
              shipped. This is the point at which ownership and liability for goods transfer
              from seller to buyer. Internally, QuickBooks uses the term "FOB" for this field,
              which stands for "freight on board". This field is informational and has no
              accounting implications.

              Maximum length: 13 characters.

          shipping_address: The sales receipt's shipping address.

          shipping_date: The date when the products or services for this sales receipt were shipped or
              are expected to be shipped, in ISO 8601 format (YYYY-MM-DD).

          shipping_method_id: The shipping method used for this sales receipt, such as standard mail or
              overnight delivery.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            "/quickbooks-desktop/sales-receipts",
            body=await async_maybe_transform(
                {
                    "transaction_date": transaction_date,
                    "billing_address": billing_address,
                    "check_number": check_number,
                    "class_id": class_id,
                    "credit_card_transaction": credit_card_transaction,
                    "customer_id": customer_id,
                    "customer_message_id": customer_message_id,
                    "deposit_to_account_id": deposit_to_account_id,
                    "document_template_id": document_template_id,
                    "due_date": due_date,
                    "exchange_rate": exchange_rate,
                    "external_id": external_id,
                    "is_pending": is_pending,
                    "is_queued_for_email": is_queued_for_email,
                    "is_queued_for_print": is_queued_for_print,
                    "line_groups": line_groups,
                    "line_order": line_order,
                    "lines": lines,
                    "memo": memo,
                    "other_custom_field": other_custom_field,
                    "payment_method_id": payment_method_id,
                    "ref_number": ref_number,
                    "sales_representative_id": sales_representative_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sales_tax_item_id": sales_tax_item_id,
                    "shipment_origin": shipment_origin,
                    "shipping_address": shipping_address,
                    "shipping_date": shipping_date,
                    "shipping_method_id": shipping_method_id,
                },
                sales_receipt_create_params.SalesReceiptCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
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
    ) -> SalesReceipt:
        """
        Retrieves a sales receipt by ID.

        **IMPORTANT**: If you need to fetch multiple specific sales receipts by ID, use
        the list endpoint instead with the `ids` parameter. It accepts an array of IDs
        so you can batch the request into a single call, which is significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on sales receipts. Defaults to `["0"]`,
              the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              sales receipts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._get(
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids},
                    sales_receipt_retrieve_params.SalesReceiptRetrieveParams,
                ),
            ),
            cast_to=SalesReceipt,
        )

    async def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        billing_address: sales_receipt_update_params.BillingAddress | Omit = omit,
        check_number: str | Omit = omit,
        class_id: str | Omit = omit,
        customer_id: str | Omit = omit,
        customer_message_id: str | Omit = omit,
        deposit_to_account_id: str | Omit = omit,
        document_template_id: str | Omit = omit,
        due_date: Union[str, date] | Omit = omit,
        exchange_rate: float | Omit = omit,
        is_pending: bool | Omit = omit,
        is_queued_for_email: bool | Omit = omit,
        is_queued_for_print: bool | Omit = omit,
        line_groups: Iterable[sales_receipt_update_params.LineGroup] | Omit = omit,
        line_order: List[Literal["line", "line_group"]] | Omit = omit,
        lines: Iterable[sales_receipt_update_params.Line] | Omit = omit,
        memo: str | Omit = omit,
        other_custom_field: str | Omit = omit,
        payment_method_id: str | Omit = omit,
        ref_number: str | Omit = omit,
        sales_representative_id: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sales_tax_item_id: str | Omit = omit,
        shipment_origin: str | Omit = omit,
        shipping_address: sales_receipt_update_params.ShippingAddress | Omit = omit,
        shipping_date: Union[str, date] | Omit = omit,
        shipping_method_id: str | Omit = omit,
        transaction_date: Union[str, date] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Updates an existing sales receipt.

        Credit card payments still have to use a
        credit-card payment method and remain deposited to Undeposited Funds, so don’t
        switch the deposit account in those scenarios.

        **IMPORTANT**:

        1. The sales receipt's line items (`lines`) and line item groups (`lineGroups`)
           share one list. If you include either array in your update, QuickBooks
           Desktop removes every entry in that list whose `id` you omit. **Sending
           `lines` without `lineGroups` removes all existing line item groups.**
           **Sending `lineGroups` without `lines` removes all existing line items.** To
           keep a line or group unchanged, include an object with just its `id` in the
           corresponding array. You do not need to list the lines inside an unchanged
           group.

        2. To add a new line item or line item group, include it in the corresponding
           array with the `id` field set to `-1`.

        3. To leave the entire list unchanged, omit both `lines` and `lineGroups`.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to update.

          revision_number: The current QuickBooks-assigned revision number of the sales receipt object you
              are updating, which you can get by fetching the object first. Provide the most
              recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          billing_address: The sales receipt's billing address.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          check_number: The check number of a check received for this sales receipt.

              Maximum length: 25 characters.

          class_id: The sales receipt's class. Classes can be used to categorize objects into
              meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default. A class defined here is
              automatically used in this sales receipt's line items unless overridden at the
              line item level.

          customer_id: The customer or customer-job to which the payment for this sales receipt is
              credited.

          customer_message_id: The message to display to the customer on the sales receipt.

          deposit_to_account_id: The account where the funds for this sales receipt will be or have been
              deposited.

          document_template_id: The predefined template in QuickBooks that determines the layout and formatting
              for this sales receipt when printed or displayed.

          due_date: The date by which this sales receipt must be paid, in ISO 8601 format
              (YYYY-MM-DD).

              **NOTE**: For sales receipts, this field is often `null` because sales receipts
              are generally used for point-of-sale payments, where full payment is received at
              the time of purchase.

          exchange_rate: The market exchange rate between this sales receipt's currency and the home
              currency in QuickBooks at the time of this transaction. Represented as a decimal
              value (e.g., 1.2345 for 1 EUR = 1.2345 USD if USD is the home currency).

          is_pending: Indicates whether this sales receipt has not been completed.

          is_queued_for_email: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to email to the customer.

          is_queued_for_print: Indicates whether this sales receipt is included in the queue of documents for
              QuickBooks to print.

          line_groups: The sales receipt's line item groups, each representing a predefined set of
              related items.

              **IMPORTANT**:

              1. The sales receipt's line item groups (`lineGroups`) and line items (`lines`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `lineGroups` without `lines` removes all existing line items.** To keep a
                 line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new line item group, include it here with the `id` field set to
                 `-1`.

              3. To leave the entire list unchanged, omit both `lineGroups` and `lines`.

          line_order: Use this array to choose where new line items and groups appear on the sales
              receipt. `lineOrder` lists one value per row you keep or add, from top to
              bottom. `line` means the next row in `lines`. `line_group` means the next row in
              `lineGroups`.

              For example, `lineGroups` lists groups A and B. `lines` lists A's service
              charge, then B's. Set each charge's `id` to `-1`. To put each charge directly
              below its group, set `lineOrder` to
              `["line_group", "line", "line_group", "line"]`. The four rows are
              `lineGroups[0]`, `lines[0]`, `lineGroups[1]`, and `lines[1]`.

              **IMPORTANT**: You choose only where new rows go. Keep existing rows in the
              relative order last returned in `lineOrder`. Otherwise, QuickBooks Desktop
              rejects the entire update (error `3290`, HTTP `502`, `QBD_REQUEST_ERROR`). Each
              group counts once. Do not count its lines. Invalid values or counts return HTTP
              `400` (`INVALID_PARAMETERS`).

              **NOTE**: Without `lineOrder`, a new line immediately follows the line you list
              before it in `lines`. If listed first in `lines`, it goes first. A new group
              goes directly before the next existing group you list in `lineGroups`. If there
              is none, it goes last.

          lines: The sales receipt's line items, each representing a single product or service
              sold.

              **IMPORTANT**:

              1. The sales receipt's line items (`lines`) and line item groups (`lineGroups`)
                 share one list. If you include either array in your update, QuickBooks
                 Desktop removes every entry in that list whose `id` you omit. **Sending
                 `lines` without `lineGroups` removes all existing line item groups.** To keep
                 a line or group unchanged, include an object with just its `id` in the
                 corresponding array. You do not need to list the lines inside an unchanged
                 group.

              2. To add a new line item, include it here with the `id` field set to `-1`.

              3. To leave the entire list unchanged, omit both `lines` and `lineGroups`.

          memo: A memo or note for this sales receipt that appears in reports, but not on the
              sales receipt.

              Maximum length: 4095 characters.

          other_custom_field: A built-in custom field for additional information specific to this sales
              receipt. Unlike the user-defined fields in the `customFields` array, this is a
              standard QuickBooks field that exists for all sales receipts for convenience.
              Developers often use this field for tracking information that doesn't fit into
              other standard QuickBooks fields. Unlike `otherCustomField1` and
              `otherCustomField2`, which are line item fields, this exists at the transaction
              level. Hidden by default in the QuickBooks UI.

              Maximum length: 29 characters.

          payment_method_id: The sales receipt's payment method (e.g., cash, check, credit card).

          ref_number: The case-sensitive user-defined reference number for this sales receipt, which
              can be used to identify the transaction in QuickBooks. This value is not
              required to be unique and can be arbitrarily changed by the QuickBooks user.

              Maximum length: 11 characters.

          sales_representative_id: The sales receipt's sales representative. Sales representatives can be
              employees, vendors, or other names in QuickBooks.

          sales_tax_code_id: The sales-tax code for this sales receipt, determining whether it is taxable or
              non-taxable. This can be overridden at the transaction-line level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sales_tax_item_id: The sales-tax item used to calculate the actual tax amount for this sales
              receipt's transactions by applying a specific tax rate collected for a single
              tax agency. Unlike `salesTaxCode`, which only indicates general taxability, this
              field drives the actual tax calculation and reporting.

              For sales receipts, while using this field to specify a single tax item/group
              that applies uniformly is recommended, complex tax scenarios may require
              alternative approaches. In such cases, you can set this field to a 0% tax item
              (conventionally named "Tax Calculated On Invoice") and handle tax calculations
              through line items instead. When using line items for taxes, note that only
              individual tax items (not tax groups) can be used, subtotals can help apply a
              tax to multiple items but only the first tax line after a subtotal is calculated
              automatically (subsequent tax lines require manual amounts), and the rate column
              will always display the actual tax amount rather than the rate percentage.

          shipment_origin: The origin location from where the product associated with this sales receipt is
              shipped. This is the point at which ownership and liability for goods transfer
              from seller to buyer. Internally, QuickBooks uses the term "FOB" for this field,
              which stands for "freight on board". This field is informational and has no
              accounting implications.

              Maximum length: 13 characters.

          shipping_address: The sales receipt's shipping address.

              **NOTE**: Address fields you omit keep their stored values; send a field as an
              empty string to clear it.

          shipping_date: The date when the products or services for this sales receipt were shipped or
              are expected to be shipped, in ISO 8601 format (YYYY-MM-DD).

          shipping_method_id: The shipping method used for this sales receipt, such as standard mail or
              overnight delivery.

          transaction_date: The date of this sales receipt, in ISO 8601 format (YYYY-MM-DD).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "revision_number": revision_number,
                    "billing_address": billing_address,
                    "check_number": check_number,
                    "class_id": class_id,
                    "customer_id": customer_id,
                    "customer_message_id": customer_message_id,
                    "deposit_to_account_id": deposit_to_account_id,
                    "document_template_id": document_template_id,
                    "due_date": due_date,
                    "exchange_rate": exchange_rate,
                    "is_pending": is_pending,
                    "is_queued_for_email": is_queued_for_email,
                    "is_queued_for_print": is_queued_for_print,
                    "line_groups": line_groups,
                    "line_order": line_order,
                    "lines": lines,
                    "memo": memo,
                    "other_custom_field": other_custom_field,
                    "payment_method_id": payment_method_id,
                    "ref_number": ref_number,
                    "sales_representative_id": sales_representative_id,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sales_tax_item_id": sales_tax_item_id,
                    "shipment_origin": shipment_origin,
                    "shipping_address": shipping_address,
                    "shipping_date": shipping_date,
                    "shipping_method_id": shipping_method_id,
                    "transaction_date": transaction_date,
                },
                sales_receipt_update_params.SalesReceiptUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
        customer_ids: SequenceNotStr[str] | Omit = omit,
        custom_field_owner_ids: SequenceNotStr[str] | Omit = omit,
        ids: SequenceNotStr[str] | Omit = omit,
        include_line_items: bool | Omit = omit,
        limit: int | Omit = omit,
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
    ) -> AsyncPaginator[SalesReceipt, AsyncCursorPage[SalesReceipt]]:
        """Returns a list of sales receipts.

        Use the `cursor` parameter to paginate through
        the results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for sales receipts associated with these accounts.

          currency_ids: Filter for sales receipts in these currencies.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor.

          customer_ids: Filter for sales receipts created for these customers.

          custom_field_owner_ids: The owners whose custom fields to return on sales receipts. Defaults to `["0"]`,
              the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              sales receipts.

          ids: Filter for specific sales receipts by their QuickBooks-assigned unique
              identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          include_line_items: Whether to include line items in the response. Defaults to `true`.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          ref_number_contains: Filter for sales receipts whose `refNumber` contains this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for sales receipts whose `refNumber` ends with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for sales receipts whose `refNumber` is greater than or equal to this
              value. If omitted, the range will begin with the first number of the list. Uses
              a numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_numbers: Filter for specific sales receipts by their ref-number(s), case-sensitive. In
              QuickBooks, ref-numbers are not required to be unique and can be arbitrarily
              changed by the QuickBooks user.

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ref_number_starts_with: Filter for sales receipts whose `refNumber` starts with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for sales receipts whose `refNumber` is less than or equal to this value.
              If omitted, the range will end with the last number of the list. Uses a
              numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for sales receipts whose `date` field is on or after this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for sales receipts whose `date` field is on or before this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for sales receipts updated on or after this date/time. Accepts the
              following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for sales receipts updated on or before this date/time. Accepts the
              following ISO 8601 formats:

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
            "/quickbooks-desktop/sales-receipts",
            page=AsyncCursorPage[SalesReceipt],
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
                        "customer_ids": customer_ids,
                        "custom_field_owner_ids": custom_field_owner_ids,
                        "ids": ids,
                        "include_line_items": include_line_items,
                        "limit": limit,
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
                    sales_receipt_list_params.SalesReceiptListParams,
                ),
            ),
            model=SalesReceipt,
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
    ) -> SalesReceiptDeleteResponse:
        """Permanently deletes a sales receipt.

        The deletion will fail if the sales receipt
        is currently in use or has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to delete.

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
            path_template("/quickbooks-desktop/sales-receipts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceiptDeleteResponse,
        )

    async def count(
        self,
        *,
        conductor_end_user_id: str,
        account_ids: SequenceNotStr[str] | Omit = omit,
        currency_ids: SequenceNotStr[str] | Omit = omit,
        customer_ids: SequenceNotStr[str] | Omit = omit,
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
        Returns the total number of sales receipts that match your filters, without
        fetching the records themselves. It accepts only the list operation's filter
        parameters. Only paginated lists return `remainingCount`, the number of records
        left after the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          account_ids: Filter for sales receipts associated with these accounts.

          currency_ids: Filter for sales receipts in these currencies.

          customer_ids: Filter for sales receipts created for these customers.

          ref_number_contains: Filter for sales receipts whose `refNumber` contains this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberStartsWith`
              or `refNumberEndsWith`.

          ref_number_ends_with: Filter for sales receipts whose `refNumber` ends with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberStartsWith`.

          ref_number_from: Filter for sales receipts whose `refNumber` is greater than or equal to this
              value. If omitted, the range will begin with the first number of the list. Uses
              a numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          ref_number_starts_with: Filter for sales receipts whose `refNumber` starts with this substring.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains` or
              `refNumberEndsWith`.

          ref_number_to: Filter for sales receipts whose `refNumber` is less than or equal to this value.
              If omitted, the range will end with the last number of the list. Uses a
              numerical comparison for values that contain only digits; otherwise, uses a
              lexicographical comparison.

              **NOTE**: If you use this parameter, you cannot also use `refNumberContains`,
              `refNumberStartsWith`, or `refNumberEndsWith`.

          transaction_date_from: Filter for sales receipts whose `date` field is on or after this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **start of the
              specified day** in the local timezone of the end-user's computer (e.g.,
              `2025-01-01` → `2025-01-01T00:00:00`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          transaction_date_to: Filter for sales receipts whose `date` field is on or before this date, in ISO
              8601 format (YYYY-MM-DD).

              **NOTE**: QuickBooks Desktop interprets this date as the **end of the specified
              day** in the local timezone of the end-user's computer (e.g., `2025-01-01` →
              `2025-01-01T23:59:59`).

              **NOTE**: If you use this parameter, you cannot also use `updatedAfter` or
              `updatedBefore`.

          updated_after: Filter for sales receipts updated on or after this date/time. Accepts the
              following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for sales receipts updated on or before this date/time. Accepts the
              following ISO 8601 formats:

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
            "/quickbooks-desktop/sales-receipts/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "account_ids": account_ids,
                        "currency_ids": currency_ids,
                        "customer_ids": customer_ids,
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
                    sales_receipt_count_params.SalesReceiptCountParams,
                ),
            ),
            cast_to=Count,
        )

    async def set_custom_fields(
        self,
        id: str,
        *,
        conductor_end_user_id: str,
        custom_fields: Iterable[sales_receipt_set_custom_fields_params.CustomField] | Omit = omit,
        lines: Iterable[sales_receipt_set_custom_fields_params.Line] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SalesReceipt:
        """Sets or clears custom field values on a sales receipt and its lines.

        Custom
        fields defined for items go on the lines, and those defined for customers,
        vendors, and employees go on the sales receipt itself. Each value you send
        replaces the existing value of its custom field. To clear a custom field's
        existing value, send an empty string. Custom fields you omit from your request
        keep their existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the sales receipt's `revisionNumber`. Use the `revisionNumber` returned in the
        response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to set custom
              fields on.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_fields: The custom field values to set or clear on the sales receipt itself, not on its
              lines. Custom fields you leave out keep their values.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a sales receipt.

          lines: The lines of the sales receipt whose custom field values to set or clear. Lines
              you leave out are not changed.

              **IMPORTANT**: You must specify `customFields`, `lines`, or both when setting
              custom fields on a sales receipt.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/sales-receipts/{id}/set-custom-fields", id=id),
            body=await async_maybe_transform(
                {
                    "custom_fields": custom_fields,
                    "lines": lines,
                },
                sales_receipt_set_custom_fields_params.SalesReceiptSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceipt,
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
    ) -> SalesReceiptVoidResponse:
        """
        Voids a sales receipt by setting its amount to zero while keeping a record of it
        in QuickBooks. The void will fail if the sales receipt is currently in use or
        has any linked transactions that are in use.

        Args:
          id: The QuickBooks-assigned unique identifier of the sales receipt to void.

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
            path_template("/quickbooks-desktop/sales-receipts/{id}/void", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SalesReceiptVoidResponse,
        )


class SalesReceiptsResourceWithRawResponse:
    def __init__(self, sales_receipts: SalesReceiptsResource) -> None:
        self._sales_receipts = sales_receipts

        self.create = to_raw_response_wrapper(
            sales_receipts.create,
        )
        self.retrieve = to_raw_response_wrapper(
            sales_receipts.retrieve,
        )
        self.update = to_raw_response_wrapper(
            sales_receipts.update,
        )
        self.list = to_raw_response_wrapper(
            sales_receipts.list,
        )
        self.delete = to_raw_response_wrapper(
            sales_receipts.delete,
        )
        self.count = to_raw_response_wrapper(
            sales_receipts.count,
        )
        self.set_custom_fields = to_raw_response_wrapper(
            sales_receipts.set_custom_fields,
        )
        self.void = to_raw_response_wrapper(
            sales_receipts.void,
        )


class AsyncSalesReceiptsResourceWithRawResponse:
    def __init__(self, sales_receipts: AsyncSalesReceiptsResource) -> None:
        self._sales_receipts = sales_receipts

        self.create = async_to_raw_response_wrapper(
            sales_receipts.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            sales_receipts.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            sales_receipts.update,
        )
        self.list = async_to_raw_response_wrapper(
            sales_receipts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            sales_receipts.delete,
        )
        self.count = async_to_raw_response_wrapper(
            sales_receipts.count,
        )
        self.set_custom_fields = async_to_raw_response_wrapper(
            sales_receipts.set_custom_fields,
        )
        self.void = async_to_raw_response_wrapper(
            sales_receipts.void,
        )


class SalesReceiptsResourceWithStreamingResponse:
    def __init__(self, sales_receipts: SalesReceiptsResource) -> None:
        self._sales_receipts = sales_receipts

        self.create = to_streamed_response_wrapper(
            sales_receipts.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            sales_receipts.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            sales_receipts.update,
        )
        self.list = to_streamed_response_wrapper(
            sales_receipts.list,
        )
        self.delete = to_streamed_response_wrapper(
            sales_receipts.delete,
        )
        self.count = to_streamed_response_wrapper(
            sales_receipts.count,
        )
        self.set_custom_fields = to_streamed_response_wrapper(
            sales_receipts.set_custom_fields,
        )
        self.void = to_streamed_response_wrapper(
            sales_receipts.void,
        )


class AsyncSalesReceiptsResourceWithStreamingResponse:
    def __init__(self, sales_receipts: AsyncSalesReceiptsResource) -> None:
        self._sales_receipts = sales_receipts

        self.create = async_to_streamed_response_wrapper(
            sales_receipts.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            sales_receipts.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            sales_receipts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            sales_receipts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            sales_receipts.delete,
        )
        self.count = async_to_streamed_response_wrapper(
            sales_receipts.count,
        )
        self.set_custom_fields = async_to_streamed_response_wrapper(
            sales_receipts.set_custom_fields,
        )
        self.void = async_to_streamed_response_wrapper(
            sales_receipts.void,
        )
