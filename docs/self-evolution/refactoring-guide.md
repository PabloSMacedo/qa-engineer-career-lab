# Refactoring Guide

## pt-BR

Refatore para aumentar clareza e confiabilidade. Nao refatore so para deixar o codigo com cara de sofisticado.

### Quando devo refatorar?

- quando o teste esta dificil de ler
- quando ha duplicacao repetitiva
- quando adicionar um novo cenario ficou caro demais
- quando a intencao do teste nao aparece rapido

### Sinais de codigo de teste ruim

- nomes genericos como `test_1` ou `data1`
- muitos detalhes irrelevantes dentro do teste
- asserts fracos ou excessivos
- fixtures que escondem mais do que ajudam
- dados espalhados sem padrao

### Como simplificar a logica de teste

- remova passos que nao sustentam a validacao
- use dados minimos para provar a regra
- aproxime payload, acao e assert
- extraia apenas o que realmente se repete

### Como melhorar a legibilidade

- use nomes que expliquem regra e resultado
- deixe claro o contexto antes da acao
- prefira poucos asserts fortes a muitos asserts decorativos
- mantenha o teste pequeno o suficiente para ser lido sem pausa

### Quando NAO refatorar

- quando o teste esta feio, mas correto, e voce ainda nao entende a regra
- quando a mudanca e puramente estetica
- quando ha risco de esconder a intencao real
- quando o ganho e menor que o risco de alterar comportamento

### Self prompts

- Estou melhorando clareza ou apenas movendo codigo?
- Esta refatoracao reduz risco futuro?
- O que um engenheiro senior simplificaria aqui?
- Se eu revisar isso em 3 meses, vou me agradecer ou me culpar?
- O que um senior QA faria aqui?
- Qual e o impacto de negocio desta refatoracao?
- Isto e sustentavel em escala?

## English

Refactor to increase clarity and reliability. Do not refactor just to make the code look sophisticated.

### When should I refactor?

- when the test is hard to read
- when there is repetitive duplication
- when adding a new scenario has become too expensive
- when the test intent does not appear quickly

### Signs of bad test code

- generic names like `test_1` or `data1`
- too many irrelevant details inside the test
- weak or excessive assertions
- fixtures that hide more than they help
- scattered data with no pattern

### How to simplify test logic

- remove steps that do not support the validation
- use the minimum data needed to prove the rule
- keep payload, action, and assertion close together
- extract only what truly repeats

### How to improve readability

- use names that explain the rule and outcome
- make the context clear before the action
- prefer a few strong assertions over many decorative ones
- keep the test small enough to read without friction

### When NOT to refactor

- when the test is ugly but correct and you still do not understand the rule
- when the change is purely aesthetic
- when there is a risk of hiding the real intent
- when the gain is smaller than the risk of altering behavior

### Self prompts

- Am I improving clarity or just moving code around?
- Does this refactor reduce future risk?
- What would a senior engineer simplify here?
- If I review this in 3 months, will I thank myself or blame myself?
- What would a senior QA do here?
- What is the business impact of this refactor?
- Is this maintainable at scale?
