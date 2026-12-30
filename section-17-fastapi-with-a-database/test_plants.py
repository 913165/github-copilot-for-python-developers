def make_grower(client):
    response = client.post("/growers", json={"name": "Oliver Green", "city": "York"})
    assert response.status_code == 201
    return response.json()["id"]


def test_create_plant(client):
    grower_id = make_grower(client)
    response = client.post(
        "/plants",
        json={"name": "Fern", "price": "12.50", "grower_id": grower_id},
    )
    assert response.status_code == 201
    assert response.json()["id"] is not None


def test_missing_plant(client):
    assert client.get("/plants/999").status_code == 404


def test_zero_price(client):
    grower_id = make_grower(client)
    response = client.post(
        "/plants",
        json={"name": "Fern", "price": "0", "grower_id": grower_id},
    )
    assert response.status_code == 422


def test_delete_plant(client):
    grower_id = make_grower(client)
    response = client.post(
        "/plants",
        json={"name": "Fern", "price": "12.50", "grower_id": grower_id},
    )
    assert response.status_code == 201
    plant_id = response.json()["id"]
    assert client.delete(f"/plants/{plant_id}").status_code == 204
    assert client.get(f"/plants/{plant_id}").status_code == 404


def test_duplicate_plant_name(client):
    grower_id = make_grower(client)
    plant = {"name": "Fern", "price": "12.50", "grower_id": grower_id}
    assert client.post("/plants", json=plant).status_code == 201
    assert client.post("/plants", json=plant).status_code == 409
