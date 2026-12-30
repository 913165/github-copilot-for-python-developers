import asyncio
from unittest.mock import AsyncMock

import price_checker


def test_good_shop(monkeypatch):
    monkeypatch.setattr(price_checker, "ask_price", AsyncMock(return_value=10))
    result = asyncio.run(price_checker.check_shop("Mega Store"))
    assert result == ("Mega Store", 10, None)


def test_closed_shop(monkeypatch):
    fake = AsyncMock(side_effect=ConnectionError("shop is closed"))
    monkeypatch.setattr(price_checker, "ask_price", fake)
    result = asyncio.run(price_checker.check_shop("Mega Store"))
    assert result == ("Mega Store", None, "shop is closed")
