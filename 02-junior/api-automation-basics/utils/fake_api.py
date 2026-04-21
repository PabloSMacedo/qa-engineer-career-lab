PRODUCTS = [
    {
        "product_id": "BP-1001",
        "name": "Ceramic Brake Pad Front Set",
        "category": "brakes",
        "price": 189.9,
        "stock": 14,
    },
    {
        "product_id": "BP-1002",
        "name": "Premium Brake Pad Rear Set",
        "category": "brakes",
        "price": 164.5,
        "stock": 9,
    },
    {
        "product_id": "OF-9001",
        "name": "Oil Filter Economy",
        "category": "filters",
        "price": 49.9,
        "stock": 0,
    },
]

SUGGESTIONS = {
    "BP-1001": [
        {
            "product_id": "BF-2001",
            "name": "Brake Fluid DOT 4",
            "category": "fluids",
        },
        {
            "product_id": "SR-3001",
            "name": "Rotor Cleaning Spray",
            "category": "maintenance",
        },
    ],
    "BP-1002": [
        {
            "product_id": "BF-2001",
            "name": "Brake Fluid DOT 4",
            "category": "fluids",
        }
    ],
    "OF-9001": [],
}


class FakeResponse:
    def __init__(self, status_code, body):
        self.status_code = status_code
        self._body = body

    def json(self):
        return self._body


class FakeAutoPartsAPI:
    def __init__(self):
        self.carts = {}

    def search_products(self, payload):
        query = payload.get("query")
        limit = payload.get("limit", 10)
        category = payload.get("category")

        if not query:
            return FakeResponse(400, {"error": "query is required"})

        if limit < 1 or limit > 20:
            return FakeResponse(400, {"error": "limit must be between 1 and 20"})

        items = [
            product
            for product in PRODUCTS
            if query.lower() in product["name"].lower()
            and (category is None or product["category"] == category)
        ]

        return FakeResponse(
            200,
            {
                "query": query,
                "total": len(items),
                "items": items[:limit],
            },
        )

    def get_suggestions(self, product_id):
        if product_id not in SUGGESTIONS:
            return FakeResponse(404, {"error": "product not found"})

        return FakeResponse(
            200,
            {
                "product_id": product_id,
                "suggestions": SUGGESTIONS[product_id],
            },
        )

    def add_cart_item(self, payload):
        cart_id = payload.get("cart_id")
        product_id = payload.get("product_id")
        quantity = payload.get("quantity")

        if quantity is None or quantity <= 0:
            return FakeResponse(400, {"error": "quantity must be greater than zero"})

        product = next((item for item in PRODUCTS if item["product_id"] == product_id), None)
        if product is None:
            return FakeResponse(404, {"error": "product not found"})

        if product["stock"] <= 0:
            return FakeResponse(409, {"error": "item is out of stock"})

        cart = self.carts.setdefault(cart_id, [])
        cart.append({"product_id": product_id, "quantity": quantity, "price": product["price"]})
        subtotal = sum(item["quantity"] * item["price"] for item in cart)

        return FakeResponse(
            201,
            {
                "cart_id": cart_id,
                "status": "item_added",
                "items_count": len(cart),
                "subtotal": round(subtotal, 2),
            },
        )
