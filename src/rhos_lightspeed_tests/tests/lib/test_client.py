"""Unit tests for saved-conversation requests."""

from unittest.mock import Mock

import pytest
import requests

from rhos_lightspeed_tests.lib.client import RHOSLightspeedClient


@pytest.fixture
def client():
    client = RHOSLightspeedClient("https://lightspeed.example", timeout=7)
    client.session = Mock(spec=requests.Session)
    return client


def test_get_conversation(client):
    response = client.get_conversation("conv-123")

    client.session.get.assert_called_once_with(
        "https://lightspeed.example/v2/conversations/conv-123", timeout=7
    )
    assert response is client.session.get.return_value


def test_delete_conversation(client):
    response = client.delete_conversation("conv-123")

    client.session.delete.assert_called_once_with(
        "https://lightspeed.example/v2/conversations/conv-123", timeout=7
    )
    assert response is client.session.delete.return_value
