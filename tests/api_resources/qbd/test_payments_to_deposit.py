# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from conductor import Conductor, AsyncConductor
from tests.utils import assert_matches_type
from conductor.types.qbd import PaymentsToDepositListResponse
from conductor.types.shared import Count

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPaymentsToDeposit:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Conductor) -> None:
        payments_to_deposit = client.qbd.payments_to_deposit.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Conductor) -> None:
        response = client.qbd.payments_to_deposit.with_raw_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payments_to_deposit = response.parse()
        assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Conductor) -> None:
        with client.qbd.payments_to_deposit.with_streaming_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payments_to_deposit = response.parse()
            assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_count(self, client: Conductor) -> None:
        payments_to_deposit = client.qbd.payments_to_deposit.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(Count, payments_to_deposit, path=["response"])

    @parametrize
    def test_raw_response_count(self, client: Conductor) -> None:
        response = client.qbd.payments_to_deposit.with_raw_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payments_to_deposit = response.parse()
        assert_matches_type(Count, payments_to_deposit, path=["response"])

    @parametrize
    def test_streaming_response_count(self, client: Conductor) -> None:
        with client.qbd.payments_to_deposit.with_streaming_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payments_to_deposit = response.parse()
            assert_matches_type(Count, payments_to_deposit, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncPaymentsToDeposit:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncConductor) -> None:
        payments_to_deposit = await async_client.qbd.payments_to_deposit.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.payments_to_deposit.with_raw_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payments_to_deposit = await response.parse()
        assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.payments_to_deposit.with_streaming_response.list(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payments_to_deposit = await response.parse()
            assert_matches_type(PaymentsToDepositListResponse, payments_to_deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_count(self, async_client: AsyncConductor) -> None:
        payments_to_deposit = await async_client.qbd.payments_to_deposit.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )
        assert_matches_type(Count, payments_to_deposit, path=["response"])

    @parametrize
    async def test_raw_response_count(self, async_client: AsyncConductor) -> None:
        response = await async_client.qbd.payments_to_deposit.with_raw_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        payments_to_deposit = await response.parse()
        assert_matches_type(Count, payments_to_deposit, path=["response"])

    @parametrize
    async def test_streaming_response_count(self, async_client: AsyncConductor) -> None:
        async with async_client.qbd.payments_to_deposit.with_streaming_response.count(
            conductor_end_user_id="end_usr_1234567abcdefg",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            payments_to_deposit = await response.parse()
            assert_matches_type(Count, payments_to_deposit, path=["response"])

        assert cast(Any, response.is_closed) is True
