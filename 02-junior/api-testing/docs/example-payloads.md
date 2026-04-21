# Example Payloads

## pt-BR

### Busca valida

```json
{
  "query": "brake pad",
  "category": "brakes",
  "limit": 2
}
```

### Busca invalida

```json
{
  "category": "brakes",
  "limit": 2
}
```

### Carrinho invalido

```json
{
  "cart_id": "CART-9001",
  "product_id": "OF-9001",
  "quantity": 1
}
```

## English

### Valid search

```json
{
  "query": "brake pad",
  "category": "brakes",
  "limit": 2
}
```

### Invalid search

```json
{
  "category": "brakes",
  "limit": 2
}
```

### Invalid cart request

```json
{
  "cart_id": "CART-9001",
  "product_id": "OF-9001",
  "quantity": 1
}
```
