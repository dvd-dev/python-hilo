"""Tests for the location requests of the API."""

from unittest.mock import AsyncMock, MagicMock

from pyhilo import API, AbstractAuth
from pyhilo.const import API_AUTOMATION_ENDPOINT


async def test_get_location_name_returns_the_name_set_in_the_app() -> None:
    api = API(session=MagicMock(), auth=AsyncMock(spec=AbstractAuth))
    api.async_request = AsyncMock(
        return_value=[
            {
                "id": 1234,
                "locationHiloId": "urn:hilo:crm:abc-123",
                "name": "Chalet",
                "postalCode": "A1A 1A1",
            }
        ]
    )

    assert await api.get_location_name() == "Chalet"
    api.async_request.assert_awaited_once_with(
        "get", f"{API_AUTOMATION_ENDPOINT}/Locations"
    )
