# System Under Test

## pt-BR

### Nome

`AutoParts Assistant API`

### Descricao

API ficticia de um assistente de pecas automotivas que ajuda usuarios a localizar componentes, descobrir itens relacionados e montar um carrinho para compra futura.

### Fluxos principais

#### 1. Buscar produto

O usuario informa um termo de busca e, opcionalmente, uma categoria. O sistema retorna produtos compativeis, quantidade total e metadados de busca.

`POST /v1/products/search`

Exemplo de requisicao:

```json
{
  "query": "brake pad",
  "category": "brakes",
  "limit": 2
}
```

Exemplo de resposta:

```json
{
  "query": "brake pad",
  "total": 2,
  "items": [
    {
      "product_id": "BP-1001",
      "name": "Ceramic Brake Pad Front Set",
      "category": "brakes",
      "price": 189.9,
      "stock": 14
    },
    {
      "product_id": "BP-1002",
      "name": "Premium Brake Pad Rear Set",
      "category": "brakes",
      "price": 164.5,
      "stock": 9
    }
  ]
}
```

#### 2. Visualizar sugestoes

O usuario consulta produtos relacionados a um item retornado na busca.

`GET /v1/products/{product_id}/suggestions`

Exemplo de resposta:

```json
{
  "product_id": "BP-1001",
  "suggestions": [
    {
      "product_id": "BF-2001",
      "name": "Brake Fluid DOT 4",
      "category": "fluids"
    },
    {
      "product_id": "SR-3001",
      "name": "Rotor Cleaning Spray",
      "category": "maintenance"
    }
  ]
}
```

#### 3. Adicionar ao carrinho

O usuario adiciona um item valido ao carrinho informando `cart_id`, `product_id` e `quantity`.

`POST /v1/cart/items`

Exemplo de requisicao:

```json
{
  "cart_id": "CART-9001",
  "product_id": "BP-1001",
  "quantity": 1
}
```

Exemplo de resposta:

```json
{
  "cart_id": "CART-9001",
  "status": "item_added",
  "items_count": 1,
  "subtotal": 189.9
}
```

### Regras principais

- `query` e obrigatorio na busca
- `limit` deve ficar entre `1` e `20`
- sugestoes devem retornar `404` para produto inexistente
- o carrinho nao aceita `quantity <= 0`
- o carrinho nao aceita produto sem estoque

## English

### Name

`AutoParts Assistant API`

### Description

Fictional API for an automotive parts assistant that helps users find components, discover related items, and build a cart for a future purchase.

### Main flows

#### 1. Search product

The user provides a search term and optionally a category. The system returns matching products, total count, and search metadata.

`POST /v1/products/search`

Request example:

```json
{
  "query": "brake pad",
  "category": "brakes",
  "limit": 2
}
```

Response example:

```json
{
  "query": "brake pad",
  "total": 2,
  "items": [
    {
      "product_id": "BP-1001",
      "name": "Ceramic Brake Pad Front Set",
      "category": "brakes",
      "price": 189.9,
      "stock": 14
    },
    {
      "product_id": "BP-1002",
      "name": "Premium Brake Pad Rear Set",
      "category": "brakes",
      "price": 164.5,
      "stock": 9
    }
  ]
}
```

#### 2. View suggestions

The user checks related products for an item returned by search.

`GET /v1/products/{product_id}/suggestions`

Response example:

```json
{
  "product_id": "BP-1001",
  "suggestions": [
    {
      "product_id": "BF-2001",
      "name": "Brake Fluid DOT 4",
      "category": "fluids"
    },
    {
      "product_id": "SR-3001",
      "name": "Rotor Cleaning Spray",
      "category": "maintenance"
    }
  ]
}
```

#### 3. Add to cart

The user adds a valid item to the cart by providing `cart_id`, `product_id`, and `quantity`.

`POST /v1/cart/items`

Request example:

```json
{
  "cart_id": "CART-9001",
  "product_id": "BP-1001",
  "quantity": 1
}
```

Response example:

```json
{
  "cart_id": "CART-9001",
  "status": "item_added",
  "items_count": 1,
  "subtotal": 189.9
}
```

### Core rules

- `query` is required in search
- `limit` must be between `1` and `20`
- suggestions must return `404` for an unknown product
- cart does not accept `quantity <= 0`
- cart does not accept out-of-stock products
