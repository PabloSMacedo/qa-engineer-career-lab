def assert_required_keys(payload, required_keys):
    missing_keys = [key for key in required_keys if key not in payload]
    assert not missing_keys, f"Missing required keys: {missing_keys}"


def assert_search_response_schema(payload):
    assert_required_keys(payload, ["query", "total", "items"])
    assert isinstance(payload["query"], str)
    assert isinstance(payload["total"], int)
    assert isinstance(payload["items"], list)


def assert_product_schema(product):
    assert_required_keys(product, ["product_id", "name", "category", "price", "stock"])
    assert isinstance(product["product_id"], str)
    assert isinstance(product["name"], str)
    assert isinstance(product["category"], str)
    assert isinstance(product["price"], (int, float))
    assert isinstance(product["stock"], int)


def assert_suggestions_response_schema(payload):
    assert_required_keys(payload, ["product_id", "suggestions"])
    assert isinstance(payload["product_id"], str)
    assert isinstance(payload["suggestions"], list)


def assert_cart_response_schema(payload):
    assert_required_keys(payload, ["cart_id", "status", "items_count", "subtotal"])
    assert isinstance(payload["cart_id"], str)
    assert isinstance(payload["status"], str)
    assert isinstance(payload["items_count"], int)
    assert isinstance(payload["subtotal"], (int, float))
