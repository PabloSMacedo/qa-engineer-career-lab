# BUG-001 - Unknown product suggestions return 200 instead of 404

## pt-BR

### Severidade

Media

### Passos para reproduzir

1. Enviar `GET /v1/products/UNKNOWN/suggestions`
2. Observar o status code e o corpo da resposta

### Resultado esperado

O endpoint deve retornar `404` com mensagem indicando que o produto nao foi encontrado.

### Resultado atual

O endpoint retorna `200` com lista vazia de sugestoes, mascarando erro funcional.

### Impacto

Clientes e consumidores internos nao conseguem distinguir entre produto valido sem sugestoes e produto inexistente.

## English

### Severity

Medium

### Steps to reproduce

1. Send `GET /v1/products/UNKNOWN/suggestions`
2. Observe the status code and response body

### Expected result

The endpoint should return `404` with a message indicating that the product was not found.

### Actual result

The endpoint returns `200` with an empty suggestion list, masking a functional error.

### Impact

Clients and internal consumers cannot distinguish between a valid product without suggestions and an unknown product.
