from utils.schemas import assert_suggestions_response_schema


def test_get_suggestions_returns_related_products(client):
    response = client.get_suggestions("BP-1001")

    assert response.status_code == 200
    body = response.json()
    assert_suggestions_response_schema(body)
    assert len(body["suggestions"]) >= 1


def test_get_suggestions_rejects_unknown_product(client):
    response = client.get_suggestions("UNKNOWN")

    assert response.status_code == 404
    assert response.json()["error"] == "product not found"
