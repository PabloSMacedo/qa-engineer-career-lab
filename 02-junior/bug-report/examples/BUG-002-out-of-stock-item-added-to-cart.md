# BUG-002 - Cart accepts out-of-stock product

## pt-BR

### Severidade

Alta

### Passos para reproduzir

1. Enviar `POST /v1/cart/items`
2. Usar o payload abaixo:

```json
{
  "cart_id": "CART-9001",
  "product_id": "OF-9001",
  "quantity": 1
}
```

3. Observar o status e o subtotal retornado

### Resultado esperado

O endpoint deve retornar `409` e bloquear a adicao quando o produto estiver sem estoque.

### Resultado atual

O endpoint retorna sucesso e adiciona o item ao carrinho.

### Impacto

O fluxo permite promessa de venda para item indisponivel, criando risco operacional e de experiencia do cliente.

## English

### Severity

High

### Steps to reproduce

1. Send `POST /v1/cart/items`
2. Use the payload below:

```json
{
  "cart_id": "CART-9001",
  "product_id": "OF-9001",
  "quantity": 1
}
```

3. Observe the returned status and subtotal

### Expected result

The endpoint should return `409` and block the addition when the product is out of stock.

### Actual result

The endpoint returns success and adds the item to the cart.

### Impact

The flow allows a sale promise for an unavailable item, creating operational and customer-experience risk.
