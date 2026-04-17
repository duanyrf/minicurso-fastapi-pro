# M08 — Rubricas de Avaliação: Documentação Interativa com Scalar UI

**Módulo:** M08 — Documentação Interativa com Scalar UI (Conteúdo Extra)  
**Objetivos avaliados:** M08-LO01, M08-LO02, M08-LO03

**Observação:** Este módulo é conteúdo extra. A avaliação é formativa (participação e compreensão), não somativa. Não há penalidade por não completar os exercícios deste módulo.

---

## Rubrica 1 — Exercício 1: Substituindo o Swagger UI (M08-LO01)

**Tipo:** Prático com perguntas  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| `scalar-fastapi` instalado e rota `/docs` configurada corretamente | 5 |
| `docs_url=None` e `redoc_url=None` na instância FastAPI | 2 |
| Pergunta a — descreve diferenças visuais de forma coerente | 4 |
| Pergunta b — confirma que `/redoc` retorna 404 | 2 |
| Pergunta c — confirma que `/openapi.json` funciona e explica por quê | 2 |

---

## Rubrica 2 — Exercício 2: Personalizando Temas (M08-LO02)

**Tipo:** Exploração guiada  
**Pontuação máxima:** 10 pontos

| Critério | Pontos |
|---|---|
| Testa ao menos 3 temas diferentes | 3 |
| Descreve o tema escolhido e justifica a preferência | 3 |
| Observa e descreve o comportamento de detecção automática de modo escuro | 4 |

**Observação:** Esta é uma atividade subjetiva — não há resposta "errada" para o tema preferido. Avalie a qualidade do argumento, não a escolha em si.

---

## Rubrica 3 — Exercício 3: Enriquecendo a Documentação (M08-LO02)

**Tipo:** Prático  
**Pontuação máxima:** 15 pontos

| Critério | Pontos |
|---|---|
| `openapi_tags` configurado com pelo menos 2 tags com descrição | 4 |
| Pelo menos um endpoint com `tags`, `summary` e `responses` adicionados | 4 |
| Pergunta a — descreve a organização por tags no Scalar UI | 3 |
| Pergunta b — confirma que `examples` aparecem na documentação | 2 |
| Pergunta c — confirma que docstrings aparecem na documentação | 2 |

---

## Rubrica 4 — Exercício 4: Comparação Crítica (M08-LO03)

**Tipo:** Dissertativo  
**Pontuação máxima:** 20 pontos

| Pergunta | Critério de pontuação máxima | Pontos |
|---|---|---|
| a (API pública) | Escolhe Scalar E justifica com estética profissional + experiência do desenvolvedor externo | 7 |
| b (Swagger pragmático) | Identifica MVP/prototipagem/zero-config como cenário adequado | 6 |
| c (schema único OpenAPI) | Explica que a documentação é escrita uma vez no código e lida por qualquer ferramenta OpenAPI | 7 |

**Critério de excelência para pergunta c:** Aluno que menciona "vendor lock-in" ou "portabilidade da documentação" demonstra visão de arquitetura além do esperado.

---

## Pontuação Total do Módulo M08 (Conteúdo Extra)

| Exercício | Pontos máximos |
|---|---|
| Exercício 1 | 15 |
| Exercício 2 | 10 |
| Exercício 3 | 15 |
| Exercício 4 | 20 |
| **Total** | **60** |

**Escala de conceitos:**
- 54–60 pontos (89–100%): Excelente
- 42–53 pontos (70–88%): Satisfatório
- 30–41 pontos (50–69%): Participação adequada para conteúdo extra
- Abaixo de 30: Participação mínima (sem impacto na nota final)

**Nota importante:** A participação neste módulo é valorizada como indicativo de interesse e iniciativa, mas não deve ser fator de reprovação.
