# Automation Best Practices

## pt-BR

- prefira testes pequenos com intencao clara
- cubra regras de negocio antes de ampliar volume de asserts
- use parametrizacao quando a regra e a mesma e apenas a entrada muda
- mantenha dados de teste previsiveis
- valide contrato basico de resposta, nao apenas status code
- isole exemplos flaky como material de aprendizado, nao como parte da regressao principal

### Exemplo de teste flaky

Um teste se torna flaky quando o resultado muda sem alteracao real de comportamento. Exemplo comum:

- depender de ordem nao garantida dos itens retornados
- compartilhar estado entre testes
- usar espera por tempo fixo para comportamento assincrono

Neste repositorio, o exemplo foi documentado em vez de executado na suite principal porque um portfolio profissional deve ensinar o problema sem normalizar instabilidade no pipeline.

### Consideracoes de performance

- o conjunto atual e pequeno, mas o custo cresce com payloads redundantes e fixtures pesadas
- parametrizacao ajuda cobertura sem multiplicar setup
- o primeiro alvo de performance deve ser reduzir duplicacao antes de paralelizar

### Self prompts

- Estou adicionando cobertura ou apenas volume?
- O teste falharia pelo motivo certo?
- O impacto de negocio desta verificacao e claro?
- O que um senior QA simplificaria aqui?
- Isto continua sustentavel com 50 testes a mais?

## English

- prefer small tests with clear intent
- cover business rules before expanding assertion volume
- use parametrization when the rule is the same and only the input changes
- keep test data predictable
- validate the basic response contract, not only the status code
- isolate flaky examples as learning material, not as part of the main regression suite

### Flaky test example

A test becomes flaky when the result changes without a real behavior change. Common examples:

- relying on item order that is not guaranteed
- sharing state between tests
- using fixed sleep timing for asynchronous behavior

In this repository, the example is documented rather than executed in the main suite because a professional portfolio should teach the problem without normalizing instability in the pipeline.

### Performance considerations

- the current suite is small, but cost grows with redundant payloads and heavy fixtures
- parametrization increases coverage without multiplying setup
- the first performance target should be reducing duplication before parallelizing

### Self prompts

- Am I adding coverage or only volume?
- Would the test fail for the right reason?
- Is the business impact of this check clear?
- What would a senior QA simplify here?
- Is this still maintainable with 50 more tests?
