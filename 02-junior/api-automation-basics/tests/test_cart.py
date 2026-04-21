import pytest

from utils.schemas import assert_cart_response_schema


def test_add_to_cart_returns_created_status(client):
    payload = {
        "cart_id": "CART-9001",
        "product_id": "BP-1001",
        "quantity": 1,
    }

    response = client.add_to_cart(payload)

    assert response.status_code == 201
    body = response.json()
    assert_cart_response_schema(body)
    assert body["status"] == "item_added"
    assert body["subtotal"] > 0


def test_add_out_of_stock_product_is_rejected(client):
    payload = {
        "cart_id": "CART-9001",
        "product_id": "OF-9001",
        "quantity": 1,
    }

    response = client.add_to_cart(payload)

    assert response.status_code == 409
    assert response.json()["error"] == "item is out of stock"


@pytest.mark.parametrize("payload_key", ["invalid_quantity_cart", "negative_quantity_cart"])
def test_add_to_cart_rejects_invalid_quantities(client, payloads, payload_key):
    response = client.add_to_cart(payloads[payload_key])

    assert response.status_code == 400
    assert response.json()["error"] == "quantity must be greater than zero"


def test_add_to_cart_rejects_unknown_product(client, payloads):
    response = client.add_to_cart(payloads["unknown_product_cart"])

    assert response.status_code == 404
    assert response.json()["error"] == "product not found"
