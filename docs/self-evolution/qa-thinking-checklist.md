# QA Thinking Checklist

## pt-BR

Passe por esta lista antes de considerar qualquer entrega como boa o suficiente.

### Cobertura

- testei fluxo principal?
- testei edge cases?
- considerei cenarios negativos?
- validei dados invalidos, ausentes e inconsistentes?

### Qualidade do teste

- estou testando comportamento ou implementacao?
- este teste detecta uma falha real ou apenas executa codigo?
- o assert prova algo importante?
- existe duplicacao desnecessaria?

### Risco

- o que pode quebrar em producao?
- que regra de negocio esta mais fragil?
- qual falha teria maior impacto para usuario ou negocio?
- existe algum erro silencioso?

### Suposicoes

- que suposicoes estou fazendo?
- elas estao documentadas?
- o sistema realmente garante isso ou eu apenas espero que sim?

### Manutenibilidade

- outra pessoa entenderia este teste rapidamente?
- nomes, dados e estruturas estao claros?
- eu conseguiria explicar por que este teste existe?

### Self prompts

- Este teste e realmente valioso?
- O que nao estou vendo porque o fluxo feliz esta funcionando?
- Estou cobrindo risco ou apenas preenchendo espaco?
- Isso escalaria com mais endpoints e regras?
- O que um senior QA faria aqui?
- Qual e o impacto de negocio deste teste?
- Isto e sustentavel em escala?

## English

Walk through this list before you decide any delivery is good enough.

### Coverage

- did I test the main flow?
- did I test edge cases?
- did I consider negative scenarios?
- did I validate invalid, missing, and inconsistent data?

### Test quality

- am I testing behavior or implementation?
- does this test detect a real failure or only execute code?
- does the assertion prove something important?
- is there unnecessary duplication?

### Risk

- what could break in production?
- which business rule is most fragile?
- which failure would have the highest user or business impact?
- is there any silent failure?

### Assumptions

- what assumptions am I making?
- are they documented?
- does the system really guarantee them or do I just expect that it does?

### Maintainability

- would someone else understand this test quickly?
- are names, data, and structures clear?
- could I explain why this test exists?

### Self prompts

- Is this test actually valuable?
- What am I not seeing because the happy path works?
- Am I covering risk or just filling space?
- Would this scale with more endpoints and rules?
- What would a senior QA do here?
- What is the business impact of this test?
- Is this maintainable at scale?
