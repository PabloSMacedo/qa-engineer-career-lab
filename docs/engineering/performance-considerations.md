# Performance Considerations

## pt-BR

Mesmo em um projeto pequeno, performance importa como disciplina de engenharia. O objetivo nao e otimizar cedo demais, e evitar desperdicio estrutural.

### Focos atuais

- reduzir duplicacao de setup
- reaproveitar payloads com criterio
- manter o fake backend rapido e deterministico
- evitar asserts excessivos que nao aumentam sinal

### Sinais de alerta

- testes lentos por repeticao de preparacao
- fixtures grandes demais para cenarios simples
- dados desnecessarios em cada caso

### Proximo nivel

- medir tempo medio da suite
- separar smoke e regressao
- considerar paralelizacao so depois de simplificar

### Self prompts

- Estou usando tempo de execucao como desculpa para pouca cobertura?
- Este custo cresce bem com mais cenarios?
- Qual e o impacto de negocio de uma suite lenta?

## English

Even in a small project, performance matters as an engineering discipline. The goal is not early optimization; it is avoiding structural waste.

### Current focus

- reduce setup duplication
- reuse payloads with intent
- keep the fake backend fast and deterministic
- avoid excessive assertions that do not add signal

### Warning signs

- slow tests caused by repeated setup
- fixtures too large for simple scenarios
- unnecessary data in each case

### Next level

- measure average suite time
- split smoke and regression
- consider parallelization only after simplification

### Self prompts

- Am I using execution time as an excuse for weak coverage?
- Does this cost scale well with more scenarios?
- What is the business impact of a slow suite?
