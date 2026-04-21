# Validation Rules

## pt-BR

- `query` nao pode ser vazio ou ausente.
- `limit` deve ficar entre `1` e `20`.
- `product_id` precisa existir para consultar sugestoes.
- `quantity` deve ser maior que zero.
- itens sem estoque devem ser bloqueados no carrinho.
- respostas de sucesso devem manter campos obrigatorios e tipos coerentes.

## English

- `query` cannot be empty or missing.
- `limit` must stay between `1` and `20`.
- `product_id` must exist to fetch suggestions.
- `quantity` must be greater than zero.
- out-of-stock items must be blocked from the cart.
- successful responses must keep required fields and coherent types.
