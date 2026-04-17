# M05 — Roteiro de Slides: Persistência de Dados com SQLModel e PostgreSQL

**Módulo:** M05  
**Duração estimada:** 30 minutos  
**Total de slides:** 12

---

## Slide 1 — Capa

**Título:** Persistência de Dados com SQLModel e PostgreSQL  
**Subtítulo:** Um ORM que é também um schema Pydantic

**Fala do instrutor:**
"Agora que temos o banco rodando, vamos persistir dados de verdade. Vamos usar o SQLModel — uma biblioteca criada pelo mesmo autor do FastAPI, que une dois mundos que geralmente ficam separados: o ORM do banco de dados e os schemas de validação do Pydantic."

---

## Slide 2 — O Problema do Duplo Trabalho

**Título:** Sem SQLModel: dois modelos para tudo

**Conteúdo visual:**

```python
# Modelo SQLAlchemy (para o banco)
class ProdutoORM(Base):
    __tablename__ = "produto"
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    preco = Column(Float)

# Modelo Pydantic (para a API)
class ProdutoSchema(BaseModel):
    id: int
    nome: str
    preco: float
```

**Destaque:**
> Com SQLModel: uma única classe faz os dois papéis

**Fala do instrutor:**
"Sem SQLModel, você escreve duas classes quase idênticas para cada entidade — uma para o ORM (mapeamento de tabela) e outra para validação Pydantic. É tedioso e fácil de desincronizar: você atualiza um e esquece do outro. O SQLModel resolve isso com elegância."

---

## Slide 3 — Definindo um Modelo SQLModel

**Título:** Uma classe, dois poderes

**Conteúdo visual:**

```python
from sqlmodel import SQLModel, Field
from typing import Optional

class Produto(SQLModel, table=True):
    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )
    nome: str = Field(index=True)
    preco: float = Field(gt=0)
    estoque: int = Field(default=0, ge=0)
    ativo: bool = Field(default=True)
```

**Pontos:**
- `table=True` → classe representa uma tabela
- `primary_key=True` → chave primária (auto-increment)
- `Optional[int]` com `default=None` → id gerado pelo banco

**Fala do instrutor:**
"O `table=True` é o único detalhe que diferencia um modelo SQLModel de um modelo Pydantic comum. O `id` é `Optional` porque não existe antes de ser inserido — quem gera é o banco via auto-increment. O `Field` funciona igual ao Pydantic — `index=True` cria um índice no banco para buscas mais rápidas."

---

## Slide 4 — Separando Schemas

**Título:** Create, Update e Response separados

**Conteúdo visual:**

```python
# Para criar (sem id)
class ProdutoCreate(SQLModel):
    nome: str = Field(min_length=2)
    preco: float = Field(gt=0)
    estoque: int = Field(default=0, ge=0)

# Para atualizar (todos opcionais)
class ProdutoUpdate(SQLModel):
    nome: Optional[str] = None
    preco: Optional[float] = None
    estoque: Optional[int] = None

# Modelo de banco (com id)
class Produto(SQLModel, table=True):
    id: Optional[int] = Field(
        default=None, primary_key=True)
    # ... demais campos
```

**Fala do instrutor:**
"Boa prática: separe o schema de criação (sem id) do modelo de banco (com id). Para atualizações, todos os campos devem ser opcionais — assim o PATCH só altera o que o cliente enviou. Para a resposta, você pode usar o próprio `Produto` ou criar um `ProdutoResponse` específico se quiser filtrar campos."

---

## Slide 5 — Configurando a Conexão

**Título:** Engine e Session

**Conteúdo visual:**

```python
# database.py
from sqlmodel import SQLModel, create_engine, Session

DATABASE_URL = (
    "postgresql://api_user:api_password"
    "@localhost:5432/api_db"
)

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
```

**Destaque:**
> `echo=True` imprime queries SQL — desative em produção

**Fala do instrutor:**
"O `engine` é criado uma vez e reutilizado por toda a aplicação. O `get_session` usa `yield` — isso é um gerador que o FastAPI usa para injetar a sessão nos endpoints e garantir que ela seja fechada (com commit ou rollback) após a requisição ser processada."

---

## Slide 6 — Lifespan e Criação de Tabelas

**Título:** Inicializando o banco na startup

**Conteúdo visual:**

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()  # executa na inicialização
    yield
    # cleanup aqui se necessário

app = FastAPI(lifespan=lifespan)
```

**Nota:**
> `create_all` usa `IF NOT EXISTS` — não apaga dados existentes

**Fala do instrutor:**
"O `lifespan` é o lugar certo para código que deve rodar uma vez quando a API inicia. O `create_db_and_tables` cria as tabelas definidas nos modelos SQLModel — mas só se elas não existirem. Então é seguro chamar em todo startup. Em produção com mudanças de schema, você usaria o Alembic."

---

## Slide 7 — CREATE: Inserindo Dados

**Título:** Operação Create

**Conteúdo visual:**

```python
@app.post("/produtos",
          response_model=ProdutoResponse,
          status_code=201)
def criar_produto(
    produto_data: ProdutoCreate,
    session: Session = Depends(get_session),
):
    produto = Produto.model_validate(produto_data)
    session.add(produto)
    session.commit()
    session.refresh(produto)  # busca o id gerado
    return produto
```

**Fluxo:**
1. Valida dados com `ProdutoCreate`
2. Cria objeto `Produto` (com `table=True`)
3. `add` → `commit` → `refresh`

**Fala do instrutor:**
"O `model_validate` converte o schema de criação em um objeto de banco. Depois: `add` coloca na sessão, `commit` persiste no banco, `refresh` atualiza o objeto Python com o id gerado pelo banco. Sem o `refresh`, o campo `id` ainda seria `None`."

---

## Slide 8 — READ: Lendo Dados

**Título:** Operações Read

**Conteúdo visual:**

```python
# Listar todos
@app.get("/produtos",
         response_model=list[ProdutoResponse])
def listar_produtos(
    session: Session = Depends(get_session)
):
    return session.exec(select(Produto)).all()

# Buscar por ID
@app.get("/produtos/{produto_id}",
         response_model=ProdutoResponse)
def get_produto(produto_id: int,
                session: Session = Depends(get_session)):
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(status_code=404,
                            detail="Não encontrado.")
    return produto
```

**Fala do instrutor:**
"Para listas, usamos `session.exec(select(Produto)).all()` — o select retorna todos os registros. Para buscar por ID, `session.get(Produto, id)` é mais eficiente — usa a chave primária diretamente. Se não encontrar, retorna `None`, e nós lançamos o 404."

---

## Slide 9 — UPDATE: Atualizando com PATCH

**Título:** Atualização parcial com exclude_unset

**Conteúdo visual:**

```python
@app.patch("/produtos/{produto_id}",
           response_model=ProdutoResponse)
def atualizar(
    produto_id: int,
    update: ProdutoUpdate,
    session: Session = Depends(get_session),
):
    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, ...)

    # Só atualiza campos enviados
    dados = update.model_dump(exclude_unset=True)
    for campo, valor in dados.items():
        setattr(produto, campo, valor)

    session.add(produto)
    session.commit()
    session.refresh(produto)
    return produto
```

**Destaque:**
> `exclude_unset=True` é essencial para PATCH correto

**Fala do instrutor:**
"Esse `exclude_unset=True` é fundamental. Sem ele, campos não enviados viriam como `None` e sobrescreveriam os dados existentes. Com ele, só os campos efetivamente enviados pelo cliente são incluídos no dicionário — e apenas esses são atualizados no banco."

---

## Slide 10 — DELETE: Removendo Dados

**Título:** Operação Delete

**Conteúdo visual:**

```python
@app.delete("/produtos/{produto_id}",
            status_code=204)
def deletar(
    produto_id: int,
    session: Session = Depends(get_session),
):
    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, ...)

    session.delete(produto)
    session.commit()
    return None  # 204 No Content
```

**Checklist CRUD:**
- CREATE: add → commit → refresh ✓
- READ: exec(select) ou get ✓
- UPDATE: get → setattr → add → commit → refresh ✓
- DELETE: get → delete → commit ✓

**Fala do instrutor:**
"DELETE segue o mesmo padrão: busca, verifica, deleta, commit. Retornamos `None` porque 204 No Content não tem corpo de resposta. O checklist serve como lembrete do fluxo de cada operação."

---

## Slide 11 — Filtrando com where

**Título:** Queries com filtros

**Conteúdo visual:**

```python
@app.get("/produtos/buscar",
         response_model=list[ProdutoResponse])
def buscar(
    nome: str | None = None,
    ativo: bool | None = None,
    session: Session = Depends(get_session),
):
    query = select(Produto)
    if nome:
        query = query.where(
            Produto.nome.contains(nome)
        )
    if ativo is not None:
        query = query.where(Produto.ativo == ativo)

    return session.exec(query).all()
```

**Fala do instrutor:**
"O select é componível — você vai encadeando cláusulas `where` conforme os filtros fornecidos. `.contains(nome)` gera um `LIKE '%nome%'` no SQL. Com `echo=True` no engine, você pode ver exatamente a query que está sendo executada — ótimo para debug."

---

## Slide 12 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- SQLModel unifica ORM e Pydantic em uma classe
- Separe schemas: `Create` (sem id), `Update` (campos opcionais), `Produto` (tabela)
- `engine` criado uma vez; `Session` injetada via `Depends`
- `create_all` cria tabelas na startup (não apaga dados existentes)
- CRUD: `add/commit/refresh` para escrita; `get` e `exec(select)` para leitura
- `exclude_unset=True` é essencial para PATCH correto

**Próximos módulos:**
> M06: Paginação de resultados  
> M07: Cache com Redis (em paralelo com M06)

**Fala do instrutor:**
"Agora temos uma API com CRUD completo e persistência real. Nos próximos módulos, vamos lidar com dois problemas que aparecem assim que a API cresce: como retornar grandes volumes de dados de forma eficiente (paginação) e como reduzir a carga no banco em leituras repetidas (cache)."
