# Execution Summary

## pt-BR

### Rodada

- modulo: `02-junior/api-testing`
- sistema: `AutoParts Assistant API`
- data de referencia: `2026-04-20`

### Resultado

- total de testes: `8`
- aprovados: `6`
- falhados: `2`
- defeitos registrados: `2`

### Defeitos vinculados

- `BUG-001`: sugestoes retornam `200` com lista vazia para produto inexistente
- `BUG-002`: carrinho aceita item sem estoque

### Observacoes

- fluxo principal de busca funciona para termos validos
- validacoes de quantidade e obrigatoriedade de `query` estao corretas
- comportamento de erro ainda nao esta consistente em sugestoes e estoque

## English

### Test run

- module: `02-junior/api-testing`
- system: `AutoParts Assistant API`
- reference date: `2026-04-20`

### Result

- total tests: `8`
- passed: `6`
- failed: `2`
- logged defects: `2`

### Linked defects

- `BUG-001`: suggestions return `200` with an empty list for an unknown product
- `BUG-002`: cart accepts an out-of-stock item

### Notes

- the main search flow works for valid terms
- quantity and required `query` validations are correct
- error behavior is still inconsistent for suggestions and stock handling
