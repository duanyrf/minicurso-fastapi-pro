# Design: Tutoriais Interativos HTML — Minicurso ICEV

**Data:** 2026-04-17  
**Status:** Aprovado

---

## Objetivo

Gerar 8 arquivos HTML autocontidos seguindo o guia de estilos em `guides/tutorial-style-guide.md`, um por módulo de conteúdo presente em `pipeline/02-content/`. Os arquivos de saída devem ser salvos em `pipeline/07-tutorials/`.

---

## Escopo

- **Incluído:** hero, objetivos, seções de conteúdo teórico, blocos de código, callouts, tabelas, resumo, próxima aula, tarefa para casa.
- **Excluído:** quiz/exercícios (seção N-1 do guia), editor ao vivo (inapplicável — conteúdo Python/backend).

---

## Estrutura Padrão de Cada Tutorial

```
sec-0       Hero + Objetivos + introdução ao tema
sec-1…N-1   Seções de conteúdo teórico e prático
sec-N       Resumo + Próxima aula + Tarefa para casa
```

O botão "Anterior" da sec-0 fica `disabled`. O último botão "Próximo" vira "↺ Recomeçar" com `var(--purple)`.

---

## Mapa de Seções por Módulo

### M01 — Fundamentos de APIs Web Backend e REST (6 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + O que é uma API Web Backend |
| 1 | Métodos HTTP (tabela + PUT vs PATCH) |
| 2 | Códigos de Status HTTP (tabelas 2xx / 4xx / 5xx) |
| 3 | O Padrão REST (constraints: stateless, interface uniforme, recursos) |
| 4 | REST vs RESTful vs "REST na prática" |
| 5 | Resumo + Próxima aula (M02) + Tarefa |

### M02 — Ambiente de Desenvolvimento com UV e FastAPI (6 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que o UV |
| 1 | Instalando o UV + Criando um projeto (`uv init`, estrutura, comandos) |
| 2 | Adicionando FastAPI + Criando a aplicação básica |
| 3 | Executando com Uvicorn + Documentação interativa (Swagger, ReDoc, OpenAPI) |
| 4 | Testando os endpoints (Swagger UI, curl, httpx) |
| 5 | Resumo + Próxima aula (M03) + Tarefa |

### M03 — Validação de Dados com Pydantic e Status HTTP (8 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que validar dados de entrada |
| 1 | Modelos Pydantic com BaseModel (definição + uso no endpoint) |
| 2 | Validação avançada com Field (tabela de parâmetros) |
| 3 | Validadores personalizados (@field_validator, @model_validator) |
| 4 | Modelos de resposta com response_model |
| 5 | Controlando o código de status HTTP (status_code, Response injetado) |
| 6 | Erros estruturados: HTTPException e JSONResponse |
| 7 | Resumo + Próxima aula (M04) + Tarefa |

### M04 — Infraestrutura Local com Docker Compose (7 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que Docker para desenvolvimento |
| 1 | Conceitos básicos (image, container, volume, network, port mapping) |
| 2 | Criando o docker-compose.yml (YAML anotado por seção) |
| 3 | Comandos essenciais (up, ps, logs, down, exec) |
| 4 | Verificando a conectividade (psql via Docker, Python psycopg2 e redis) |
| 5 | Boas práticas (segredos, volumes, healthchecks) |
| 6 | Resumo + Próxima aula (M05) + Tarefa |

### M05 — Persistência de Dados com SQLModel e PostgreSQL (8 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que SQLModel |
| 1 | Definindo modelos SQLModel (table=True, fields, índices) |
| 2 | Separando schemas: Create, Update, Response |
| 3 | Configurando a conexão (database.py, engine, get_session, lifespan) |
| 4 | CRUD — Create e Read (criar, listar, buscar por ID) |
| 5 | CRUD — Update (PATCH com exclude_unset) e Delete |
| 6 | Filtrando com where (query dinâmica) + estrutura final do projeto |
| 7 | Resumo + Próxima aula (M06) + Tarefa |

### M06 — Paginação de Resultados (7 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que paginar |
| 1 | Paginação manual com OFFSET e LIMIT (conceito + implementação + limitações) |
| 2 | fastapi-pagination com Page (instalação, configuração, uso, customização) |
| 3 | Cursor-Based Pagination (conceito, vantagens, CursorPage, implementação manual) |
| 4 | Comparação das três abordagens (tabela) + quando escolher cada uma |
| 5 | Adicionando filtros com paginação |
| 6 | Resumo + Próxima aula (M07) + Tarefa |

### M07 — Cache de Dados com Redis (8 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + Por que cache |
| 1 | O que é Redis + instalação + configuração (cache.py, get_redis) |
| 2 | O padrão Cache-Aside (diagrama ASCII + fluxo descrito) |
| 3 | Implementando cache em endpoint de leitura (produto por ID) |
| 4 | Cacheando listas com parâmetros na chave |
| 5 | Invalidação de cache (delete e write-through) + scan_iter |
| 6 | TTL e trade-offs (tabela de TTLs + consistência vs performance) |
| 7 | Resumo + Próxima aula (M08) + Tarefa |

### M08 — Documentação com Scalar UI (6 seções)
| sec | Conteúdo |
|-----|----------|
| 0 | Hero + Objetivos + O problema com o Swagger padrão |
| 1 | Instalação + desabilitando Swagger + adicionando rota Scalar |
| 2 | Código completo do main.py com Scalar |
| 3 | Personalizando o Scalar (temas, favicon, js_url) |
| 4 | Comparação Swagger UI vs Scalar UI (tabela) + exemplos ricos na doc |
| 5 | Resumo + Encerramento do minicurso + Tarefa |

---

## Componentes Utilizados

Todos os tutoriais usam:
- `code-block` com tokens de sintaxe manuais (Python, YAML, Bash, TOML, JSON)
- `callout info / tip / warn / analogy` conforme contexto
- `prop-table` e `compare-table` com badges onde aplicável
- `best-practice` cards para boas práticas
- `summary-card` na seção final
- `pill-separator` antes de "Próxima aula"

---

## Arquivos de Saída

```
pipeline/07-tutorials/
├── M01-tutorial.html
├── M02-tutorial.html
├── M03-tutorial.html
├── M04-tutorial.html
├── M05-tutorial.html
├── M06-tutorial.html
├── M07-tutorial.html
└── M08-tutorial.html
```

---

## Checklist de Qualidade (por arquivo)

- `lang="pt-BR"` no `<html>`
- `charset="UTF-8"` como primeira meta
- Google Fonts importado corretamente
- Todas as variáveis CSS no `:root`
- sec-0 com hero + objetivos
- Última seção com resumo, próxima aula e tarefa
- Botões Anterior/Próximo corretos (primeiro desabilitado, último roxo "Recomeçar")
- Contador "N de TOTAL" correto em cada seção
- Sidebar com botão por seção
- IDs sequenciais: `sec-0`, `sec-1`…
- `goTo()` chamado corretamente
- Responsividade (media query ≤ 800px)
- Scrollbar personalizada
- Sem dependências externas além do Google Fonts
