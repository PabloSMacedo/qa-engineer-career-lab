# Flaky Test Example

## pt-BR

### Cenario

Um time assume que a primeira sugestao sempre sera `BF-2001` e escreve um assert fixo na posicao `0`.

### Por que isso e flaky?

Se a API passar a retornar sugestoes em ordem diferente, o comportamento ainda pode estar correto, mas o teste falha. O problema esta no teste, nao no produto.

### Como evitar

- valide presenca do item esperado, nao posicao arbitraria
- documente quando a ordem faz parte do contrato
- remova dependencias escondidas entre testes

### Self prompts

- Estou testando uma regra real ou um detalhe acidental?
- Este teste sobreviveria a uma mudanca legitima do produto?
- O que um senior QA mudaria aqui?

## English

### Scenario

A team assumes that the first suggestion will always be `BF-2001` and writes a fixed assertion on position `0`.

### Why is this flaky?

If the API starts returning suggestions in a different order, the behavior may still be correct, but the test fails. The problem is in the test, not in the product.

### How to avoid it

- validate presence of the expected item, not an arbitrary position
- document when order is part of the contract
- remove hidden dependencies between tests

### Self prompts

- Am I testing a real rule or an accidental detail?
- Would this test survive a legitimate product change?
- What would a senior QA change here?
