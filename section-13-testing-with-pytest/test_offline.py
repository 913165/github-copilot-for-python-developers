import pytest
import requests

import weather


def test_clothes_propagates_connection_error(monkeypatch):
    def fail(*args, **kwargs):
        raise requests.ConnectionError()

    monkeypatch.setattr(requests, "get", fail)

    with pytest.raises(requests.ConnectionError):
        weather.clothes("Paris")
