# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from conductor import Conductor, AsyncConductor
from tests.utils import assert_matches_type
from conductor.types.qbd import (
    SalesTaxGroupItem,
)
from conductor.pagination import SyncCursorPage, AsyncCursorPage
from conductor.types.shared import Count

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSalesTaxGroupItems:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
            barcode={
                "allow_override": False,
                "assign_even_if_used": False,
                "value": "012345678905",
            },
            description="Combined city, county, and state sales tax",
            external_id="12345678-abcd-1234-abcd-1234567890ab",
            is_active=True,
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_method_retrieve_with_all_params(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
            custom_field_owner_ids=["0"],
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Conductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.qbd.sales_tax_group_items.with_raw_response.retrieve(
                id="",
                conductor_end_user_id="end_usr_1234567abcdefg",
            )

    @parametrize
    def test_method_update(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
            barcode={
                "allow_override": False,
                "assign_even_if_used": False,
                "value": "012345678905",
            },
            description="Combined city, county, and state sales tax",
            is_active=True,
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Conductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.qbd.sales_tax_group_items.with_raw_response.update(
                id="",
                revision_number="1721172183",
                conductor_end_user_id="end_usr_1234567abcdefg",
            )

    @parametrize
    def test_method_list(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
            cursor="12345678-abcd-abcd-example-1234567890ab",
            custom_field_owner_ids=["0"],
            ids=["80000001-1234567890"],
            limit=150,
            name_contains="ABC",
            name_ends_with="ABC",
            name_from="A",
            names=["Standard Tax Group"],
            name_starts_with="ABC",
            name_to="Z",
            status="active",
            updated_after="2025-01-01T12:34:56+00:00",
            updated_before="2025-02-01T12:34:56+00:00",
        )
        assert_matches_type(SyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(SyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(SyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_count(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    def test_method_count_with_all_params(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
            name_contains="ABC",
            name_ends_with="ABC",
            name_from="A",
            name_starts_with="ABC",
            name_to="Z",
            status="active",
            updated_after="2025-01-01T12:34:56+00:00",
            updated_before="2025-02-01T12:34:56+00:00",
        )
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_count(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_count(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(Count, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_set_custom_fields(self, client: Conductor) -> None:
        sales_tax_group_item = client.qbd.sales_tax_group_items.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_raw_response_set_custom_fields(self, client: Conductor) -> None:
        response = client.qbd.sales_tax_group_items.with_raw_response.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    def test_streaming_response_set_custom_fields(self, client: Conductor) -> None:
        with client.qbd.sales_tax_group_items.with_streaming_response.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_set_custom_fields(self, client: Conductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.qbd.sales_tax_group_items.with_raw_response.set_custom_fields(
                id="",
                custom_fields=[
                    {
                        "name": "Customer Rating",
                        "value": "Gold",
                    }
                ],
                conductor_end_user_id="end_usr_1234567abcdefg",
            )


class TestAsyncSalesTaxGroupItems:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
            barcode={
                "allow_override": False,
                "assign_even_if_used": False,
                "value": "012345678905",
            },
            description="Combined city, county, and state sales tax",
            external_id="12345678-abcd-1234-abcd-1234567890ab",
            is_active=True,
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.create(
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
            custom_field_owner_ids=["0"],
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.retrieve(
            id="80000001-1234567890",
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncConductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.qbd.sales_tax_group_items.with_raw_response.retrieve(
                id="",
                conductor_end_user_id="end_usr_1234567abcdefg",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
            barcode={
                "allow_override": False,
                "assign_even_if_used": False,
                "value": "012345678905",
            },
            description="Combined city, county, and state sales tax",
            is_active=True,
            name="Standard Tax Group",
            sales_tax_item_ids=["80000001-1234567890"],
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.update(
            id="80000001-1234567890",
            revision_number="1721172183",
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncConductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.qbd.sales_tax_group_items.with_raw_response.update(
                id="",
                revision_number="1721172183",
                conductor_end_user_id="end_usr_1234567abcdefg",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(AsyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
            cursor="12345678-abcd-abcd-example-1234567890ab",
            custom_field_owner_ids=["0"],
            ids=["80000001-1234567890"],
            limit=150,
            name_contains="ABC",
            name_ends_with="ABC",
            name_from="A",
            names=["Standard Tax Group"],
            name_starts_with="ABC",
            name_to="Z",
            status="active",
            updated_after="2025-01-01T12:34:56+00:00",
            updated_before="2025-02-01T12:34:56+00:00",
        )
        assert_matches_type(AsyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(AsyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(AsyncCursorPage[SalesTaxGroupItem], sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_count(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_method_count_with_all_params(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
            name_contains="ABC",
            name_ends_with="ABC",
            name_from="A",
            name_starts_with="ABC",
            name_to="Z",
            status="active",
            updated_after="2025-01-01T12:34:56+00:00",
            updated_before="2025-02-01T12:34:56+00:00",
        )
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_count(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(Count, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_count(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(Count, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_set_custom_fields(self, async_client: AsyncConductor) -> None:
        sales_tax_group_item = await async_client.qbd.sales_tax_group_items.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_raw_response_set_custom_fields(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.sales_tax_group_items.with_raw_response.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sales_tax_group_item = await response.parse()
        assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

    @parametrize
    async def test_streaming_response_set_custom_fields(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.sales_tax_group_items.with_streaming_response.set_custom_fields(
            id="80000001-1234567890",
            custom_fields=[
                {
                    "name": "Customer Rating",
                    "value": "Gold",
                }
            ],
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sales_tax_group_item = await response.parse()
            assert_matches_type(SalesTaxGroupItem, sales_tax_group_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_set_custom_fields(self, async_client: AsyncConductor) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.qbd.sales_tax_group_items.with_raw_response.set_custom_fields(
                id="",
                custom_fields=[
                    {
                        "name": "Customer Rating",
                        "value": "Gold",
                    }
                ],
                conductor_end_user_id="end_usr_1234567abcdefg",
            )
