# Test Architecture

## pt-BR

### Objetivo

Manter a automacao pequena, legivel e pronta para crescer sem virar um conjunto de testes acoplados.

### Estrutura adotada

- `tests/`: cenarios por comportamento
- `utils/client.py`: cliente reutilizavel para chamadas da API
- `utils/fake_api.py`: backend deterministico para execucao local e em CI
- `utils/schemas.py`: validacoes basicas de contrato
- `data/`: payloads reutilizaveis e previsiveis

### Decisoes de arquitetura

- o cliente abstrai a chamada para evitar repeticao nos testes
- o backend fake reduz dependencia externa e deixa o pipeline estavel
- a validacao de schema fica simples de proposito para preservar clareza
- os testes continuam orientados a comportamento, nao a detalhes internos

### Limites atuais

- nao ha validacao formal com JSON Schema
- nao ha separacao por camadas mais profundas porque o escopo ainda nao pede isso
- o fake backend nao simula latencia, concorrencia ou persistencia real

### Self prompts

- O desenho atual suporta mais endpoints sem perder legibilidade?
- O cliente esta ajudando ou escondendo comportamento importante?
- O que um senior QA faria aqui para crescer com seguranca?
- Este teste tem impacto de negocio claro?
- Isto e sustentavel em escala?

## English

### Objective

Keep the automation small, readable, and ready to grow without turning into a set of tightly coupled tests.

### Adopted structure

- `tests/`: scenarios grouped by behavior
- `utils/client.py`: reusable client for API calls
- `utils/fake_api.py`: deterministic backend for local and CI execution
- `utils/schemas.py`: baseline contract validations
- `data/`: reusable and predictable payloads

### Architecture decisions

- the client abstracts calls to avoid repetition in tests
- the fake backend removes external dependency and keeps the pipeline stable
- schema validation stays intentionally simple to preserve clarity
- tests remain behavior-oriented, not implementation-oriented

### Current limits

- there is no formal JSON Schema validation yet
- there is no deeper layer split because the current scope does not need it
- the fake backend does not simulate latency, concurrency, or real persistence

### Self prompts

- Does the current design support more endpoints without losing readability?
- Is the client helping or hiding important behavior?
- What would a senior QA do here to grow safely?
- Does this test have clear business impact?
- Is this maintainable at scale?
