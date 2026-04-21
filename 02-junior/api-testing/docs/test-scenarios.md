# Test Scenarios

## pt-BR

| ID | Endpoint | Cenario | Tipo | Resultado esperado |
| --- | --- | --- | --- | --- |
| `API-001` | `POST /v1/products/search` | Buscar produto com termo valido e categoria existente | Positivo | `200`, lista com itens e `total > 0` |
| `API-002` | `POST /v1/products/search` | Buscar produto sem informar `query` | Negativo | `400`, mensagem de validacao |
| `API-003` | `POST /v1/products/search` | Buscar produto com `limit=25` | Negativo | `400`, erro de faixa invalida |
| `API-004` | `GET /v1/products/BP-1001/suggestions` | Consultar sugestoes para produto existente | Positivo | `200`, sugestoes nao vazias |
| `API-005` | `GET /v1/products/UNKNOWN/suggestions` | Consultar sugestoes para produto inexistente | Negativo | `404`, produto nao encontrado |
| `API-006` | `POST /v1/cart/items` | Adicionar item valido ao carrinho | Positivo | `201`, `status=item_added` |
| `API-007` | `POST /v1/cart/items` | Adicionar item com `quantity=0` | Negativo | `400`, validacao de quantidade |
| `API-008` | `POST /v1/cart/items` | Adicionar item sem estoque | Negativo | `409`, estoque indisponivel |

## English

| ID | Endpoint | Scenario | Type | Expected result |
| --- | --- | --- | --- | --- |
| `API-001` | `POST /v1/products/search` | Search product with valid term and existing category | Positive | `200`, item list and `total > 0` |
| `API-002` | `POST /v1/products/search` | Search product without `query` | Negative | `400`, validation message |
| `API-003` | `POST /v1/products/search` | Search product with `limit=25` | Negative | `400`, invalid range error |
| `API-004` | `GET /v1/products/BP-1001/suggestions` | Fetch suggestions for existing product | Positive | `200`, non-empty suggestions |
| `API-005` | `GET /v1/products/UNKNOWN/suggestions` | Fetch suggestions for unknown product | Negative | `404`, product not found |
| `API-006` | `POST /v1/cart/items` | Add valid item to cart | Positive | `201`, `status=item_added` |
| `API-007` | `POST /v1/cart/items` | Add item with `quantity=0` | Negative | `400`, quantity validation |
| `API-008` | `POST /v1/cart/items` | Add out-of-stock item | Negative | `409`, unavailable stock |
