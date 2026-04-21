# QA Lifecycle Mapping

## pt-BR

| Artefato | Papel no ciclo |
| --- | --- |
| `02-junior/bdd/features/*.feature` | Define comportamento esperado |
| `02-junior/api-testing/docs/test-scenarios.md` | Traduz comportamento em validacao manual |
| `02-junior/api-automation-basics/tests/` | Automatiza verificacoes de maior valor imediato |
| `02-junior/bug-report/examples/` | Registra falhas observadas durante execucao |
| `02-junior/api-testing/reports/execution-summary.md` | Consolida resultado da rodada de testes |

### Relacionamento

- BDD orienta o que deve ser validado
- cenarios manuais confirmam comportamento e capturam defeitos
- bugs nascem da execucao dos cenarios
- relatorio resume o impacto da execucao
- automacao cobre o fluxo principal e as regras mais estaveis

## English

| Artifact | Role in the lifecycle |
| --- | --- |
| `02-junior/bdd/features/*.feature` | Defines expected behavior |
| `02-junior/api-testing/docs/test-scenarios.md` | Translates behavior into manual validation |
| `02-junior/api-automation-basics/tests/` | Automates the highest immediate-value checks |
| `02-junior/bug-report/examples/` | Records failures observed during execution |
| `02-junior/api-testing/reports/execution-summary.md` | Consolidates the test run outcome |

### Relationship

- BDD guides what should be validated
- manual scenarios confirm behavior and capture defects
- bugs originate from scenario execution
- the report summarizes execution impact
- automation covers the main flow and the most stable rules
