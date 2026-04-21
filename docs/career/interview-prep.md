# Interview Prep

## pt-BR

### Pergunta

Por que usar um backend fake neste projeto?

### Resposta

Para manter execucao deterministica, rapida e independente de ambiente externo. Isso melhora feedback local e confiabilidade do CI.

### Pergunta

Como voce decide o que automatizar primeiro?

### Resposta

Priorizo fluxo principal, regras de negocio estaveis e cenarios com alto custo manual recorrente. Neste projeto, busca e carrinho entraram antes de cobertura mais ampla.

### Pergunta

Como BDD, testes manuais e bugs se conectam aqui?

### Resposta

BDD define comportamento esperado, testes manuais validam esse comportamento em nivel funcional e bugs registram desvios observados. A automacao cobre a regressao mais valiosa.

## English

### Question

Why use a fake backend in this project?

### Answer

To keep execution deterministic, fast, and independent from external environments. That improves local feedback and CI reliability.

### Question

How do you decide what to automate first?

### Answer

I prioritize the main flow, stable business rules, and scenarios with high recurring manual cost. In this project, search and cart came before broader coverage.

### Question

How do BDD, manual tests, and bugs connect here?

### Answer

BDD defines expected behavior, manual tests validate that behavior at a functional level, and bugs record observed deviations. Automation covers the highest-value regression checks.
