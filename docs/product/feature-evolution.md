# Feature Evolution

## pt-BR

### Nova feature simulada

`Product recommendation`

O sistema passa a recomendar produtos com base no termo buscado e no comportamento de carrinho, nao apenas no `product_id`.

### Impacto no produto

- aumenta relevancia comercial
- cria dependencia maior de regras de priorizacao
- exige diferenciar sugestao estatica de recomendacao dinamica

### Impacto nos testes

- novos cenarios de recomendacao vazia
- validacao de ranking e criterios de ordenacao
- maior risco de testes flaky se ordem nao fizer parte do contrato
- necessidade de separar testes deterministicos de testes baseados em heuristica

### Self prompts

- Esta feature gera valor real ou apenas complexidade?
- Como o comportamento deveria ser explicado para negocio e engenharia?
- O que um senior QA cobraria antes de automatizar isso?

## English

### Simulated new feature

`Product recommendation`

The system starts recommending products based on search term and cart behavior, not only by `product_id`.

### Product impact

- increases commercial relevance
- creates stronger dependency on prioritization rules
- requires a clear split between static suggestion and dynamic recommendation

### Test impact

- new empty recommendation scenarios
- ranking and ordering criteria validation
- higher flaky-test risk if order is not part of the contract
- need to separate deterministic tests from heuristic-based tests

### Self prompts

- Does this feature create real value or only complexity?
- How should this behavior be explained to business and engineering?
- What would a senior QA demand before automating this?
