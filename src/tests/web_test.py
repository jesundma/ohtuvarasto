from concurrent.futures import ThreadPoolExecutor

import pytest

from web import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def create_warehouse(client, name="Mehu", capacity="10"):
    return client.post(
        "/warehouses",
        data={"name": name, "capacity": capacity},
        follow_redirects=True,
    )


def test_warehouses_can_be_created_and_listed(client):
    response = create_warehouse(client)
    assert response.status_code == 200
    assert b"Mehu" in response.data
    assert b"Tilavuus: 10.0" in response.data
    assert b"Saldo: 0" in response.data

    response = create_warehouse(client, "Olut", "20")
    assert response.status_code == 200
    assert b"Mehu" in response.data
    assert b"Olut" in response.data


@pytest.mark.parametrize(
    ("name", "capacity"),
    [
        ("", "10"),
        ("   ", "10"),
        ("Mehu", ""),
        ("Mehu", "0"),
        ("Mehu", "-1"),
        ("Mehu", "invalid"),
        ("Mehu", "nan"),
        ("Mehu", "inf"),
    ],
)
def test_invalid_warehouse_is_rejected(client, name, capacity):
    response = create_warehouse(client, name, capacity)
    assert response.status_code == 400
    assert b"role=\"alert\"" in response.data
    assert b"Varastoja ei ole viel\xc3\xa4 luotu." in response.data


def test_stock_can_be_added_and_withdrawn(client):
    create_warehouse(client)

    response = client.post("/warehouses/0/add", data={"amount": "7"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Saldo: 7.0" in response.data

    response = client.post(
        "/warehouses/0/withdraw",
        data={"amount": "3"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Saldo: 4.0" in response.data


def test_fractional_stock_operations_preserve_decimal_boundaries(client):
    create_warehouse(client, capacity="0.3")

    response = client.post("/warehouses/0/add", data={"amount": "0.1"})
    assert response.status_code == 303
    response = client.post("/warehouses/0/add", data={"amount": "0.2"})
    assert response.status_code == 303

    response = client.post("/warehouses/0/withdraw", data={"amount": "0.1"})
    assert response.status_code == 303
    response = client.post("/warehouses/0/withdraw", data={"amount": "0.2"})
    assert response.status_code == 303


def test_overlapping_withdrawals_are_serialized(client):
    create_warehouse(client, capacity="5")
    client.post("/warehouses/0/add", data={"amount": "5"})

    def withdraw(_):
        with client.application.test_client() as concurrent_client:
            return concurrent_client.post("/warehouses/0/withdraw", data={"amount": "4"})

    with ThreadPoolExecutor(max_workers=2) as executor:
        responses = list(executor.map(withdraw, range(2)))

    assert sorted(response.status_code for response in responses) == [303, 400]
    assert b"Saldo: 1.0" in client.get("/").data


def test_addition_over_capacity_is_rejected_without_changing_balance(client):
    create_warehouse(client)
    client.post("/warehouses/0/add", data={"amount": "8"})

    response = client.post("/warehouses/0/add", data={"amount": "3"})
    assert response.status_code == 400
    assert "Määrä ylittää varaston vapaan tilavuuden.".encode() in response.data
    assert b"Saldo: 8.0" in response.data


def test_withdrawal_over_balance_is_rejected_without_changing_balance(client):
    create_warehouse(client)
    client.post("/warehouses/0/add", data={"amount": "5"})

    response = client.post("/warehouses/0/withdraw", data={"amount": "6"})
    assert response.status_code == 400
    assert "Varastossa ei ole riittävästi tavaraa.".encode() in response.data
    assert b"Saldo: 5.0" in response.data


@pytest.mark.parametrize("amount", ["", "0", "-1", "invalid", "nan", "inf"])
@pytest.mark.parametrize("action", ["add", "withdraw"])
def test_invalid_stock_quantity_is_rejected_without_changing_balance(client, amount, action):
    create_warehouse(client)
    client.post("/warehouses/0/add", data={"amount": "5"})

    response = client.post(f"/warehouses/0/{action}", data={"amount": amount})
    assert response.status_code == 400
    assert "Määrän on oltava positiivinen luku.".encode() in response.data
    assert b"Saldo: 5.0" in response.data
