# User Stories

## pt-BR

### Buscar produto

Como cliente
Quero buscar uma peca por termo e categoria
Para encontrar rapidamente o item certo

Criterios de aceitacao:

- retornar resultados compativeis com o termo informado
- respeitar categoria quando enviada
- rejeitar requisicao sem `query`

### Ver sugestoes

Como cliente
Quero ver sugestoes relacionadas ao produto encontrado
Para descobrir itens complementares

Criterios de aceitacao:

- retornar lista de sugestoes para produto valido
- retornar `404` para produto inexistente

### Adicionar ao carrinho

Como cliente
Quero adicionar um produto valido ao carrinho
Para preparar minha compra

Criterios de aceitacao:

- aceitar apenas quantidade maior que zero
- bloquear item sem estoque
- calcular subtotal corretamente

## English

### Search product

As a customer
I want to search for a part by term and category
So that I can quickly find the right item

Acceptance criteria:

- return results compatible with the provided term
- respect category when it is sent
- reject requests without `query`

### View suggestions

As a customer
I want to see suggestions related to a found product
So that I can discover complementary items

Acceptance criteria:

- return a suggestion list for a valid product
- return `404` for an unknown product

### Add to cart

As a customer
I want to add a valid product to the cart
So that I can prepare my purchase

Acceptance criteria:

- accept only quantities greater than zero
- block out-of-stock items
- calculate subtotal correctly
