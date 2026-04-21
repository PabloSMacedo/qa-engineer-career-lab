# Traceability

## pt-BR

| BDD | Teste manual | Automacao | Bug |
| --- | --- | --- | --- |
| Search by valid term and category | `API-001` | `test_search_returns_matching_products` | N/A |
| Search without query | `API-002` | `test_search_requires_query` | N/A |
| Add valid product to cart | `API-006` | `test_add_to_cart_returns_created_status` | N/A |
| Add out-of-stock product to cart | `API-008` | `test_add_out_of_stock_product_is_rejected` | `BUG-002` |
| Unknown product suggestions | `API-005` | N/A | `BUG-001` |

## English

| BDD | Manual test | Automation | Bug |
| --- | --- | --- | --- |
| Search by valid term and category | `API-001` | `test_search_returns_matching_products` | N/A |
| Search without query | `API-002` | `test_search_requires_query` | N/A |
| Add valid product to cart | `API-006` | `test_add_to_cart_returns_created_status` | N/A |
| Add out-of-stock product to cart | `API-008` | `test_add_out_of_stock_product_is_rejected` | `BUG-002` |
| Unknown product suggestions | `API-005` | N/A | `BUG-001` |
