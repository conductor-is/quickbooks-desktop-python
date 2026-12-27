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
    inventory_assembly_item_list_params,
    inventory_assembly_item_count_params,
    inventory_assembly_item_create_params,
    inventory_assembly_item_update_params,
    inventory_assembly_item_retrieve_params,
    inventory_assembly_item_set_custom_fields_params,
)
from ...pagination import SyncCursorPage, AsyncCursorPage
from ...types.count import Count
from ..._base_client import AsyncPaginator, make_request_options
from ...types.qbd.inventory_assembly_item import InventoryAssemblyItem

__all__ = ["InventoryAssemblyItemsResource", "AsyncInventoryAssemblyItemsResource"]


class InventoryAssemblyItemsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> InventoryAssemblyItemsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return InventoryAssemblyItemsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> InventoryAssemblyItemsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return InventoryAssemblyItemsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        asset_account_id: str,
        cogs_account_id: str,
        income_account_id: str,
        name: str,
        conductor_end_user_id: str,
        barcode: inventory_assembly_item_create_params.Barcode | Omit = omit,
        build_notification_threshold: float | Omit = omit,
        class_id: str | Omit = omit,
        external_id: str | Omit = omit,
        inventory_date: Union[str, date] | Omit = omit,
        is_active: bool | Omit = omit,
        lines: Iterable[inventory_assembly_item_create_params.Line] | Omit = omit,
        maximum_quantity_on_hand: float | Omit = omit,
        parent_id: str | Omit = omit,
        preferred_vendor_id: str | Omit = omit,
        purchase_cost: str | Omit = omit,
        purchase_description: str | Omit = omit,
        purchase_tax_code_id: str | Omit = omit,
        quantity_on_hand: float | Omit = omit,
        sales_description: str | Omit = omit,
        sales_price: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        total_value: str | Omit = omit,
        unit_of_measure_set_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """
        Creates an inventory assembly item that bundles existing inventory items.

        Args:
          asset_account_id: The asset account used to track the current value of this inventory assembly
              item in inventory.

          cogs_account_id: The Cost of Goods Sold (COGS) account for this inventory assembly item, tracking
              the original direct costs of producing goods sold.

          income_account_id: The income account used to track revenue from sales of this inventory assembly
              item.

          name: The case-insensitive name of this inventory assembly item. Not guaranteed to be
              unique because it does not include the names of its hierarchical parent objects
              like `fullName` does. For example, two inventory assembly items could both have
              the `name` "Deluxe Kit", but they could have unique `fullName` values, such as
              "Assemblies:Deluxe Kit" and "Inventory:Deluxe Kit".

              Maximum length: 31 characters.

          conductor_end_user_id: The ID of the End-User to receive this request.

          barcode: The inventory assembly item's barcode.

          build_notification_threshold: The inventory assembly item's minimum quantity threshold that triggers a build
              notification in QuickBooks. When the sum of `quantityOnHand` (current inventory)
              and `quantityOnOrder` (pending purchase orders) drops below this threshold,
              QuickBooks will notify users that more units need to be built or assembled. This
              helps ensure adequate inventory levels for inventory assembly items.

          class_id: The inventory assembly item's class. Classes can be used to categorize objects
              into meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default.

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          inventory_date: The date when this inventory assembly item was converted into an inventory item
              from some other type of item, in ISO 8601 format (YYYY-MM-DD).

          is_active: Indicates whether this inventory assembly item is active. Inactive objects are
              typically hidden from views and reports in QuickBooks. Defaults to `true`.

          lines: The inventory assembly item's lines.

          maximum_quantity_on_hand: The maximum quantity of this inventory assembly item desired in inventory.

          parent_id: The parent inventory assembly item one level above this one in the hierarchy.
              For example, if this inventory assembly item has a `fullName` of
              "Assemblies:Deluxe Kit", its parent has a `fullName` of "Assemblies". If this
              inventory assembly item is at the top level, this field will be `null`.

          preferred_vendor_id: The preferred vendor from whom this inventory assembly item is typically
              purchased.

          purchase_cost: The cost at which this inventory assembly item is purchased from vendors,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          purchase_description: The description of this inventory assembly item that appears on purchase forms
              (e.g., checks, bills, item receipts) when it is ordered or bought from vendors.

              Maximum length: 4095 characters.

          purchase_tax_code_id: The tax code applied to purchases of this inventory assembly item. Applicable in
              regions where purchase taxes are used, such as Canada or the UK.

          quantity_on_hand: The number of units of this inventory assembly item currently in inventory.
              `quantityOnHand` multiplied by `averageCost` equals `totalValue` for inventory
              item lists. To change the `quantityOnHand` for an inventory assembly item, you
              must use an inventory-adjustment instead of updating the inventory assembly item
              directly.

          sales_description: The description of this inventory assembly item that appears on sales forms
              (e.g., invoices, sales receipts) when sold to customers.

              Maximum length: 4095 characters.

          sales_price: The price at which this inventory assembly item is sold to customers,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          sales_tax_code_id: The default sales-tax code for this inventory assembly item, determining whether
              it is taxable or non-taxable. This can be overridden at the transaction-line
              level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          total_value: The total value of this inventory assembly item, represented as a decimal
              string. If `totalValue` is provided, `quantityOnHand` must also be provided and
              must be greater than zero. If both `quantityOnHand` and `purchaseCost` are
              provided, then `totalValue` will be set to `quantityOnHand` times
              `purchaseCost`, regardless of what `totalValue` is explicitly set to.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          unit_of_measure_set_id: The unit-of-measure set associated with this inventory assembly item, which
              consists of a base unit and related units.

              **IMPORTANT**: Right after QuickBooks Desktop launches, it can briefly report an
              alternate `id` for a unit-of-measure set, so match on `fullName` when joining to
              the unit-of-measure sets list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            "/quickbooks-desktop/inventory-assembly-items",
            body=maybe_transform(
                {
                    "asset_account_id": asset_account_id,
                    "cogs_account_id": cogs_account_id,
                    "income_account_id": income_account_id,
                    "name": name,
                    "barcode": barcode,
                    "build_notification_threshold": build_notification_threshold,
                    "class_id": class_id,
                    "external_id": external_id,
                    "inventory_date": inventory_date,
                    "is_active": is_active,
                    "lines": lines,
                    "maximum_quantity_on_hand": maximum_quantity_on_hand,
                    "parent_id": parent_id,
                    "preferred_vendor_id": preferred_vendor_id,
                    "purchase_cost": purchase_cost,
                    "purchase_description": purchase_description,
                    "purchase_tax_code_id": purchase_tax_code_id,
                    "quantity_on_hand": quantity_on_hand,
                    "sales_description": sales_description,
                    "sales_price": sales_price,
                    "sales_tax_code_id": sales_tax_code_id,
                    "total_value": total_value,
                    "unit_of_measure_set_id": unit_of_measure_set_id,
                },
                inventory_assembly_item_create_params.InventoryAssemblyItemCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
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
    ) -> InventoryAssemblyItem:
        """
        Retrieves an inventory assembly item by ID.

        **IMPORTANT**: If you need to fetch multiple specific inventory assembly items
        by ID, use the list endpoint instead with the `ids` parameter. It accepts an
        array of IDs so you can batch the request into a single call, which is
        significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to
              retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on inventory assembly items. Defaults
              to `["0"]`, the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              inventory assembly items.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._get(
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids},
                    inventory_assembly_item_retrieve_params.InventoryAssemblyItemRetrieveParams,
                ),
            ),
            cast_to=InventoryAssemblyItem,
        )

    def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        asset_account_id: str | Omit = omit,
        barcode: inventory_assembly_item_update_params.Barcode | Omit = omit,
        build_notification_threshold: float | Omit = omit,
        class_id: str | Omit = omit,
        clear_item_lines: bool | Omit = omit,
        cogs_account_id: str | Omit = omit,
        force_unit_of_measure_change: bool | Omit = omit,
        income_account_id: str | Omit = omit,
        is_active: bool | Omit = omit,
        lines: Iterable[inventory_assembly_item_update_params.Line] | Omit = omit,
        maximum_quantity_on_hand: float | Omit = omit,
        name: str | Omit = omit,
        parent_id: str | Omit = omit,
        preferred_vendor_id: str | Omit = omit,
        purchase_cost: str | Omit = omit,
        purchase_description: str | Omit = omit,
        purchase_tax_code_id: str | Omit = omit,
        sales_description: str | Omit = omit,
        sales_price: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sku: str | Omit = omit,
        unit_of_measure_set_id: str | Omit = omit,
        update_existing_transactions_income_account: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """Updates an inventory assembly item.

        If you change the income account, set
        `updateExistingTransactionsIncomeAccount` to true so QuickBooks applies the new
        account to existing transactions that use the assembly.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to
              update.

          revision_number: The current QuickBooks-assigned revision number of the inventory assembly item
              object you are updating, which you can get by fetching the object first. Provide
              the most recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          asset_account_id: The asset account used to track the current value of this inventory assembly
              item in inventory.

          barcode: The inventory assembly item's barcode.

          build_notification_threshold: The inventory assembly item's minimum quantity threshold that triggers a build
              notification in QuickBooks. When the sum of `quantityOnHand` (current inventory)
              and `quantityOnOrder` (pending purchase orders) drops below this threshold,
              QuickBooks will notify users that more units need to be built or assembled. This
              helps ensure adequate inventory levels for inventory assembly items.

          class_id: The inventory assembly item's class. Classes can be used to categorize objects
              into meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default.

          clear_item_lines: When `true`, removes all existing item lines associated with this inventory
              assembly item. To modify or add individual item lines, use the field `lines`
              instead.

          cogs_account_id: The Cost of Goods Sold (COGS) account for this inventory assembly item, tracking
              the original direct costs of producing goods sold.

          force_unit_of_measure_change: Indicates whether to allow changing the inventory assembly item's
              unit-of-measure set (using the `unitOfMeasureSetId` field) when the base unit of
              the new unit-of-measure set does not match that of the currently assigned set.
              Without setting this field to `true` in this scenario, the request will fail
              with an error; hence, this field is equivalent to accepting the warning prompt
              in the QuickBooks UI.

              **NOTE**: Changing the base unit requires you to update the item's
              quantities-on-hand and cost to reflect the new unit; otherwise, these values
              will be inaccurate. Alternatively, consider creating a new item with the desired
              unit-of-measure set and deactivating the old item.

          income_account_id: The income account used to track revenue from sales of this inventory assembly
              item.

          is_active: Indicates whether this inventory assembly item is active. Inactive objects are
              typically hidden from views and reports in QuickBooks. Defaults to `true`.

          lines: The inventory assembly item's lines.

          maximum_quantity_on_hand: The maximum quantity of this inventory assembly item desired in inventory.

          name: The case-insensitive name of this inventory assembly item. Not guaranteed to be
              unique because it does not include the names of its hierarchical parent objects
              like `fullName` does. For example, two inventory assembly items could both have
              the `name` "Deluxe Kit", but they could have unique `fullName` values, such as
              "Assemblies:Deluxe Kit" and "Inventory:Deluxe Kit".

              Maximum length: 31 characters.

          parent_id: The parent inventory assembly item one level above this one in the hierarchy.
              For example, if this inventory assembly item has a `fullName` of
              "Assemblies:Deluxe Kit", its parent has a `fullName` of "Assemblies". If this
              inventory assembly item is at the top level, this field will be `null`.

          preferred_vendor_id: The preferred vendor from whom this inventory assembly item is typically
              purchased.

          purchase_cost: The cost at which this inventory assembly item is purchased from vendors,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          purchase_description: The description of this inventory assembly item that appears on purchase forms
              (e.g., checks, bills, item receipts) when it is ordered or bought from vendors.

              Maximum length: 4095 characters.

          purchase_tax_code_id: The tax code applied to purchases of this inventory assembly item. Applicable in
              regions where purchase taxes are used, such as Canada or the UK.

          sales_description: The description of this inventory assembly item that appears on sales forms
              (e.g., invoices, sales receipts) when sold to customers.

              Maximum length: 4095 characters.

          sales_price: The price at which this inventory assembly item is sold to customers,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          sales_tax_code_id: The default sales-tax code for this inventory assembly item, determining whether
              it is taxable or non-taxable. This can be overridden at the transaction-line
              level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sku: The inventory assembly item's stock keeping unit (SKU), which is sometimes the
              manufacturer's part number.

              Maximum length: 31 characters.

          unit_of_measure_set_id: The unit-of-measure set associated with this inventory assembly item, which
              consists of a base unit and related units.

              **IMPORTANT**: Right after QuickBooks Desktop launches, it can briefly report an
              alternate `id` for a unit-of-measure set, so match on `fullName` when joining to
              the unit-of-measure sets list.

          update_existing_transactions_income_account: When `true`, applies the new income account (specified by the `incomeAccountId`
              field) to all existing transactions that use this inventory assembly item. This
              updates historical data and should be used with caution. The update will fail if
              any affected transaction falls within a closed accounting period. If this
              parameter is not specified, QuickBooks will prompt the user before making any
              changes.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return self._post(
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}", id=id),
            body=maybe_transform(
                {
                    "revision_number": revision_number,
                    "asset_account_id": asset_account_id,
                    "barcode": barcode,
                    "build_notification_threshold": build_notification_threshold,
                    "class_id": class_id,
                    "clear_item_lines": clear_item_lines,
                    "cogs_account_id": cogs_account_id,
                    "force_unit_of_measure_change": force_unit_of_measure_change,
                    "income_account_id": income_account_id,
                    "is_active": is_active,
                    "lines": lines,
                    "maximum_quantity_on_hand": maximum_quantity_on_hand,
                    "name": name,
                    "parent_id": parent_id,
                    "preferred_vendor_id": preferred_vendor_id,
                    "purchase_cost": purchase_cost,
                    "purchase_description": purchase_description,
                    "purchase_tax_code_id": purchase_tax_code_id,
                    "sales_description": sales_description,
                    "sales_price": sales_price,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sku": sku,
                    "unit_of_measure_set_id": unit_of_measure_set_id,
                    "update_existing_transactions_income_account": update_existing_transactions_income_account,
                },
                inventory_assembly_item_update_params.InventoryAssemblyItemUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        class_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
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
    ) -> SyncCursorPage[InventoryAssemblyItem]:
        """Returns a list of inventory assembly items.

        Use the `cursor` parameter to
        paginate through the results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          class_ids: Filter for inventory assembly items of these classes. A class is a way end-users
              can categorize inventory assembly items in QuickBooks.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor. To make a run resumable, see
              [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).

          custom_field_owner_ids: The owners whose custom fields to return on inventory assembly items. Defaults
              to `["0"]`, the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              inventory assembly items.

          full_names: Filter for specific inventory assembly items by their full-name(s),
              case-insensitive. Like `id`, `fullName` is a unique identifier for an inventory
              assembly item, formed by by combining the names of its parent objects with its
              own `name`, separated by colons. For example, if an inventory assembly item is
              under "Assemblies" and has the `name` "Deluxe Kit", its `fullName` would be
              "Assemblies:Deluxe Kit".

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ids: Filter for specific inventory assembly items by their QuickBooks-assigned unique
              identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          name_contains: Filter for inventory assembly items whose `fullName` contains this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for inventory assembly items whose `fullName` ends with this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for inventory assembly items whose `fullName` sorts at or after this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters.

              When you set `nameFrom` or `nameTo`, QuickBooks returns inventory assembly items
              sorted by `fullName` in that order; without either, the order is not guaranteed.
              To page through inventory assembly items by name, see
              [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for inventory assembly items whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for inventory assembly items whose `fullName` sorts at or before this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters. If you also set `nameFrom`, it
              must not sort after this value, or QuickBooks returns an error.

              When you set `nameFrom` or `nameTo`, QuickBooks returns inventory assembly items
              sorted by `fullName` in that order; without either, the order is not guaranteed.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for inventory assembly items that are active, inactive, or both.

          updated_after: Filter for inventory assembly items updated on or after this date/time. Accepts
              the following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for inventory assembly items updated on or before this date/time. Accepts
              the following ISO 8601 formats:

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
            "/quickbooks-desktop/inventory-assembly-items",
            page=SyncCursorPage[InventoryAssemblyItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "class_ids": class_ids,
                        "cursor": cursor,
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
                    inventory_assembly_item_list_params.InventoryAssemblyItemListParams,
                ),
            ),
            model=InventoryAssemblyItem,
        )

    def count(
        self,
        *,
        conductor_end_user_id: str,
        class_ids: SequenceNotStr[str] | Omit = omit,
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
        Returns the total number of inventory assembly items that match your filters,
        without fetching the records themselves. It accepts only the list operation's
        filter parameters. Only paginated lists return `remainingCount`, the number of
        records left after the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          class_ids: Filter for inventory assembly items of these classes. A class is a way end-users
              can categorize inventory assembly items in QuickBooks.

          name_contains: Filter for inventory assembly items whose `fullName` contains this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for inventory assembly items whose `fullName` ends with this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for inventory assembly items whose `fullName` sorts at or after this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for inventory assembly items whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for inventory assembly items whose `fullName` sorts at or before this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters. If you also set `nameFrom`, it
              must not sort after this value, or QuickBooks returns an error.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for inventory assembly items that are active, inactive, or both.

          updated_after: Filter for inventory assembly items updated on or after this date/time. Accepts
              the following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for inventory assembly items updated on or before this date/time. Accepts
              the following ISO 8601 formats:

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
            "/quickbooks-desktop/inventory-assembly-items/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "class_ids": class_ids,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    inventory_assembly_item_count_params.InventoryAssemblyItemCountParams,
                ),
            ),
            cast_to=Count,
        )

    def set_custom_fields(
        self,
        id: str,
        *,
        custom_fields: Iterable[inventory_assembly_item_set_custom_fields_params.CustomField],
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """Sets or clears custom field values on an inventory assembly item.

        Each value you
        send replaces the existing value of its custom field. To clear a custom field's
        existing value, send an empty string. Custom fields you omit from your request
        keep their existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the inventory assembly item's `revisionNumber`. Use the `revisionNumber`
        returned in the response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to set
              custom fields on.

          custom_fields: The custom field values to set or clear on the inventory assembly item. Custom
              fields you leave out keep their values.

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
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}/set-custom-fields", id=id),
            body=maybe_transform(
                {"custom_fields": custom_fields},
                inventory_assembly_item_set_custom_fields_params.InventoryAssemblyItemSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
        )


class AsyncInventoryAssemblyItemsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncInventoryAssemblyItemsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#accessing-raw-response-data-eg-headers
        """
        return AsyncInventoryAssemblyItemsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncInventoryAssemblyItemsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/conductor-is/quickbooks-desktop-python#with_streaming_response
        """
        return AsyncInventoryAssemblyItemsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        asset_account_id: str,
        cogs_account_id: str,
        income_account_id: str,
        name: str,
        conductor_end_user_id: str,
        barcode: inventory_assembly_item_create_params.Barcode | Omit = omit,
        build_notification_threshold: float | Omit = omit,
        class_id: str | Omit = omit,
        external_id: str | Omit = omit,
        inventory_date: Union[str, date] | Omit = omit,
        is_active: bool | Omit = omit,
        lines: Iterable[inventory_assembly_item_create_params.Line] | Omit = omit,
        maximum_quantity_on_hand: float | Omit = omit,
        parent_id: str | Omit = omit,
        preferred_vendor_id: str | Omit = omit,
        purchase_cost: str | Omit = omit,
        purchase_description: str | Omit = omit,
        purchase_tax_code_id: str | Omit = omit,
        quantity_on_hand: float | Omit = omit,
        sales_description: str | Omit = omit,
        sales_price: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        total_value: str | Omit = omit,
        unit_of_measure_set_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """
        Creates an inventory assembly item that bundles existing inventory items.

        Args:
          asset_account_id: The asset account used to track the current value of this inventory assembly
              item in inventory.

          cogs_account_id: The Cost of Goods Sold (COGS) account for this inventory assembly item, tracking
              the original direct costs of producing goods sold.

          income_account_id: The income account used to track revenue from sales of this inventory assembly
              item.

          name: The case-insensitive name of this inventory assembly item. Not guaranteed to be
              unique because it does not include the names of its hierarchical parent objects
              like `fullName` does. For example, two inventory assembly items could both have
              the `name` "Deluxe Kit", but they could have unique `fullName` values, such as
              "Assemblies:Deluxe Kit" and "Inventory:Deluxe Kit".

              Maximum length: 31 characters.

          conductor_end_user_id: The ID of the End-User to receive this request.

          barcode: The inventory assembly item's barcode.

          build_notification_threshold: The inventory assembly item's minimum quantity threshold that triggers a build
              notification in QuickBooks. When the sum of `quantityOnHand` (current inventory)
              and `quantityOnOrder` (pending purchase orders) drops below this threshold,
              QuickBooks will notify users that more units need to be built or assembled. This
              helps ensure adequate inventory levels for inventory assembly items.

          class_id: The inventory assembly item's class. Classes can be used to categorize objects
              into meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default.

          external_id: A globally unique identifier (GUID) you, the developer, can provide for tracking
              this object in your external system. This field is immutable and can only be set
              during object creation.

              **IMPORTANT**: This field must be formatted as a valid GUID; otherwise,
              QuickBooks will return an error.

          inventory_date: The date when this inventory assembly item was converted into an inventory item
              from some other type of item, in ISO 8601 format (YYYY-MM-DD).

          is_active: Indicates whether this inventory assembly item is active. Inactive objects are
              typically hidden from views and reports in QuickBooks. Defaults to `true`.

          lines: The inventory assembly item's lines.

          maximum_quantity_on_hand: The maximum quantity of this inventory assembly item desired in inventory.

          parent_id: The parent inventory assembly item one level above this one in the hierarchy.
              For example, if this inventory assembly item has a `fullName` of
              "Assemblies:Deluxe Kit", its parent has a `fullName` of "Assemblies". If this
              inventory assembly item is at the top level, this field will be `null`.

          preferred_vendor_id: The preferred vendor from whom this inventory assembly item is typically
              purchased.

          purchase_cost: The cost at which this inventory assembly item is purchased from vendors,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          purchase_description: The description of this inventory assembly item that appears on purchase forms
              (e.g., checks, bills, item receipts) when it is ordered or bought from vendors.

              Maximum length: 4095 characters.

          purchase_tax_code_id: The tax code applied to purchases of this inventory assembly item. Applicable in
              regions where purchase taxes are used, such as Canada or the UK.

          quantity_on_hand: The number of units of this inventory assembly item currently in inventory.
              `quantityOnHand` multiplied by `averageCost` equals `totalValue` for inventory
              item lists. To change the `quantityOnHand` for an inventory assembly item, you
              must use an inventory-adjustment instead of updating the inventory assembly item
              directly.

          sales_description: The description of this inventory assembly item that appears on sales forms
              (e.g., invoices, sales receipts) when sold to customers.

              Maximum length: 4095 characters.

          sales_price: The price at which this inventory assembly item is sold to customers,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          sales_tax_code_id: The default sales-tax code for this inventory assembly item, determining whether
              it is taxable or non-taxable. This can be overridden at the transaction-line
              level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          total_value: The total value of this inventory assembly item, represented as a decimal
              string. If `totalValue` is provided, `quantityOnHand` must also be provided and
              must be greater than zero. If both `quantityOnHand` and `purchaseCost` are
              provided, then `totalValue` will be set to `quantityOnHand` times
              `purchaseCost`, regardless of what `totalValue` is explicitly set to.

              Decimal string format: exactly 2 decimal places when cents are included and up
              to 13 digits before the decimal point (for example, "123.45").

          unit_of_measure_set_id: The unit-of-measure set associated with this inventory assembly item, which
              consists of a base unit and related units.

              **IMPORTANT**: Right after QuickBooks Desktop launches, it can briefly report an
              alternate `id` for a unit-of-measure set, so match on `fullName` when joining to
              the unit-of-measure sets list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            "/quickbooks-desktop/inventory-assembly-items",
            body=await async_maybe_transform(
                {
                    "asset_account_id": asset_account_id,
                    "cogs_account_id": cogs_account_id,
                    "income_account_id": income_account_id,
                    "name": name,
                    "barcode": barcode,
                    "build_notification_threshold": build_notification_threshold,
                    "class_id": class_id,
                    "external_id": external_id,
                    "inventory_date": inventory_date,
                    "is_active": is_active,
                    "lines": lines,
                    "maximum_quantity_on_hand": maximum_quantity_on_hand,
                    "parent_id": parent_id,
                    "preferred_vendor_id": preferred_vendor_id,
                    "purchase_cost": purchase_cost,
                    "purchase_description": purchase_description,
                    "purchase_tax_code_id": purchase_tax_code_id,
                    "quantity_on_hand": quantity_on_hand,
                    "sales_description": sales_description,
                    "sales_price": sales_price,
                    "sales_tax_code_id": sales_tax_code_id,
                    "total_value": total_value,
                    "unit_of_measure_set_id": unit_of_measure_set_id,
                },
                inventory_assembly_item_create_params.InventoryAssemblyItemCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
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
    ) -> InventoryAssemblyItem:
        """
        Retrieves an inventory assembly item by ID.

        **IMPORTANT**: If you need to fetch multiple specific inventory assembly items
        by ID, use the list endpoint instead with the `ids` parameter. It accepts an
        array of IDs so you can batch the request into a single call, which is
        significantly faster.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to
              retrieve.

          conductor_end_user_id: The ID of the End-User to receive this request.

          custom_field_owner_ids: The owners whose custom fields to return on inventory assembly items. Defaults
              to `["0"]`, the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              inventory assembly items.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._get(
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"custom_field_owner_ids": custom_field_owner_ids},
                    inventory_assembly_item_retrieve_params.InventoryAssemblyItemRetrieveParams,
                ),
            ),
            cast_to=InventoryAssemblyItem,
        )

    async def update(
        self,
        id: str,
        *,
        revision_number: str,
        conductor_end_user_id: str,
        asset_account_id: str | Omit = omit,
        barcode: inventory_assembly_item_update_params.Barcode | Omit = omit,
        build_notification_threshold: float | Omit = omit,
        class_id: str | Omit = omit,
        clear_item_lines: bool | Omit = omit,
        cogs_account_id: str | Omit = omit,
        force_unit_of_measure_change: bool | Omit = omit,
        income_account_id: str | Omit = omit,
        is_active: bool | Omit = omit,
        lines: Iterable[inventory_assembly_item_update_params.Line] | Omit = omit,
        maximum_quantity_on_hand: float | Omit = omit,
        name: str | Omit = omit,
        parent_id: str | Omit = omit,
        preferred_vendor_id: str | Omit = omit,
        purchase_cost: str | Omit = omit,
        purchase_description: str | Omit = omit,
        purchase_tax_code_id: str | Omit = omit,
        sales_description: str | Omit = omit,
        sales_price: str | Omit = omit,
        sales_tax_code_id: str | Omit = omit,
        sku: str | Omit = omit,
        unit_of_measure_set_id: str | Omit = omit,
        update_existing_transactions_income_account: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """Updates an inventory assembly item.

        If you change the income account, set
        `updateExistingTransactionsIncomeAccount` to true so QuickBooks applies the new
        account to existing transactions that use the assembly.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to
              update.

          revision_number: The current QuickBooks-assigned revision number of the inventory assembly item
              object you are updating, which you can get by fetching the object first. Provide
              the most recent `revisionNumber` to ensure you're working with the latest data;
              otherwise, the update will return an error.

          conductor_end_user_id: The ID of the End-User to receive this request.

          asset_account_id: The asset account used to track the current value of this inventory assembly
              item in inventory.

          barcode: The inventory assembly item's barcode.

          build_notification_threshold: The inventory assembly item's minimum quantity threshold that triggers a build
              notification in QuickBooks. When the sum of `quantityOnHand` (current inventory)
              and `quantityOnOrder` (pending purchase orders) drops below this threshold,
              QuickBooks will notify users that more units need to be built or assembled. This
              helps ensure adequate inventory levels for inventory assembly items.

          class_id: The inventory assembly item's class. Classes can be used to categorize objects
              into meaningful segments, such as department, location, or type of work. In
              QuickBooks, class tracking is off by default.

          clear_item_lines: When `true`, removes all existing item lines associated with this inventory
              assembly item. To modify or add individual item lines, use the field `lines`
              instead.

          cogs_account_id: The Cost of Goods Sold (COGS) account for this inventory assembly item, tracking
              the original direct costs of producing goods sold.

          force_unit_of_measure_change: Indicates whether to allow changing the inventory assembly item's
              unit-of-measure set (using the `unitOfMeasureSetId` field) when the base unit of
              the new unit-of-measure set does not match that of the currently assigned set.
              Without setting this field to `true` in this scenario, the request will fail
              with an error; hence, this field is equivalent to accepting the warning prompt
              in the QuickBooks UI.

              **NOTE**: Changing the base unit requires you to update the item's
              quantities-on-hand and cost to reflect the new unit; otherwise, these values
              will be inaccurate. Alternatively, consider creating a new item with the desired
              unit-of-measure set and deactivating the old item.

          income_account_id: The income account used to track revenue from sales of this inventory assembly
              item.

          is_active: Indicates whether this inventory assembly item is active. Inactive objects are
              typically hidden from views and reports in QuickBooks. Defaults to `true`.

          lines: The inventory assembly item's lines.

          maximum_quantity_on_hand: The maximum quantity of this inventory assembly item desired in inventory.

          name: The case-insensitive name of this inventory assembly item. Not guaranteed to be
              unique because it does not include the names of its hierarchical parent objects
              like `fullName` does. For example, two inventory assembly items could both have
              the `name` "Deluxe Kit", but they could have unique `fullName` values, such as
              "Assemblies:Deluxe Kit" and "Inventory:Deluxe Kit".

              Maximum length: 31 characters.

          parent_id: The parent inventory assembly item one level above this one in the hierarchy.
              For example, if this inventory assembly item has a `fullName` of
              "Assemblies:Deluxe Kit", its parent has a `fullName` of "Assemblies". If this
              inventory assembly item is at the top level, this field will be `null`.

          preferred_vendor_id: The preferred vendor from whom this inventory assembly item is typically
              purchased.

          purchase_cost: The cost at which this inventory assembly item is purchased from vendors,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          purchase_description: The description of this inventory assembly item that appears on purchase forms
              (e.g., checks, bills, item receipts) when it is ordered or bought from vendors.

              Maximum length: 4095 characters.

          purchase_tax_code_id: The tax code applied to purchases of this inventory assembly item. Applicable in
              regions where purchase taxes are used, such as Canada or the UK.

          sales_description: The description of this inventory assembly item that appears on sales forms
              (e.g., invoices, sales receipts) when sold to customers.

              Maximum length: 4095 characters.

          sales_price: The price at which this inventory assembly item is sold to customers,
              represented as a decimal string.

              Decimal string format: up to 5 decimal places and up to 10 digits before the
              decimal point (for example, "123.45").

          sales_tax_code_id: The default sales-tax code for this inventory assembly item, determining whether
              it is taxable or non-taxable. This can be overridden at the transaction-line
              level.

              Default codes include "Non" (non-taxable) and "Tax" (taxable), but custom codes
              can also be created in QuickBooks Desktop. If QuickBooks Desktop is not set up
              to charge sales tax (via the "Do You Charge Sales Tax?" preference), it assigns
              the default non-taxable sales-tax code configured in the company file to all
              sales.

          sku: The inventory assembly item's stock keeping unit (SKU), which is sometimes the
              manufacturer's part number.

              Maximum length: 31 characters.

          unit_of_measure_set_id: The unit-of-measure set associated with this inventory assembly item, which
              consists of a base unit and related units.

              **IMPORTANT**: Right after QuickBooks Desktop launches, it can briefly report an
              alternate `id` for a unit-of-measure set, so match on `fullName` when joining to
              the unit-of-measure sets list.

          update_existing_transactions_income_account: When `true`, applies the new income account (specified by the `incomeAccountId`
              field) to all existing transactions that use this inventory assembly item. This
              updates historical data and should be used with caution. The update will fail if
              any affected transaction falls within a closed accounting period. If this
              parameter is not specified, QuickBooks will prompt the user before making any
              changes.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Conductor-End-User-Id": conductor_end_user_id, **(extra_headers or {})}
        return await self._post(
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "revision_number": revision_number,
                    "asset_account_id": asset_account_id,
                    "barcode": barcode,
                    "build_notification_threshold": build_notification_threshold,
                    "class_id": class_id,
                    "clear_item_lines": clear_item_lines,
                    "cogs_account_id": cogs_account_id,
                    "force_unit_of_measure_change": force_unit_of_measure_change,
                    "income_account_id": income_account_id,
                    "is_active": is_active,
                    "lines": lines,
                    "maximum_quantity_on_hand": maximum_quantity_on_hand,
                    "name": name,
                    "parent_id": parent_id,
                    "preferred_vendor_id": preferred_vendor_id,
                    "purchase_cost": purchase_cost,
                    "purchase_description": purchase_description,
                    "purchase_tax_code_id": purchase_tax_code_id,
                    "sales_description": sales_description,
                    "sales_price": sales_price,
                    "sales_tax_code_id": sales_tax_code_id,
                    "sku": sku,
                    "unit_of_measure_set_id": unit_of_measure_set_id,
                    "update_existing_transactions_income_account": update_existing_transactions_income_account,
                },
                inventory_assembly_item_update_params.InventoryAssemblyItemUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
        )

    def list(
        self,
        *,
        conductor_end_user_id: str,
        class_ids: SequenceNotStr[str] | Omit = omit,
        cursor: str | Omit = omit,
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
    ) -> AsyncPaginator[InventoryAssemblyItem, AsyncCursorPage[InventoryAssemblyItem]]:
        """Returns a list of inventory assembly items.

        Use the `cursor` parameter to
        paginate through the results.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          class_ids: Filter for inventory assembly items of these classes. A class is a way end-users
              can categorize inventory assembly items in QuickBooks.

          cursor: The pagination token to fetch the next set of results when paginating with the
              `limit` parameter. Do not include this parameter on the first call. Use the
              `nextCursor` value returned in the previous response to request subsequent
              results.

              **IMPORTANT**: The cursor is the same value for every page, and requests that
              send it are not idempotent: each one returns the next page. Send each request
              within 20 seconds of the previous response. If you miss that window or a request
              fails, start over without a cursor. To make a run resumable, see
              [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).

          custom_field_owner_ids: The owners whose custom fields to return on inventory assembly items. Defaults
              to `["0"]`, the public custom fields people create and see in QuickBooks. For an
              application's private custom fields, list its owner ID, a GUID in braces. Only
              listed owners are returned, so keep `"0"` for the public ones. QuickBooks
              rejects the whole request if a listed private owner has no custom fields for
              inventory assembly items.

          full_names: Filter for specific inventory assembly items by their full-name(s),
              case-insensitive. Like `id`, `fullName` is a unique identifier for an inventory
              assembly item, formed by by combining the names of its parent objects with its
              own `name`, separated by colons. For example, if an inventory assembly item is
              under "Assemblies" and has the `name` "Deluxe Kit", its `fullName` would be
              "Assemblies:Deluxe Kit".

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          ids: Filter for specific inventory assembly items by their QuickBooks-assigned unique
              identifier(s).

              **IMPORTANT**: If you include this parameter, QuickBooks will ignore all other
              query parameters for this request.

              **NOTE**: If any of the values you specify in this parameter are not found, the
              request will return an error.

          limit: The maximum number of objects to return. Accepts values ranging from 1 to 150,
              defaults to 150. When used with cursor-based pagination, this parameter controls
              how many results are returned per page. To paginate through results, combine
              this with the `cursor` parameter. Each response will include a `nextCursor`
              value that can be passed to subsequent requests to retrieve the next page of
              results.

          name_contains: Filter for inventory assembly items whose `fullName` contains this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for inventory assembly items whose `fullName` ends with this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for inventory assembly items whose `fullName` sorts at or after this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters.

              When you set `nameFrom` or `nameTo`, QuickBooks returns inventory assembly items
              sorted by `fullName` in that order; without either, the order is not guaranteed.
              To page through inventory assembly items by name, see
              [Paging by name](https://docs.conductor.is/api-ref/pagination#paging-by-name).

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for inventory assembly items whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for inventory assembly items whose `fullName` sorts at or before this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters. If you also set `nameFrom`, it
              must not sort after this value, or QuickBooks returns an error.

              When you set `nameFrom` or `nameTo`, QuickBooks returns inventory assembly items
              sorted by `fullName` in that order; without either, the order is not guaranteed.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for inventory assembly items that are active, inactive, or both.

          updated_after: Filter for inventory assembly items updated on or after this date/time. Accepts
              the following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for inventory assembly items updated on or before this date/time. Accepts
              the following ISO 8601 formats:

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
            "/quickbooks-desktop/inventory-assembly-items",
            page=AsyncCursorPage[InventoryAssemblyItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "class_ids": class_ids,
                        "cursor": cursor,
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
                    inventory_assembly_item_list_params.InventoryAssemblyItemListParams,
                ),
            ),
            model=InventoryAssemblyItem,
        )

    async def count(
        self,
        *,
        conductor_end_user_id: str,
        class_ids: SequenceNotStr[str] | Omit = omit,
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
        Returns the total number of inventory assembly items that match your filters,
        without fetching the records themselves. It accepts only the list operation's
        filter parameters. Only paginated lists return `remainingCount`, the number of
        records left after the current page.

        Args:
          conductor_end_user_id: The ID of the End-User to receive this request.

          class_ids: Filter for inventory assembly items of these classes. A class is a way end-users
              can categorize inventory assembly items in QuickBooks.

          name_contains: Filter for inventory assembly items whose `fullName` contains this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameStartsWith` or
              `nameEndsWith`.

          name_ends_with: Filter for inventory assembly items whose `fullName` ends with this substring,
              case-insensitive.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameStartsWith`.

          name_from: Filter for inventory assembly items whose `fullName` sorts at or after this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          name_starts_with: Filter for inventory assembly items whose `fullName` starts with this substring,
              case-insensitive. To get everything under a parent, pass the parent's `fullName`
              followed by a colon, such as "ABC:". Records under a parent are not matched by
              the start of their own `name`; use `nameContains`.

              **NOTE**: If you use this parameter, you cannot also use `nameContains` or
              `nameEndsWith`.

          name_to: Filter for inventory assembly items whose `fullName` sorts at or before this
              value (inclusive), compared case-insensitively in QuickBooks' sort order:
              punctuation first, then digits, then letters. If you also set `nameFrom`, it
              must not sort after this value, or QuickBooks returns an error.

              **NOTE**: If you use this parameter, you cannot also use `nameContains`,
              `nameStartsWith`, or `nameEndsWith`.

          status: Filter for inventory assembly items that are active, inactive, or both.

          updated_after: Filter for inventory assembly items updated on or after this date/time. Accepts
              the following ISO 8601 formats:

              - **date-only** (YYYY-MM-DD) - QuickBooks Desktop interprets the date as the
                **start of the specified day** in the local timezone of the end-user's
                computer (e.g., `2025-01-01` → `2025-01-01T00:00:00`).
              - **datetime without timezone** (YYYY-MM-DDTHH:mm:ss) - QuickBooks Desktop
                interprets the timestamp in the local timezone of the end-user's computer.
              - **datetime with timezone** (YYYY-MM-DDTHH:mm:ss±HH:mm) - QuickBooks Desktop
                interprets the timestamp using the specified timezone.

          updated_before: Filter for inventory assembly items updated on or before this date/time. Accepts
              the following ISO 8601 formats:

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
            "/quickbooks-desktop/inventory-assembly-items/count",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "class_ids": class_ids,
                        "name_contains": name_contains,
                        "name_ends_with": name_ends_with,
                        "name_from": name_from,
                        "name_starts_with": name_starts_with,
                        "name_to": name_to,
                        "status": status,
                        "updated_after": updated_after,
                        "updated_before": updated_before,
                    },
                    inventory_assembly_item_count_params.InventoryAssemblyItemCountParams,
                ),
            ),
            cast_to=Count,
        )

    async def set_custom_fields(
        self,
        id: str,
        *,
        custom_fields: Iterable[inventory_assembly_item_set_custom_fields_params.CustomField],
        conductor_end_user_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InventoryAssemblyItem:
        """Sets or clears custom field values on an inventory assembly item.

        Each value you
        send replaces the existing value of its custom field. To clear a custom field's
        existing value, send an empty string. Custom fields you omit from your request
        keep their existing values.

        If the request fails, QuickBooks may still have saved some of the values you
        sent, because it saves each value separately. The error names the custom fields
        QuickBooks did not save. You can safely send the same request again.

        **NOTE**: This request has no `revisionNumber` parameter, but it still updates
        the inventory assembly item's `revisionNumber`. Use the `revisionNumber`
        returned in the response for your next update.

        Args:
          id: The QuickBooks-assigned unique identifier of the inventory assembly item to set
              custom fields on.

          custom_fields: The custom field values to set or clear on the inventory assembly item. Custom
              fields you leave out keep their values.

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
            path_template("/quickbooks-desktop/inventory-assembly-items/{id}/set-custom-fields", id=id),
            body=await async_maybe_transform(
                {"custom_fields": custom_fields},
                inventory_assembly_item_set_custom_fields_params.InventoryAssemblyItemSetCustomFieldsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=InventoryAssemblyItem,
        )


class InventoryAssemblyItemsResourceWithRawResponse:
    def __init__(self, inventory_assembly_items: InventoryAssemblyItemsResource) -> None:
        self._inventory_assembly_items = inventory_assembly_items

        self.create = to_raw_response_wrapper(
            inventory_assembly_items.create,
        )
        self.retrieve = to_raw_response_wrapper(
            inventory_assembly_items.retrieve,
        )
        self.update = to_raw_response_wrapper(
            inventory_assembly_items.update,
        )
        self.list = to_raw_response_wrapper(
            inventory_assembly_items.list,
        )
        self.count = to_raw_response_wrapper(
            inventory_assembly_items.count,
        )
        self.set_custom_fields = to_raw_response_wrapper(
            inventory_assembly_items.set_custom_fields,
        )


class AsyncInventoryAssemblyItemsResourceWithRawResponse:
    def __init__(self, inventory_assembly_items: AsyncInventoryAssemblyItemsResource) -> None:
        self._inventory_assembly_items = inventory_assembly_items

        self.create = async_to_raw_response_wrapper(
            inventory_assembly_items.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            inventory_assembly_items.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            inventory_assembly_items.update,
        )
        self.list = async_to_raw_response_wrapper(
            inventory_assembly_items.list,
        )
        self.count = async_to_raw_response_wrapper(
            inventory_assembly_items.count,
        )
        self.set_custom_fields = async_to_raw_response_wrapper(
            inventory_assembly_items.set_custom_fields,
        )


class InventoryAssemblyItemsResourceWithStreamingResponse:
    def __init__(self, inventory_assembly_items: InventoryAssemblyItemsResource) -> None:
        self._inventory_assembly_items = inventory_assembly_items

        self.create = to_streamed_response_wrapper(
            inventory_assembly_items.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            inventory_assembly_items.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            inventory_assembly_items.update,
        )
        self.list = to_streamed_response_wrapper(
            inventory_assembly_items.list,
        )
        self.count = to_streamed_response_wrapper(
            inventory_assembly_items.count,
        )
        self.set_custom_fields = to_streamed_response_wrapper(
            inventory_assembly_items.set_custom_fields,
        )


class AsyncInventoryAssemblyItemsResourceWithStreamingResponse:
    def __init__(self, inventory_assembly_items: AsyncInventoryAssemblyItemsResource) -> None:
        self._inventory_assembly_items = inventory_assembly_items

        self.create = async_to_streamed_response_wrapper(
            inventory_assembly_items.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            inventory_assembly_items.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            inventory_assembly_items.update,
        )
        self.list = async_to_streamed_response_wrapper(
            inventory_assembly_items.list,
        )
        self.count = async_to_streamed_response_wrapper(
            inventory_assembly_items.count,
        )
        self.set_custom_fields = async_to_streamed_response_wrapper(
            inventory_assembly_items.set_custom_fields,
        )
