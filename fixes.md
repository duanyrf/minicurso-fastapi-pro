# Fixes — Correções Identificadas no Material do Curso

> Gerado por análise manual de todos os arquivos em `pipeline/`.
> Cada item indica o arquivo, a localização, o problema e a correção sugerida.

---

## 1. ERROS DE CÓDIGO (Críticos — impedem execução ou ensinam errado)

### FIX-001: Import de `asc` incorreto no M06-content
- **Arquivo:** `pipeline/02-content/M06-content.md`
- **Linha:** 164
- **Problema:** `from sqlmodel import Session, select, asc` — `asc` **não é exportado pelo sqlmodule**. O import falhará em runtime.
- **Correção:** Usar `from sqlalchemy import asc` ou `select(Produto).order_by(Produto.id.asc())` (método da coluna).

### FIX-002: Import de `asc` incorreto no M06-exercises
- **Arquivo:** `pipeline/03-exercises/M06-exercises.md`
- **Linha:** 127
- **Problema:** `from sqlmodel import asc` — mesmo erro do FIX-001.
- **Correção:** `from sqlalchemy import asc` ou usar `Produto.id.asc()`.

### FIX-003: Contagem ineficiente no M06-content (paginação manual)
- **Arquivo:** `pipeline/02-content/M06-content.md`
- **Linha:** 52
- **Problema:** `total = session.exec(select(Produto)).all()` — busca **todos** os registros do banco só para contar. Com 500k registros, isso carrega tudo em memória.
- **Correção:** Usar `from sqlmodel import func` e `session.exec(select(func.count(Produto.id))).one()`.

### FIX-004: Contagem ineficiente no M06-exercises
- **Arquivo:** `pipeline/03-exercises/M06-exercises.md`
- **Linha:** 29
- **Problema:** `total = len(session.exec(total_query).all())` — mesmo problema do FIX-003.
- **Correção:** Usar `select(func.count(Produto.id))`.

### FIX-005: Função `email_ja_cadastrado` não definida no M03-content
- **Arquivo:** `pipeline/02-content/M03-content.md`
- **Linha:** 316
- **Problema:** `if email_ja_cadastrado(usuario.email):` — função chamada mas nunca definida no contexto do exemplo.
- **Correção:** Adicionar comentário explicativo `# Função hipotética — em produção, verificaria no banco` ou substituir por um dicionário simulado como nos exemplos anteriores.

### FIX-006: Endpoint PATCH do M07 recebe `dict` em vez de modelo Pydantic
- **Arquivo:** `pipeline/02-content/M07-content.md`
- **Linha:** 225
- **Problema:** `produto_update: dict` — inconsistente com todo o curso que ensina a usar modelos Pydantic para validação de entrada.
- **Correção:** Criar `class ProdutoUpdate(SQLModel):` com campos opcionais e usar como tipo do parâmetro, consistente com M05.

### FIX-007: Resposta incorreta sobre corpo em 204 no M03-exercises
- **Arquivo:** `pipeline/03-exercises/M03-exercises.md`
- **Linha:** 233
- **Problema:** A resposta diz "O FastAPI envia o corpo mesmo assim" para endpoints com `status_code=204`. Na verdade, **FastAPI remove automaticamente o corpo de respostas 204**.
- **Correção:** Corrigir para: "O FastAPI automaticamente remove o corpo de respostas 204, independentemente do que a função retorne. Isso está de acordo com a especificação HTTP."

---

## 2. ERROS DE PORTUGUÊS (Acentos faltando)

### FIX-008: M07-content — "nao" sem acento (3 ocorrências)
- **Arquivo:** `pipeline/02-content/M07-content.md`
- **Linhas:** 160, 231, 259
- **Problema:** `"Produto com id {produto_id} nao encontrado."` e `"Produto nao encontrado."`
- **Correção:** Substituir `nao` por `não`.

### FIX-009: M05-exercises — "nao" e "Ja" sem acento
- **Arquivo:** `pipeline/03-exercises/M05-exercises.md`
- **Linhas:** 174, 182, 225, 278
- **Problema:** `"Categoria nao encontrada."` (3x) e `"Ja existe uma categoria..."`
- **Correção:** Substituir `nao` por `não` e `Ja` por `Já`.

### FIX-010: M07-exercises — "nao" sem acento
- **Arquivo:** `pipeline/03-exercises/M07-exercises.md`
- **Linhas:** 109, 161
- **Problema:** `"Produto com id {produto_id} nao encontrado."` e `"Produto nao encontrado."`
- **Correção:** Substituir `nao` por `não`.

### FIX-011: M08-content — "Documentacao" sem acento
- **Arquivo:** `pipeline/02-content/M08-content.md`
- **Linha:** 109
- **Problema:** `"API online. Documentacao em /docs"`
- **Correção:** Substituir `Documentacao` por `Documentação`.

---

## 3. INCONSISTÊNCIAS PEDAGÓGICAS

### FIX-012: Respostas inline no M01-exercises
- **Arquivo:** `pipeline/03-exercises/M01-exercises.md`
- **Linhas:** 16-43
- **Problema:** O Exercício 1 (múltipla escolha) mostra as respostas corretas marcadas com `✓` inline, junto com as opções. Isso anula o propósito do exercício se o aluno ler o arquivo diretamente.
- **Correção:** Mover as respostas para o arquivo de rubricas (`M01-rubrics.md`) ou para uma seção de gabarito separada no final do arquivo.

### FIX-013: Endpoint `/produtos/buscar` não é RESTful
- **Arquivo:** `pipeline/02-content/M05-content.md`
- **Linha:** 290
- **Problema:** `GET /produtos/buscar` com query params viola o princípio de interface uniforme ensinado no M01 (verbos na URL). O M01 ensina explicitamente que `/produtos/buscar` é errado.
- **Correção:** Usar `GET /produtos` com query params `?nome=&ativo=` — é mais RESTful e consistente com o M06 que já faz isso corretamente.

### FIX-014: Tipo `ativo: bool | None = True` confuso no M07-content
- **Arquivo:** `pipeline/02-content/M07-content.md`
- **Linha:** 178
- **Problema:** `ativo: bool | None = True` — se o default é `True`, não faz sentido ser `None`-able. Isso confunde o aluno sobre quando o valor seria `None`.
- **Correção:** Usar `ativo: bool = True` ou, se `None` é intencional para "não filtrar", renomear o parâmetro para deixar claro que é um filtro opcional.

### FIX-015: `postgres:18` pode não existir
- **Arquivo:** `pipeline/02-content/M04-content.md` (linha 43) e `pipeline/03-exercises/M04-exercises.md` (linha 18)
- **Problema:** A imagem `postgres:18` pode não estar disponível no Docker Hub (a versão estável mais recente é a 17). Se a 18 não foi lançada, o `docker compose up` falhará.
- **Correção:** Usar `postgres:17` ou `postgres:latest` para garantir disponibilidade.

---

## 4. MELHORIAS SUGERIDAS (Não bloqueantes — vindas dos reviews)

### FIX-016: M05 — Adicionar referência ao Alembic (warning pedagógico PED-001)
- **Arquivo:** `pipeline/02-content/M05-content.md`
- **Ação:** Adicionar seção "Próximos Passos" ao final do módulo com menção explícita ao Alembic e link para `alembic.sqlalchemy.org`.

### FIX-017: M07 — Mencionar race condition do Cache-Aside (warning pedagógico PED-002)
- **Arquivo:** `pipeline/02-content/M07-content.md`
- **Ação:** Adicionar nota informativa sobre a race condition entre cache miss e armazenamento no Redis, mencionando o padrão de lock distribuído (SET NX EX).

### FIX-018: M02 — Nota sobre familiaridade com terminal (recommended acessibilidade ACC-001)
- **Arquivo:** `pipeline/02-content/M02-content.md`
- **Ação:** Adicionar nota de rodapé com link para guia de introdução ao terminal para alunos sem experiência prévia.

### FIX-019: M04 — Mencionar alternativas ao Docker Desktop (recommended acessibilidade ACC-002)
- **Arquivo:** `pipeline/02-content/M04-content.md`
- **Ação:** Adicionar nota mencionando Rancher Desktop e Podman como alternativas gratuitas para ambientes corporativos.

### FIX-020: Convenção de nomenclatura código vs conteúdo (recommended acessibilidade ACC-003)
- **Arquivo:** Slides de M02 ou M03
- **Ação:** Adicionar nota no início dos slides com código: "Por convenção, código Python usa nomes de variáveis em inglês. Comentários e descrições pedagógicas serão em português."

### FIX-021: Glossário centralizado (optional acessibilidade ACC-005)
- **Arquivo:** Novo arquivo `pipeline/glossario.md`
- **Ação:** Criar glossário com definições dos termos técnicos: ASGI, ORM, TTL, cursor, idempotente, stateless, etc.

### FIX-022: M06 slides — Exemplo de URL na tabela comparativa (suggestion pedagógico PED-004)
- **Arquivo:** `pipeline/05-slides/M06-slides.md`
- **Ação:** Adicionar exemplos de URL de requisição para cada abordagem de paginação na tabela comparativa.

### FIX-023: M01 rubricas — Critério de hierarquia de recursos (suggestion pedagógico PED-005)
- **Arquivo:** `pipeline/04-rubrics/M01-rubrics.md`
- **Ação:** Adicionar sub-critério de "hierarquia de recursos" à rubrica do Exercício 5 (caso prático do blog).

### FIX-024: M03-exercises — Exercício de integração Pydantic + CRUD em memória (suggestion pedagógico PED-003)
- **Arquivo:** `pipeline/03-exercises/M03-exercises.md`
- **Ação:** Adicionar exercício opcional que conecte validação Pydantic com persistência simulada (dicionário em memória), preparando para o M05.

---

## 5. INCONSISTÊNCIAS MENORES

### FIX-025: M06-content — `response_model=Page[Produto]` pode exigir import adicional
- **Arquivo:** `pipeline/02-content/M06-content.md`
- **Linha:** 104
- **Problema:** `response_model=Page[Produto]` usa sintaxe genérica que pode exigir `from __future__ import annotations` em Python < 3.10 dependendo da configuração.
- **Correção:** Adicionar `from __future__ import annotations` no topo do arquivo de exemplo, ou usar string `"Page[Produto]"`.

### FIX-026: Slides M01 usam Slide 1 como capa, mas agent spec diz para começar com hook slide
- **Arquivo:** `pipeline/05-slides/M01-slides.md`
- **Problema:** O `slide-scripter.md` especifica que a sequência deve começar com "Hook slide" (não title slide). O M01 começa com "Capa".
- **Correção:** Ou ajustar o slide-scripter para permitir capa, ou reestruturar os slides para começar com um hook e colocar a capa como elemento visual separado.

### FIX-027: Orchestration log — entrada duplicada para content-writer M05
- **Arquivo:** `pipeline/orchestration-log.md`
- **Linhas:** 21-22
- **Problema:** Duas entradas `DONE content-writer — M05` consecutivas (linhas 22 e 23).
- **Correção:** Remover a linha duplicada.

---

## Resumo por Prioridade

| Prioridade | Count | IDs | Status |
|---|---|---|---|
| **Crítico** (código errado) | 7 | FIX-001 a FIX-007 | ✅ Aplicados |
| **Alto** (português) | 4 | FIX-008 a FIX-011 | ✅ Aplicados |
| **Alto** (pedagógico) | 4 | FIX-012 a FIX-015 | ✅ Aplicados |
| **Médio** (melhorias dos reviews) | 9 | FIX-016 a FIX-024 | ✅ Aplicados |
| **Baixo** (menores) | 3 | FIX-025 a FIX-027 | ✅ Aplicados |
| **Total** | **27** | | ✅ Todos aplicados |
