import weather


def test_clothes_on_cold_day(monkeypatch):
    monkeypatch.setattr(weather, "temperature", lambda city: 5)
    assert weather.clothes("Paris") == "Take a coat"


def test_clothes_on_warm_day(monkeypatch):
    monkeypatch.setattr(weather, "temperature", lambda city: 20)
    assert weather.clothes("Paris") == "A shirt is enough"
