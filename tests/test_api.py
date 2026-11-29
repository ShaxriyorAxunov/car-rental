import pytest

from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def add_car(client, plate="01A123BC", price=300000):
    return client.post("/cars", json={"model": "Chevrolet Cobalt", "plate": plate,
                                      "daily_price": price})


def add_booking(client, start="2026-12-01", end="2026-12-04"):
    return client.post("/bookings", json={"car_id": 1, "customer": "Ali Valiyev",
                                          "start_date": start, "end_date": end})


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


# ---------- cars ----------
def test_create_and_list_cars(client):
    res = add_car(client)
    assert res.status_code == 201
    assert res.get_json()["status"] == "available"
    assert len(client.get("/cars").get_json()) == 1


def test_car_validation(client):
    assert client.post("/cars", json={"model": "Nexia"}).status_code == 400
    assert add_car(client, price=-5).status_code == 400


def test_duplicate_plate_rejected(client):
    add_car(client)
    assert add_car(client).status_code == 409


def test_filter_cars_by_status(client):
    add_car(client)
    add_car(client, plate="01B777AA")
    client.post("/cars/2/maintenance", json={"description": "Moy almashtirish"})
    assert len(client.get("/cars?status=available").get_json()) == 1


# ---------- bookings ----------
def test_booking_calculates_price(client):
    add_car(client)
    res = add_booking(client)
    assert res.status_code == 201
    data = res.get_json()
    assert data["days"] == 3
    assert data["total_price"] == 900000
    assert data["status"] == "pending"


def test_booking_invalid_dates(client):
    add_car(client)
    assert add_booking(client, start="2026-12-05", end="2026-12-01").status_code == 400
    assert add_booking(client, start="xato", end="2026-12-01").status_code == 400


def test_booking_overlap_rejected(client):
    add_car(client)
    add_booking(client)
    assert add_booking(client, start="2026-12-03", end="2026-12-06").status_code == 409
    # chegaradagi sana: eski bron tugagan kuni yangi bron boshlanishi mumkin
    assert add_booking(client, start="2026-12-04", end="2026-12-06").status_code == 201


def test_booking_unknown_car(client):
    assert add_booking(client).status_code == 404


def test_cancel_booking_frees_dates(client):
    add_car(client)
    add_booking(client)
    assert client.post("/bookings/1/cancel").get_json()["status"] == "cancelled"
    assert add_booking(client).status_code == 201


# ---------- payments ----------
def test_payment_confirms_booking(client):
    add_car(client)
    add_booking(client)
    res = client.post("/payments", json={"booking_id": 1, "amount": 900000})
    assert res.status_code == 201
    booking = client.get("/bookings/1").get_json()
    assert booking["paid"] is True
    assert booking["status"] == "confirmed"


def test_payment_wrong_amount(client):
    add_car(client)
    add_booking(client)
    assert client.post("/payments", json={"booking_id": 1, "amount": 1}).status_code == 400


def test_double_payment_rejected(client):
    add_car(client)
    add_booking(client)
    client.post("/payments", json={"booking_id": 1, "amount": 900000})
    assert client.post("/payments", json={"booking_id": 1, "amount": 900000}).status_code == 409


def test_paid_booking_cannot_be_cancelled(client):
    add_car(client)
    add_booking(client)
    client.post("/payments", json={"booking_id": 1, "amount": 900000})
    assert client.post("/bookings/1/cancel").status_code == 409


# ---------- maintenance ----------
def test_maintenance_blocks_booking(client):
    add_car(client)
    res = client.post("/cars/1/maintenance", json={"description": "Tormoz kolodkasi"})
    assert res.status_code == 201
    assert client.get("/cars/1").get_json()["status"] == "maintenance"
    assert add_booking(client).status_code == 409


def test_close_maintenance_makes_car_available(client):
    add_car(client)
    client.post("/cars/1/maintenance", json={"description": "Moy almashtirish"})
    client.post("/maintenance/1/close")
    assert client.get("/cars/1").get_json()["status"] == "available"
    assert add_booking(client).status_code == 201
