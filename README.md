# QA Engineer Career Lab

## pt-BR

Repositorio de portfolio de QA Engineering estruturado como um ecossistema de qualidade real, usando um unico sistema sob teste em todos os modulos.

### Sistema sob teste

O sistema reutilizado neste repositorio e a `AutoParts Assistant API`, uma API ficticia para um chatbot de pecas automotivas. Ela apoia uma jornada simples, mas realista:

- buscar produto por termo
- visualizar sugestoes relacionadas
- adicionar item ao carrinho

### Objetivo do repositorio

Demonstrar capacidade pratica em:

- testes manuais de API
- design de testes com BDD
- escrita de bugs
- relatorios de execucao
- automacao de API com `pytest`
- CI/CD com GitHub Actions
- tomada de decisao de engenharia

### Endpoints principais

| Metodo | Endpoint | Objetivo |
| --- | --- | --- |
| `POST` | `/v1/products/search` | Buscar pecas por termo e categoria |
| `GET` | `/v1/products/{product_id}/suggestions` | Listar produtos relacionados |
| `POST` | `/v1/cart/items` | Adicionar item ao carrinho |

### Fluxo principal

1. O usuario busca por uma peca.
2. O sistema retorna produtos e metadados.
3. O usuario consulta sugestoes relacionadas.
4. O usuario adiciona um item valido ao carrinho.

### Estrutura

- `01-foundations`: contexto base, sistema sob teste e decisoes
- `02-junior`: modulos praticos integrados ao mesmo fluxo funcional
- `docs/decisions`: racional tecnico
- `docs/integration`: rastreabilidade entre cenarios, testes, bugs e relatorios
- `docs/engineering`: profundidade tecnica da automacao e arquitetura
- `docs/product`: contexto de backlog, historias e evolucao de features
- `docs/career`: materiais para apresentacao profissional e entrevistas
- `docs/self-evolution`: reflexao guiada, trilha de estudo e prompts de decisao

### Self Evolution System

Este e um portfolio vivo. A estrutura inicial do repositorio foi gerada com apoio de IA para acelerar o setup, mas a evolucao de conteudo, qualidade e profundidade de engenharia e manual e intencional.

O sistema de autoevolucao existe para evitar progresso superficial. Ele adiciona revisoes recorrentes, checklists de pensamento QA, guia de refatoracao, direcao adaptativa de estudo e um diario de decisoes para que cada mudanca gere criterio, e nao apenas volume.

### Camadas de evolucao

- Engineering Layer: fortalece a automacao, a arquitetura de testes e a qualidade tecnica
- Product Layer: conecta testes e decisoes ao valor de produto e prioridades reais
- Career Layer: transforma o repositorio em narrativa profissional para mercado

Essas camadas se conectam porque a automacao valida comportamento, o contexto de produto explica por que esse comportamento importa e a camada de carreira traduz tudo isso em comunicacao profissional.

## English

QA Engineering portfolio repository structured as a realistic quality ecosystem, using one shared system under test across all modules.

### System under test

The shared system in this repository is `AutoParts Assistant API`, a fictional automotive parts chatbot API. It supports a simple but realistic customer journey:

- search product by term
- view related suggestions
- add item to cart

### Repository objective

Demonstrate practical capability in:

- manual API testing
- test design with BDD
- bug reporting
- execution reporting
- API automation with `pytest`
- CI/CD with GitHub Actions
- engineering decision-making

### Core endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/v1/products/search` | Search parts by term and category |
| `GET` | `/v1/products/{product_id}/suggestions` | List related products |
| `POST` | `/v1/cart/items` | Add an item to the cart |

### Main flow

1. The user searches for a part.
2. The system returns products and metadata.
3. The user checks related suggestions.
4. The user adds a valid item to the cart.

### Structure

- `01-foundations`: baseline context, system under test, and decisions
- `02-junior`: hands-on modules connected to the same business flow
- `docs/decisions`: technical rationale
- `docs/integration`: traceability between scenarios, tests, bugs, and reports
- `docs/engineering`: automation depth and test architecture
- `docs/product`: backlog, stories, and feature evolution context
- `docs/career`: interview and portfolio presentation assets
- `docs/self-evolution`: guided reflection, learning path, and decision prompts

### Self Evolution System

This is a living portfolio. The initial repository structure was AI-generated to accelerate setup, but the evolution of the content, quality, and engineering depth is manual and intentional.

The self-evolution system exists to keep the repository honest. It adds recurring review prompts, QA thinking checklists, refactoring guidance, adaptive study direction, and an engineering decision journal so each change leads to stronger judgment instead of only more files.

### Evolution Layers

- Engineering Layer: strengthens automation, test architecture, and technical quality
- Product Layer: connects testing decisions to product value and real priorities
- Career Layer: turns the repository into a professional narrative for the market

These layers connect because automation validates behavior, product context explains why that behavior matters, and the career layer translates the whole system into professional communication.
