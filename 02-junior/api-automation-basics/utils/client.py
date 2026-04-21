from utils.fake_api import FakeAutoPartsAPI


class AutoPartsAssistantClient:
    def __init__(self, backend=None):
        self.backend = backend or FakeAutoPartsAPI()

    def _call(self, operation, *args, **kwargs):
        handler = getattr(self.backend, operation)
        return handler(*args, **kwargs)

    def search_products(self, payload):
        return self._call("search_products", payload)

    def get_suggestions(self, product_id):
        return self._call("get_suggestions", product_id)

    def add_to_cart(self, payload):
        return self._call("add_cart_item", payload)
