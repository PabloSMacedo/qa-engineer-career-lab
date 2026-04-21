import pytest

from utils.schemas import assert_product_schema, assert_search_response_schema


def test_search_returns_matching_products(client, payloads):
    response = client.search_products(payloads["valid_search"])

    assert response.status_code == 200
    body = response.json()
    assert_search_response_schema(body)
    assert body["total"] >= 1
    assert body["items"][0]["category"] == "brakes"
    for product in body["items"]:
        assert_product_schema(product)


def test_search_requires_query(client, payloads):
    response = client.search_products(payloads["missing_query"])

    assert response.status_code == 400
    assert response.json()["error"] == "query is required"


@pytest.mark.parametrize(
    ("payload_key", "expected_error"),
    [
        ("invalid_limit_low", "limit must be between 1 and 20"),
        ("invalid_limit_high", "limit must be between 1 and 20"),
    ],
)
def test_search_rejects_invalid_limits(client, payloads, payload_key, expected_error):
    response = client.search_products(payloads[payload_key])

    assert response.status_code == 400
    assert response.json()["error"] == expected_error
