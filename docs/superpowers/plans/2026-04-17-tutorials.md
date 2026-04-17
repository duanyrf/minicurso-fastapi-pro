# Tutoriais Interativos HTML — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Generate 8 self-contained HTML tutorial files (one per module) following the prescriptive style guide at `guides/tutorial-style-guide.md`, saving them to `pipeline/07-tutorials/`.

**Architecture:** Each HTML file is a single-file interactive tutorial with dark-theme layout, fixed sidebar navigation, section-by-section progression (no page scroll between sections), and a JavaScript progress tracker. No external dependencies except Google Fonts. No quiz sections. No live demo sections (content is Python/backend, not renderable in browser).

**Tech Stack:** Vanilla HTML5 + CSS custom properties + vanilla JavaScript. Google Fonts (DM Sans, Fraunces, DM Mono). All styling and JS inline in the file.

---

## Global References (read before every task)

- Style guide: `guides/tutorial-style-guide.md` — authoritative for ALL CSS, HTML structure, and JS
- Content source: `pipeline/02-content/M0N-content.md` — authoritative for ALL text, code, tables
- Output directory: `pipeline/07-tutorials/`
- Design spec: `docs/superpowers/specs/2026-04-17-tutorials-design.md`

## Quality Checklist (run after every task)

After creating each HTML file, verify:
- [ ] `lang="pt-BR"` on `<html>`
- [ ] `charset="UTF-8"` as first `<meta>`
- [ ] Google Fonts `<link>` present before `<style>`
- [ ] All CSS custom properties declared in `:root` (copy exactly from style guide §3)
- [ ] `sec-0` has `.hero` + `.objectives` + content
- [ ] Last section has `.summary-card` + `.pill-separator` + `callout info` (próxima aula) + `callout tip` (tarefa)
- [ ] First section: "Anterior" button has `disabled` attribute
- [ ] Last section: "Próximo" replaced with `↺ Recomeçar` styled `background:var(--purple);border-color:var(--purple)`
- [ ] Every `<div class="nav-buttons">` has correct `step-pill` counter ("N de TOTAL")
- [ ] Sidebar has one `<button class="nav-item">` per section, matching section titles
- [ ] Section IDs are `sec-0`, `sec-1`, … `sec-N` (sequential, no gaps)
- [ ] Every `goTo()` call references a valid section index
- [ ] Navigation JS block present (from style guide §10)
- [ ] `copyCode()` function present (style guide §9.3)
- [ ] Responsive media query present (style guide §11)
- [ ] Custom scrollbar present (style guide §12)
- [ ] Zero external dependencies other than Google Fonts

---

## File Structure

```
pipeline/07-tutorials/        ← create this directory
├── M01-tutorial.html         ← Task 1
├── M02-tutorial.html         ← Task 2
├── M03-tutorial.html         ← Task 3
├── M04-tutorial.html         ← Task 4
├── M05-tutorial.html         ← Task 5
├── M06-tutorial.html         ← Task 6
├── M07-tutorial.html         ← Task 7
└── M08-tutorial.html         ← Task 8
```

---

## Task 0: Create Output Directory

**Files:**
- Create: `pipeline/07-tutorials/` (directory)

- [ ] **Step 1: Create the directory**

```bash
mkdir pipeline/07-tutorials
```

- [ ] **Step 2: Commit**

```bash
git add pipeline/07-tutorials
git commit -m "chore: create pipeline/07-tutorials output directory"
```

---

## Task 1: M01 — Fundamentos de APIs Web Backend e REST

**Source:** `pipeline/02-content/M01-content.md`  
**Output:** `pipeline/07-tutorials/M01-tutorial.html`  
**Sections:** 6 total (sec-0 through sec-5)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "O que é uma API Web Backend?" |
| 1 | Métodos HTTP | §2 completo (tabela de métodos + PUT vs PATCH) |
| 2 | Códigos de Status | §3 completo (tabelas 2xx / 4xx / 5xx + callout dica) |
| 3 | O Padrão REST | §4 completo (constraints: stateless, interface uniforme, recursos, demais) |
| 4 | REST na Prática | §5 "REST vs RESTful vs REST na prática" |
| 5 | Resumo | summary-card com 5 itens do §Resumo + pill-separator + próxima aula M02 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 1 · 15 minutos</div>
<h1>Fundamentos de <em>APIs REST</em></h1>
<p class="subtitle">Entenda o contrato que conecta front-end e backend: métodos HTTP, status codes e o estilo arquitetural REST.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>Nenhum</span></div>
  <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
</div>
```

### Objectives (sec-0, after hero)

```html
<div class="objectives">
  <h3>Objetivos desta aula</h3>
  <ul class="obj-list">
    <li class="obj-item"><span class="obj-check done">✓</span> Entender o que é uma API Web Backend e sua função na arquitetura de sistemas</li>
    <li class="obj-item"><span class="obj-check done">✓</span> Conhecer os métodos HTTP e sua semântica em APIs REST</li>
    <li class="obj-item"><span class="obj-check done">✓</span> Interpretar os códigos de status HTTP (2xx, 4xx, 5xx)</li>
    <li class="obj-item"><span class="obj-check done">✓</span> Compreender as constraints do padrão REST</li>
  </ul>
</div>
```

### Key code block (sec-3 — URLs RESTful)

```html
<div class="code-block">
  <div class="code-header">
    <span class="code-lang">REST</span>
    <button class="copy-btn" onclick="copyCode(this)">Copiar</button>
  </div>
  <pre><span class="tok-kw">GET</span>    /produtos          → lista todos os produtos
<span class="tok-kw">POST</span>   /produtos          → cria um novo produto
<span class="tok-kw">GET</span>    /produtos/<span class="tok-num">42</span>       → retorna o produto com id 42
<span class="tok-kw">PUT</span>    /produtos/<span class="tok-num">42</span>       → substitui o produto 42
<span class="tok-kw">PATCH</span>  /produtos/<span class="tok-num">42</span>       → atualiza parcialmente o produto 42
<span class="tok-kw">DELETE</span> /produtos/<span class="tok-num">42</span>       → remove o produto 42</pre>
</div>
```

### Próxima aula (sec-5)

```html
<div class="callout info">
  <div class="callout-title">Aula 2 — Ambiente de Desenvolvimento com UV e FastAPI</div>
  Configure seu ambiente Python moderno com UV e crie sua primeira aplicação FastAPI em minutos.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Acesse a documentação do MDN sobre métodos HTTP e leia as descrições de pelo menos 3 métodos que não foram abordados nesta aula (ex.: HEAD, OPTIONS, CONNECT).
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M01-tutorial.html`** following the template from style guide §16, using section map above. Apply ALL CSS from style guide §§3–12. Include navigation JS (§10) and copyCode() (§9.3). Use `compare-table` and `prop-table` for HTTP method and status code tables. Apply `tok-kw`, `tok-num`, `tok-str`, `tok-tag`, `tok-attr` tokens in all code blocks.

- [ ] **Step 2: Run quality checklist** (all items in the Global Quality Checklist above)

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M01-tutorial.html
git commit -m "feat: add M01 tutorial — Fundamentos de APIs REST"
```

---

## Task 2: M02 — Ambiente de Desenvolvimento com UV e FastAPI

**Source:** `pipeline/02-content/M02-content.md`  
**Output:** `pipeline/07-tutorials/M02-tutorial.html`  
**Sections:** 6 total (sec-0 through sec-5)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que o UV?" |
| 1 | Instalando o UV | §2 Instalando + §3 Criando projeto (comandos, estrutura de pastas, tabela de comandos UV) |
| 2 | Criando a Aplicação | §4 Adicionando FastAPI + §5 Criando a aplicação básica (código comentado) |
| 3 | Executando e Docs | §6 Executando + §7 Documentação interativa (Swagger, ReDoc, OpenAPI) |
| 4 | Testando Endpoints | §8 Testando (Swagger UI, curl, httpx) |
| 5 | Resumo | summary-card com 5 itens + pill-separator + próxima aula M03 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 2 · 15 minutos</div>
<h1>Ambiente com <em>UV e FastAPI</em></h1>
<p class="subtitle">Configure um ambiente Python moderno e crie sua primeira API em execução com hot-reload e documentação automática.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M01 — Fundamentos REST</span></div>
  <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Instalar o UV e criar um projeto Python estruturado</li>
<li class="obj-item"><span class="obj-check done">✓</span> Adicionar FastAPI e Uvicorn como dependências com UV</li>
<li class="obj-item"><span class="obj-check done">✓</span> Criar uma aplicação FastAPI básica com endpoints GET</li>
<li class="obj-item"><span class="obj-check done">✓</span> Acessar a documentação interativa gerada automaticamente</li>
```

### Key code blocks

**Estrutura de pastas (sec-1):**
```html
<div class="code-block">
  <div class="code-header"><span class="code-lang">Estrutura de pastas</span><button class="copy-btn" onclick="copyCode(this)">Copiar</button></div>
  <pre>minha-api/
├── .venv/              <span class="tok-com">← virtualenv criado automaticamente</span>
├── pyproject.toml      <span class="tok-com">← configuração do projeto e dependências</span>
├── README.md
└── main.py             <span class="tok-com">← ponto de entrada padrão</span></pre>
</div>
```

**pyproject.toml (sec-2):**
```html
<div class="code-block">
  <div class="code-header"><span class="code-lang">TOML</span><button class="copy-btn" onclick="copyCode(this)">Copiar</button></div>
  <pre>[<span class="tok-sel">project</span>]
<span class="tok-prop">name</span> = <span class="tok-str">"minha-api"</span>
<span class="tok-prop">version</span> = <span class="tok-str">"0.1.0"</span>
<span class="tok-prop">requires-python</span> = <span class="tok-str">">=3.12"</span>
<span class="tok-prop">dependencies</span> = [
    <span class="tok-str">"fastapi>=0.115.0"</span>,
    <span class="tok-str">"uvicorn>=0.32.0"</span>,
]</pre>
</div>
```

### Próxima aula (sec-5)

```html
<div class="callout info">
  <div class="callout-title">Aula 3 — Validação de Dados com Pydantic</div>
  Aprenda a validar dados de entrada com BaseModel e Field, e a controlar os códigos de status HTTP das respostas.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Crie um terceiro endpoint <code>GET /sobre</code> que retorna um dicionário com informações sobre a sua API (nome, versão, autor). Execute a aplicação e verifique se o endpoint aparece no Swagger UI.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M02-tutorial.html`** following section map. Use `prop-table` for the UV commands table (§3 of content). Use `code-block` with TOML, Python, Bash, and "Estrutura de pastas" lang labels. Apply `tok-kw`, `tok-prop`, `tok-str`, `tok-com`, `tok-attr` tokens. Include `best-practice` card for the `--reload` warning (development only).

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M02-tutorial.html
git commit -m "feat: add M02 tutorial — Ambiente com UV e FastAPI"
```

---

## Task 3: M03 — Validação de Dados com Pydantic e Status HTTP

**Source:** `pipeline/02-content/M03-content.md`  
**Output:** `pipeline/07-tutorials/M03-tutorial.html`  
**Sections:** 8 total (sec-0 through sec-7)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que validar dados?" |
| 1 | BaseModel | §2 completo (definição + uso no endpoint + exemplo de erro 422) |
| 2 | Field e Restrições | §3 completo (Field com min_length, gt, ge, pattern + tabela de parâmetros) |
| 3 | Validadores Custom | §4 completo (@field_validator + @model_validator com exemplos completos) |
| 4 | response_model | §5 completo (UsuarioCreate vs UsuarioResponse, filtro de senha) |
| 5 | Controlando Status | §6 completo (status_code no decorator + Response injetado com exemplo dinâmico) |
| 6 | HTTPException | §7 completo (HTTPException + JSONResponse + callout "quando usar cada um") |
| 7 | Resumo | summary-card com 7 itens + próxima aula M04 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 3 · 30 minutos</div>
<h1>Validação com <em>Pydantic</em></h1>
<p class="subtitle">Declare a estrutura dos seus dados uma vez e o FastAPI valida, serializa e documenta tudo automaticamente.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M02 — UV e FastAPI</span></div>
  <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Definir modelos de validação com BaseModel do Pydantic</li>
<li class="obj-item"><span class="obj-check done">✓</span> Aplicar restrições avançadas com Field (tamanho, faixa numérica, regex)</li>
<li class="obj-item"><span class="obj-check done">✓</span> Criar validadores customizados com @field_validator e @model_validator</li>
<li class="obj-item"><span class="obj-check done">✓</span> Filtrar a saída dos endpoints com response_model</li>
<li class="obj-item"><span class="obj-check done">✓</span> Retornar códigos de status HTTP corretos e erros estruturados</li>
```

### Key component: "quando usar cada um" callout (sec-6)

```html
<div class="callout tip">
  <div class="callout-title">Quando usar cada abordagem</div>
  Use <code>HTTPException</code> para erros simples — é o mais comum no dia a dia.
  Use <code>JSONResponse</code> quando precisar de uma estrutura de erro customizada.
  Use <code>Response</code> injetado quando precisar variar o status de <strong>respostas de sucesso</strong>.
</div>
```

### Próxima aula (sec-7)

```html
<div class="callout info">
  <div class="callout-title">Aula 4 — Infraestrutura Local com Docker Compose</div>
  Suba PostgreSQL e Redis localmente com um único comando, sem instalar nada diretamente na sua máquina.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Crie um modelo <code>PedidoCreate</code> com campos: <code>cliente</code> (str, min 3 chars), <code>valor_total</code> (float, gt 0), <code>itens</code> (int, ge 1). Adicione um <code>@field_validator</code> que rejeita pedidos com <code>cliente</code> contendo números.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M03-tutorial.html`** following section map. Use `prop-table` for the Field parameters table. Show the 422 error JSON response in a code block (JSON lang label). Include `callout warn` for the `exclude_unset` note from the content. Use `tok-kw` for Python keywords (`from`, `import`, `class`, `def`, `return`, `if`, `raise`), `tok-str` for strings, `tok-com` for comments.

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M03-tutorial.html
git commit -m "feat: add M03 tutorial — Validação com Pydantic e Status HTTP"
```

---

## Task 4: M04 — Infraestrutura Local com Docker Compose

**Source:** `pipeline/02-content/M04-content.md`  
**Output:** `pipeline/07-tutorials/M04-tutorial.html`  
**Sections:** 7 total (sec-0 through sec-6)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que Docker?" (lista de problemas resolvidos) |
| 1 | Conceitos Docker | §2 completo (image, container, volume, network, port mapping — lista de definições) |
| 2 | docker-compose.yml | §3 completo (YAML completo + explicação de cada seção: services, image, container_name, environment, ports, volumes, healthcheck) |
| 3 | Comandos Essenciais | §4 completo (up, ps, logs, down, stop/start, exec — todos com código bash e output esperado) |
| 4 | Verificando Conectividade | §5 completo (psql via Docker, psycopg2, redis-py) |
| 5 | Boas Práticas | §6 + §7 (string de conexão + boas práticas como best-practice cards) |
| 6 | Resumo | summary-card com 6 itens + próxima aula M05 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 4 · 20 minutos</div>
<h1>Infraestrutura com <em>Docker Compose</em></h1>
<p class="subtitle">Suba PostgreSQL e Redis localmente com um único comando — sem conflitos de versão, sem "funciona na minha máquina".</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M02 — UV e FastAPI</span></div>
  <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Compreender os conceitos básicos do Docker (image, container, volume, network)</li>
<li class="obj-item"><span class="obj-check done">✓</span> Escrever um docker-compose.yml com PostgreSQL e Redis</li>
<li class="obj-item"><span class="obj-check done">✓</span> Usar os comandos essenciais do Docker Compose (up, ps, logs, down, exec)</li>
<li class="obj-item"><span class="obj-check done">✓</span> Verificar a conectividade com os serviços a partir do Python</li>
```

### Key component: docker-compose.yml block (sec-2) — use YAML lang label

```html
<div class="code-block">
  <div class="code-header"><span class="code-lang">YAML</span><button class="copy-btn" onclick="copyCode(this)">Copiar</button></div>
  <pre><span class="tok-prop">services</span>:
  <span class="tok-sel">postgres</span>:
    <span class="tok-prop">image</span>: <span class="tok-str">postgres:18</span>
    <span class="tok-prop">container_name</span>: <span class="tok-str">api_postgres</span>
    <span class="tok-prop">environment</span>:
      <span class="tok-prop">POSTGRES_USER</span>: <span class="tok-str">api_user</span>
      <span class="tok-prop">POSTGRES_PASSWORD</span>: <span class="tok-str">api_password</span>
      <span class="tok-prop">POSTGRES_DB</span>: <span class="tok-str">api_db</span>
    <span class="tok-prop">ports</span>:
      - <span class="tok-str">"5432:5432"</span>
    ...</pre>
</div>
```

### Key component: `callout warn` for `down -v` (sec-3)

```html
<div class="callout warn">
  <div class="callout-title">Atenção</div>
  <code>docker compose down -v</code> apaga todos os dados dos bancos de dados. Use apenas quando quiser um ambiente completamente limpo.
</div>
```

### Próxima aula (sec-6)

```html
<div class="callout info">
  <div class="callout-title">Aula 5 — Persistência de Dados com SQLModel e PostgreSQL</div>
  Use o banco que acabou de subir: conecte o FastAPI ao PostgreSQL com SQLModel e implemente operações CRUD completas.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Execute <code>docker compose up -d</code> na sua máquina, verifique o status com <code>docker compose ps</code> e conecte-se ao PostgreSQL via <code>docker compose exec postgres psql -U api_user -d api_db</code>. Digite <code>\l</code> para listar os bancos e <code>\q</code> para sair.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M04-tutorial.html`** following section map. Use `code-block` with YAML, Bash, Python lang labels. Present boas práticas (sec-5) as `best-practice` cards with ✅ and ❌ icons. Include `callout warn` for `down -v`. Show `docker compose ps` output as a code block with no lang token highlighting (just plain text).

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M04-tutorial.html
git commit -m "feat: add M04 tutorial — Infraestrutura com Docker Compose"
```

---

## Task 5: M05 — Persistência de Dados com SQLModel e PostgreSQL

**Source:** `pipeline/02-content/M05-content.md`  
**Output:** `pipeline/07-tutorials/M05-tutorial.html`  
**Sections:** 8 total (sec-0 through sec-7)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que SQLModel?" |
| 1 | Definindo Modelos | §2 primeiro bloco (Produto com table=True, Field, index) + explicação de cada anotação |
| 2 | Separando Schemas | §2 segundo bloco (ProdutoCreate / ProdutoUpdate / Produto / ProdutoResponse) + callout sobre boas práticas |
| 3 | Configurando Conexão | §3 (database.py completo + lifespan + callout sobre echo=True) |
| 4 | CRUD — Create e Read | §5 Create + Read (listar todos + buscar por ID) |
| 5 | CRUD — Update e Delete | §5 Update (PATCH com exclude_unset) + Delete + callout sobre exclude_unset=True |
| 6 | Filtrando com Where | §6 (query dinâmica) + §7 (estrutura de pastas final) |
| 7 | Resumo | summary-card com 7 itens + próxima aula M06 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 5 · 30 minutos</div>
<h1>Persistência com <em>SQLModel</em></h1>
<p class="subtitle">Una modelos de banco de dados e schemas de validação em uma única classe — e implemente CRUD completo no PostgreSQL.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M03 — Pydantic · M04 — Docker</span></div>
  <div class="hero-meta-item">Nível: <span>Intermediário</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Definir modelos SQLModel que representam tabelas do PostgreSQL</li>
<li class="obj-item"><span class="obj-check done">✓</span> Separar schemas de criação, atualização e resposta</li>
<li class="obj-item"><span class="obj-check done">✓</span> Configurar a conexão com o banco usando engine e Session</li>
<li class="obj-item"><span class="obj-check done">✓</span> Implementar operações CRUD completas (Create, Read, Update, Delete)</li>
```

### Key component: analogy callout (sec-0)

```html
<div class="callout analogy">
  <div class="callout-title">Analogia</div>
  Sem SQLModel, você escreve duas classes quase idênticas para cada entidade: uma para o banco (SQLAlchemy) e outra para validação (Pydantic). O SQLModel combina as duas — como um contrato único que serve tanto para guardar dados quanto para validá-los.
</div>
```

### Key component: `callout warn` for exclude_unset (sec-5)

```html
<div class="callout warn">
  <div class="callout-title">exclude_unset=True é essencial no PATCH</div>
  Sem ele, campos não enviados pelo cliente sobrescreveriam os valores existentes com <code>None</code>, apagando dados que não deveriam ser alterados.
</div>
```

### Próxima aula (sec-7)

```html
<div class="callout info">
  <div class="callout-title">Aula 6 — Paginação de Resultados</div>
  Aprenda a retornar coleções de forma eficiente: offset/limit manual, fastapi-pagination e cursor-based pagination.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Adicione um modelo <code>Categoria</code> com campos <code>id</code> e <code>nome</code>. Implemente os endpoints <code>POST /categorias</code> e <code>GET /categorias</code>. Teste no Swagger UI.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M05-tutorial.html`** following section map. Use Python code blocks for all snippets. Present the schema separation (Create/Update/Response) as three separate code blocks in sec-2 for clarity. Include `callout warn` for `exclude_unset=True`. Include `analogy` callout for SQLModel vs SQLAlchemy+Pydantic. Show the folder structure (sec-6) as a "Estrutura de pastas" code block.

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M05-tutorial.html
git commit -m "feat: add M05 tutorial — Persistência com SQLModel e PostgreSQL"
```

---

## Task 6: M06 — Paginação de Resultados

**Source:** `pipeline/02-content/M06-content.md`  
**Output:** `pipeline/07-tutorials/M06-tutorial.html`  
**Sections:** 7 total (sec-0 through sec-6)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que paginar?" (cenário 500k produtos) |
| 1 | Offset / Limit Manual | §2 completo (conceito + implementação + limitações como callout warn) |
| 2 | fastapi-pagination | §3 completo (instalação + add_pagination + Page + resposta JSON + customização) |
| 3 | Cursor-Based | §4 completo (conceito + vantagens/desvantagem + CursorPage + implementação manual) |
| 4 | Comparação | §5 (compare-table das 3 abordagens + "quando escolher cada uma") |
| 5 | Filtros + Paginação | §6 (query dinâmica com Page) |
| 6 | Resumo | summary-card com 6 itens + próxima aula M07 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 6 · 50 minutos</div>
<h1>Paginação de <em>Resultados</em></h1>
<p class="subtitle">Nunca retorne todos os registros de uma vez: domine offset/limit, Page e cursor-based pagination para APIs eficientes.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M05 — SQLModel e PostgreSQL</span></div>
  <div class="hero-meta-item">Nível: <span>Intermediário</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Implementar paginação manual com OFFSET e LIMIT</li>
<li class="obj-item"><span class="obj-check done">✓</span> Usar fastapi-pagination com o tipo Page para automatizar offset/limit</li>
<li class="obj-item"><span class="obj-check done">✓</span> Entender e implementar cursor-based pagination</li>
<li class="obj-item"><span class="obj-check done">✓</span> Escolher a abordagem correta para cada caso de uso</li>
```

### Key component: resposta Page JSON (sec-2)

```html
<div class="code-block">
  <div class="code-header"><span class="code-lang">JSON</span><button class="copy-btn" onclick="copyCode(this)">Copiar</button></div>
  <pre>{
  <span class="tok-prop">"items"</span>: [...],
  <span class="tok-prop">"total"</span>: <span class="tok-num">158</span>,
  <span class="tok-prop">"page"</span>: <span class="tok-num">1</span>,
  <span class="tok-prop">"size"</span>: <span class="tok-num">10</span>,
  <span class="tok-prop">"pages"</span>: <span class="tok-num">16</span>
}</pre>
</div>
```

### Key component: limitações offset (sec-1) — callout warn

```html
<div class="callout warn">
  <div class="callout-title">Limitações da Paginação por Offset</div>
  <strong>Performance:</strong> <code>OFFSET 50000</code> faz o banco percorrer 50 mil registros antes de retornar os próximos.<br>
  <strong>Inconsistência:</strong> inserções entre duas requisições podem fazer a "página 2" repetir ou pular itens.<br>
  <strong>Custo de COUNT:</strong> <code>SELECT COUNT(*)</code> para o total é uma query adicional potencialmente cara.
</div>
```

### Próxima aula (sec-6)

```html
<div class="callout info">
  <div class="callout-title">Aula 7 — Cache de Dados com Redis</div>
  Reduza drasticamente a carga no banco cacheando respostas no Redis com o padrão Cache-Aside.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Adicione paginação ao endpoint <code>GET /categorias</code> criado na aula anterior usando <code>Page</code> do fastapi-pagination. Teste com <code>?page=1&size=5</code>.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M06-tutorial.html`** following section map. Use `compare-table` with `badge-good`, `badge-bad`, `badge-ok` for the comparison table (sec-4). Show CursorPage JSON response in a JSON code block. Include `callout warn` for offset limitations. Use `callout info` for the cursor mechanism explanation.

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M06-tutorial.html
git commit -m "feat: add M06 tutorial — Paginação de Resultados"
```

---

## Task 7: M07 — Cache de Dados com Redis

**Source:** `pipeline/02-content/M07-content.md`  
**Output:** `pipeline/07-tutorials/M07-tutorial.html`  
**Sections:** 8 total (sec-0 through sec-7)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "Por que cache?" + "O que é o Redis?" |
| 1 | Configuração Redis | §2 instalação + cache.py completo + §3 nota sobre asyncio |
| 2 | Padrão Cache-Aside | §4 completo (fluxo numerado + diagrama ASCII em code block + explicação) |
| 3 | Cache em Leitura | §5 primeiro bloco (get_produto com HIT/MISS + make_cache_key) |
| 4 | Cache em Listas | §5 segundo bloco (listar_produtos com chave paramétrica + callout de cuidado) |
| 5 | Invalidação de Cache | §6 completo (delete strategy + write-through + scan_iter) |
| 6 | TTL e Trade-offs | §7 scan_iter cuidados + §8 trade-offs (tabela de TTLs + consistência vs performance) |
| 7 | Resumo | summary-card com 6 itens + próxima aula M08 + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 7 · 50 minutos</div>
<h1>Cache com <em>Redis</em></h1>
<p class="subtitle">Reduza a carga no banco em ordens de grandeza: implemente o padrão Cache-Aside com TTL e invalidação explícita.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M05 — SQLModel · M04 — Docker</span></div>
  <div class="hero-meta-item">Nível: <span>Intermediário</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Configurar o cliente Redis como dependência injetável no FastAPI</li>
<li class="obj-item"><span class="obj-check done">✓</span> Implementar o padrão Cache-Aside em endpoints de leitura</li>
<li class="obj-item"><span class="obj-check done">✓</span> Invalidar o cache nos endpoints de escrita</li>
<li class="obj-item"><span class="obj-check done">✓</span> Definir estratégias de TTL adequadas para cada tipo de dado</li>
```

### Key component: Cache-Aside ASCII diagram (sec-2)

```html
<div class="code-block">
  <div class="code-header"><span class="code-lang">Fluxo</span><button class="copy-btn" onclick="copyCode(this)">Copiar</button></div>
  <pre>                    ┌───────────┐
                    │  Cliente  │
                    └─────┬─────┘
                          │ GET /produtos/42
                          ▼
                    ┌───────────┐
                    │  FastAPI  │
                    └─────┬─────┘
                          │ GET "produto:42"
                          ▼
                    ┌───────────┐
          HIT ◄─────│   Redis   │
          │         └─────┬─────┘
          │               │ MISS
          │               ▼
          │         ┌───────────┐
          │         │PostgreSQL │
          │         └─────┬─────┘
          │               │ resultado
          │               ▼
          │         SET "produto:42" EX 300
          └───────────────┼──► resposta ao cliente</pre>
</div>
```

### Key component: scan_iter warn (sec-6)

```html
<div class="callout warn">
  <div class="callout-title">Nunca use KEYS em produção</div>
  O comando <code>KEYS "padrão:*"</code> bloqueia o Redis enquanto escaneia todas as chaves. Use sempre <code>scan_iter</code>, que usa o comando SCAN incremental e não bloqueia o servidor.
</div>
```

### Próxima aula (sec-7)

```html
<div class="callout info">
  <div class="callout-title">Aula 8 — Documentação com Scalar UI (Conteúdo Extra)</div>
  Substitua o Swagger UI padrão pelo Scalar — uma interface moderna, com múltiplos temas e melhor experiência de teste.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Adicione cache ao endpoint <code>GET /categorias</code> com TTL de 2 minutos. Implemente a invalidação no endpoint <code>POST /categorias</code>. Use <code>print</code> para logar "CACHE HIT" e "CACHE MISS" e observe os logs no terminal.
</div>
```

- [ ] **Step 1: Create `pipeline/07-tutorials/M07-tutorial.html`** following section map. Include the ASCII flow diagram as a plain code block (no syntax tokens — preserve ASCII art). Use `prop-table` for the TTL recommendations table. Include `callout warn` for KEYS vs scan_iter. Use `callout tip` for the "Regra prática" TTL guidance from §8 of content. Show cache.py as a Python code block.

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M07-tutorial.html
git commit -m "feat: add M07 tutorial — Cache com Redis"
```

---

## Task 8: M08 — Documentação Interativa com Scalar UI

**Source:** `pipeline/02-content/M08-content.md`  
**Output:** `pipeline/07-tutorials/M08-tutorial.html`  
**Sections:** 6 total (sec-0 through sec-5)

### Section map

| sec | Sidebar label | Content |
|-----|---------------|---------|
| 0 | Introdução | Hero + Objetivos + §1 "O problema com o Swagger UI padrão" |
| 1 | Instalação e Configuração | §2 instalação + §3 passo a passo (desabilitar Swagger, rota /docs, código completo do main.py) |
| 2 | Personalizando | §4 completo (scalar_theme, favicon, js_url + nota sobre dark/light) |
| 3 | Swagger vs Scalar | §5 nota sobre /openapi.json + §6 compare-table completa + "quando usar cada um" |
| 4 | Exemplos Ricos | §7 completo (Field com examples + endpoint com summary, description, tags, responses) |
| 5 | Resumo | summary-card com 5 itens + pill-separator "Fim do minicurso" + callout info de encerramento + tarefa |

### Hero (sec-0)

```html
<div class="lesson-tag"><span>●</span> Aula 8 · 20 minutos · Conteúdo Extra</div>
<h1>Documentação com <em>Scalar UI</em></h1>
<p class="subtitle">Substitua o Swagger padrão por uma interface moderna, com temas e melhor experiência para quem consome sua API.</p>
<div class="hero-meta">
  <div class="hero-meta-item">Disciplina: <span>Desenvolvimento de Web APIs</span></div>
  <div class="hero-meta-item">Pré-requisito: <span>M02 — UV e FastAPI</span></div>
  <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
</div>
```

### Objectives (sec-0)

```html
<li class="obj-item"><span class="obj-check done">✓</span> Entender as diferenças entre Swagger UI e Scalar UI</li>
<li class="obj-item"><span class="obj-check done">✓</span> Configurar o Scalar UI como documentação padrão do FastAPI</li>
<li class="obj-item"><span class="obj-check done">✓</span> Personalizar temas e adicionar exemplos ricos à documentação</li>
```

### Final section pill-separator (sec-5) — fim do minicurso

```html
<div class="pill-separator"><span>Fim do minicurso</span></div>
<div class="callout tip">
  <div class="callout-title">Parabéns!</div>
  Você percorreu todo o minicurso: de fundamentos REST até cache com Redis e documentação moderna. O próximo passo é construir uma API completa integrando todos os módulos.
</div>
<div class="callout tip">
  <div class="callout-title">Tarefa para casa</div>
  Instale o <code>scalar-fastapi</code> na sua API de produtos, substitua o Swagger padrão e aplique o tema <code>"moon"</code>. Adicione <code>examples</code> ao menos em dois campos dos seus modelos Pydantic e veja como aparecem no Scalar.
</div>
```

Note: Last section has NO "Próxima aula" — this is the final module. Use `pill-separator` with "Fim do minicurso" text and a congratulatory `callout tip` instead.

- [ ] **Step 1: Create `pipeline/07-tutorials/M08-tutorial.html`** following section map. Use `compare-table` with badges for the Swagger vs Scalar comparison table (sec-3). Show the themes list as a `callout info` or inline code list. In sec-5 use "Fim do minicurso" pill-separator instead of "Próxima aula". The "Recomeçar" button goes back to `goTo(0)` as usual.

- [ ] **Step 2: Run quality checklist**

- [ ] **Step 3: Commit**

```bash
git add pipeline/07-tutorials/M08-tutorial.html
git commit -m "feat: add M08 tutorial — Documentação com Scalar UI"
```

---

## Self-Review Notes

- **Spec coverage:** All 8 modules from spec covered (Tasks 1–8). Directory creation in Task 0.
- **Placeholder scan:** No TBDs. Every hero, objectives list, key components, and próxima aula are fully written out in the plan.
- **Type consistency:** `goTo(N)` indices must match section counts — each task specifies exact total, and checklist verifies it.
- **M08 special case:** Final module has no "Próxima aula" — plan specifies `pill-separator` + congratulatory callout instead. Checklist item for "próxima aula" doesn't apply to M08.
