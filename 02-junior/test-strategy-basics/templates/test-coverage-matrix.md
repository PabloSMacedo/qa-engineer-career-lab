# Test Coverage Matrix

## pt-BR

| Regra | BDD | Manual | Automacao |
| --- | --- | --- | --- |
| busca exige `query` | sim | `API-002` | `test_search_requires_query` |
| sugestao exige produto existente | sim | `API-005` | nao |
| carrinho exige estoque | sim | `API-008` | `test_add_out_of_stock_product_is_rejected` |

## English

| Rule | BDD | Manual | Automation |
| --- | --- | --- | --- |
| search requires `query` | yes | `API-002` | `test_search_requires_query` |
| suggestion requires existing product | yes | `API-005` | no |
| cart requires stock | yes | `API-008` | `test_add_out_of_stock_product_is_rejected` |
