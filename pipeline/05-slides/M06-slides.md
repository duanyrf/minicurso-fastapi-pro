# M06 — Roteiro de Slides: Paginação de Resultados

**Módulo:** M06  
**Duração estimada:** 50 minutos  
**Total de slides:** 12

---

## Slide 1 — Capa

**Título:** Paginação de Resultados  
**Subtítulo:** Offset/Limit, Page e Cursor-Based — qual usar e quando

**Fala do instrutor:**
"Imagine que seu e-commerce tem 500.000 produtos. Se alguém fizer GET /produtos, vamos retornar todos os 500.000 de uma vez? Claro que não. Paginação é o mecanismo que divide grandes coleções em partes gerenciáveis. Hoje veremos três abordagens — das mais simples às mais sofisticadas."

---

## Slide 2 — Por que Paginar?

**Título:** Os problemas de não paginar

**Conteúdo visual — três ícones com problemas:**

**Memória**
Carrega todos os registros na memória do servidor

**Latência**
Serializar e transmitir MB/GB de JSON é lento

**Banco de Dados**
Consultas sem limite são caras e demoradas

**Destaque:**
> Regra: toda API que retorna coleções DEVE ter paginação

**Fala do instrutor:**
"Sem paginação, você está deixando o cliente controlar o tamanho da carga no seu servidor. Qualquer pessoa pode fazer `GET /produtos` e potencialmente travar sua API. Paginação é proteção e performance ao mesmo tempo."

---

## Slide 3 — Abordagem 1: OFFSET e LIMIT Manual

**Título:** Paginação manual com OFFSET e LIMIT

**Conteúdo visual:**

```python
@app.get("/produtos")
def listar_produtos(
    session: Session = Depends(get_session),
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
):
    produtos = session.exec(
        select(Produto)
        .offset(offset)
        .limit(limit)
    ).all()
    return {"offset": offset, "limit": limit,
            "data": produtos}
```

**Exemplo de uso:**
- Página 1: `?offset=0&limit=10`
- Página 2: `?offset=10&limit=10`
- Página 3: `?offset=20&limit=10`

**Fala do instrutor:**
"OFFSET significa 'pule os primeiros N registros'. LIMIT é 'retorne no máximo X registros'. Para a página 3 com 10 itens por página: OFFSET = 20, LIMIT = 10. Simples, direto, funcional. É o ponto de partida para entender paginação."

---

## Slide 4 — Limitações do OFFSET

**Título:** Por que o OFFSET tem problemas em escala

**Conteúdo visual — diagrama de tabela com seta:**

```sql
SELECT * FROM produto
OFFSET 50000 LIMIT 10
```

**O banco de dados:**
1. Percorre os 50.000 primeiros registros
2. Descarta todos eles
3. Retorna os próximos 10

**Dois problemas:**
1. **Performance O(N)**: lento em grandes tabelas
2. **Inconsistência**: inserções entre páginas causam duplicatas/saltos

**Fala do instrutor:**
"O grande problema do OFFSET é que o banco precisa contar e descartar os registros antes do offset. Em uma tabela com 1 milhão de registros, `OFFSET 999990` faz o banco varrer quase 1 milhão de linhas para retornar 10. E se alguém inserir um produto entre a página 1 e a página 2, os itens se deslocam — a página 2 pode repetir um item ou pular um."

---

## Slide 5 — Abordagem 2: fastapi-pagination com Page

**Título:** Automatizando com fastapi-pagination

**Conteúdo visual:**

```bash
uv add fastapi-pagination
```

```python
from fastapi_pagination import Page, add_pagination
from fastapi_pagination.ext.sqlmodel import paginate

app = FastAPI()
add_pagination(app)  # ← registro obrigatório

@app.get("/produtos", response_model=Page[Produto])
def listar_produtos(
    session: Session = Depends(get_session)
):
    return paginate(session, select(Produto))
```

**Resposta:**
```json
{
  "items": [...],
  "total": 158,
  "page": 1,
  "size": 10,
  "pages": 16
}
```

**Fala do instrutor:**
"Com o `fastapi-pagination`, você elimina toda a lógica manual de offset/limit. O `paginate()` faz tudo: lê os parâmetros `page` e `size` da query string, calcula o offset internamente, executa a query e retorna o objeto `Page` com metadados completos. Um endpoint de 50 linhas vira 5."

---

## Slide 6 — Usando Page com Filtros

**Título:** Paginação + filtros juntos

**Conteúdo visual:**

```python
@app.get("/produtos", response_model=Page[Produto])
def listar_produtos(
    session: Session = Depends(get_session),
    nome: Optional[str] = Query(default=None),
    ativo: Optional[bool] = Query(default=None),
):
    query = select(Produto)
    if nome:
        query = query.where(Produto.nome.contains(nome))
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)

    return paginate(session, query)
```

**Destaque:**
> `paginate()` aceita qualquer statement SQLModel — incluindo com filtros

**Fala do instrutor:**
"O `paginate` é inteligente — você passa o statement com os filtros já aplicados, e ele cuida da paginação em cima disso. O total retornado reflete apenas os registros que passaram pelos filtros, não o total bruto da tabela."

---

## Slide 7 — Abordagem 3: Cursor-Based

**Título:** Paginação por cursor — o que é?

**Conteúdo visual — diagrama:**

**Offset-based:**
```
Página 1: registros 1–10   (OFFSET 0)
Página 2: registros 11–20  (OFFSET 10)
```
→ O "ponteiro" é uma posição numérica

**Cursor-based:**
```
Primeira chamada: registros 1–10, cursor = id 10
Próxima chamada:  WHERE id > 10, LIMIT 10
```
→ O "ponteiro" é o valor do último item retornado

**Fala do instrutor:**
"No cursor-based, em vez de 'pule os primeiros N', pedimos 'me dê os itens com id maior que o último que vi'. Isso usa o índice do banco de forma eficiente — é praticamente O(1) em vez de O(N)."

---

## Slide 8 — Implementando Cursor-Based

**Título:** CursorPage com fastapi-pagination

**Conteúdo visual:**

```python
from fastapi_pagination.cursor import CursorPage
from sqlmodel import asc

@app.get("/produtos/cursor",
         response_model=CursorPage[Produto])
def listar_cursor(
    session: Session = Depends(get_session)
):
    # ORDER BY obrigatório para cursor funcionar
    return paginate(
        session,
        select(Produto).order_by(asc(Produto.id))
    )
```

**Resposta:**
```json
{
  "items": [...],
  "next_page": "eyJpZCI6IDEwfQ==",
  "previous_page": null
}
```

**Fala do instrutor:**
"O `CursorPage` retorna um cursor codificado em base64. O cliente usa esse cursor como parâmetro `?cursor=...` na próxima requisição. O ORDER BY é obrigatório — sem ordenação consistente, o cursor não faz sentido. Um detalhe importante: você não pode pular para a 'página 5' diretamente — só navega sequencialmente."

---

## Slide 9 — Cursor-Based Manual (Para Entender)

**Título:** Como funciona por baixo do capô

**Conteúdo visual:**

```python
@app.get("/produtos/scroll")
def scroll(
    cursor: int | None = None,
    limit: int = Query(default=10, le=100),
    session: Session = Depends(get_session),
):
    query = (select(Produto)
             .order_by(Produto.id)
             .limit(limit))

    if cursor:
        query = query.where(Produto.id > cursor)

    produtos = session.exec(query).all()
    next_cursor = (produtos[-1].id
                   if len(produtos) == limit
                   else None)
    return {"data": produtos,
            "next_cursor": next_cursor}
```

**Fala do instrutor:**
"Aqui está a implementação manual para vocês entenderem o mecanismo. O cursor é simplesmente o ID do último item. A próxima requisição filtra `id > cursor`. Quando retornamos menos itens que o `limit`, sabemos que chegamos ao fim — `next_cursor = None`."

---

## Slide 10 — Comparação das Três Abordagens

**Título:** Quando usar cada abordagem?

**Conteúdo visual:**

| | Offset Manual | Page | Cursor |
|---|---|---|---|
| Facilidade | Alta | Muito alta | Média |
| Performance | Baixa (grandes tabelas) | Baixa | Alta |
| Ir para página N | Sim | Sim | Não |
| Consistência | Baixa | Baixa | Alta |
| Ideal para | Aprendizado | A maioria dos casos | Feeds, listas em tempo real |
| Exemplo de URL | `?offset=20&limit=10` | `?page=3&size=10` | `?cursor=eyJpZCI6IDEwfQ==` |

**Fala do instrutor:**
"Para os projetos de vocês durante o curso, `Page` com `fastapi-pagination` é a escolha certa — simples, automático, funcional. Em empresas de médio/grande porte com dados mutáveis ou feeds em tempo real, `CursorPage` é a escolha profissional."

---

## Slide 11 — Sempre com ORDER BY

**Título:** A regra que não pode ser esquecida

**Conteúdo visual:**

**Sem ORDER BY:**
```sql
SELECT * FROM produto LIMIT 10 OFFSET 10
-- Resultado não determinístico!
-- A mesma query pode retornar resultados diferentes
```

**Com ORDER BY:**
```sql
SELECT * FROM produto
ORDER BY id ASC
LIMIT 10 OFFSET 10
-- Resultado sempre consistente
```

**Destaque em vermelho:**
> Paginação sem ORDER BY é paginação quebrada

**Fala do instrutor:**
"Sem ORDER BY, o banco pode retornar os registros em qualquer ordem — e essa ordem pode mudar entre execuções. Isso significa que a página 2 pode ter itens que já estavam na página 1. Sempre adicione `ORDER BY` em queries paginadas. O campo de ordenação deve ter um índice para performance."

---

## Slide 12 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- Toda API com coleções deve ter paginação
- Offset/Limit manual: simples, mas O(N) e inconsistente em dados mutáveis
- `fastapi-pagination` com `Page`: automático, com metadados completos
- `CursorPage`: O(1) com índice, ideal para grandes volumes e dados mutáveis
- Sempre use `ORDER BY` em queries paginadas

**Próximo módulo:**
> M07: Cache de dados com Redis — reduzindo a carga no banco

**Fala do instrutor:**
"Paginação resolve o problema de volume de dados. Mas e quando o mesmo endpoint é chamado milhares de vezes por minuto com os mesmos parâmetros? No próximo módulo, vamos adicionar uma camada de cache com Redis para que o banco respire."
