# M03 — Exercícios: Validação de Dados com Pydantic e Controle de Status HTTP

**Módulo:** M03 — Validação de Dados com Pydantic e Controle de Status HTTP  
**Objetivos cobertos:** M03-LO01, M03-LO02, M03-LO03, M03-LO04

---

## Exercício 1 — Primeiro Modelo Pydantic (M03-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Crie um endpoint `POST /tarefas` que recebe e valida os dados de uma nova tarefa.

**Modelo esperado:**
- `titulo`: string, obrigatório
- `descricao`: string, opcional (pode ser `None`)
- `prioridade`: inteiro, obrigatório
- `concluida`: booleano, padrão `False`

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class TarefaCreate(BaseModel):
    titulo: str
    descricao: str | None = None
    prioridade: int
    concluida: bool = False


@app.post("/tarefas", status_code=201)
def criar_tarefa(tarefa: TarefaCreate):
    return {"mensagem": "Tarefa criada!", "tarefa": tarefa.model_dump()}
```

**Teste os seguintes payloads no Swagger UI (`/docs`) e observe as respostas:**

a) `{"titulo": "Estudar FastAPI", "prioridade": 1}` — deve funcionar.

b) `{"prioridade": 1}` — o que acontece? Por quê?

c) `{"titulo": "Tarefa X", "prioridade": "alta"}` — o que acontece? Por quê?

d) `{"titulo": "Tarefa X", "prioridade": 2, "concluida": "verdadeiro"}` — o que acontece? Você esperava esse resultado?

**Respostas esperadas:**

a) Funciona — retorna `201` com a tarefa criada. `descricao` fica `null` e `concluida` fica `false`.

b) Retorna `422 Unprocessable Entity` — `titulo` é obrigatório e não foi informado.

c) Retorna `422 Unprocessable Entity` — `prioridade` espera um inteiro, mas recebeu uma string que não pode ser convertida.

d) Comportamento surpreendente: o Pydantic **converte** `"verdadeiro"` para `True`? Na verdade, não — ele tenta coerção, mas "verdadeiro" é uma string não reconhecida como booleano, então retorna `422`. Strings `"true"`, `"True"`, `"1"` são aceitas. Experimente!

---

## Exercício 2 — Validações com Field (M03-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica a Intermediária

Melhore o modelo `TarefaCreate` adicionando as seguintes restrições com `Field`:
- `titulo`: entre 3 e 100 caracteres.
- `prioridade`: entre 1 e 5 (inclusive).
- `descricao`: no máximo 500 caracteres.

```python
from pydantic import BaseModel, Field

class TarefaCreate(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    descricao: str | None = Field(default=None, max_length=500)
    prioridade: int = Field(ge=1, le=5)
    concluida: bool = False
```

**Teste:**

a) `{"titulo": "AB", "prioridade": 3}` — deve falhar. Por quê?

b) `{"titulo": "Estudar", "prioridade": 6}` — deve falhar. Por quê?

c) `{"titulo": "Estudar Pydantic", "prioridade": 5}` — deve funcionar.

---

## Exercício 3 — Validador Customizado (M03-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Crie um modelo `ProdutoCreate` com um validador customizado que garante que o campo `nome` não contém números:

```python
from pydantic import BaseModel, Field, field_validator

class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=80)
    preco: float = Field(gt=0)

    @field_validator("nome")
    @classmethod
    def nome_sem_numeros(cls, v: str) -> str:
        if any(c.isdigit() for c in v):
            raise ValueError("O nome do produto não pode conter números.")
        return v.strip().title()  # remove espaços extras e capitaliza
```

**Adicione o endpoint:**

```python
@app.post("/produtos", status_code=201)
def criar_produto(produto: ProdutoCreate):
    return produto.model_dump()
```

**Teste:**

a) `{"nome": "Teclado Mecânico", "preco": 299.90}` — deve funcionar. Qual o valor retornado para `nome`?

b) `{"nome": "iPhone 15", "preco": 5000}` — deve falhar. Qual a mensagem de erro?

c) `{"nome": "   mesa   ", "preco": 150}` — qual o valor retornado para `nome`? Por quê?

**Respostas:**

a) `"Teclado Mecânico"` — já estava capitalizado.

b) Erro `422` com `"O nome do produto não pode conter números."`.

c) `"Mesa"` — o `.strip().title()` remove os espaços e capitaliza.

---

## Exercício 4 — Controle de Status HTTP (M03-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Implemente um endpoint de cadastro de usuário que:
- Retorna `201 Created` quando o usuário é criado com sucesso.
- Retorna `200 OK` (sem erro) quando o usuário já existe, indicando isso no corpo.
- Usa a injeção do objeto `Response` para variar o status.

```python
from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

# "banco de dados" simulado
usuarios_db: dict[str, dict] = {}


class UsuarioCreate(BaseModel):
    nome: str
    email: str


@app.post("/usuarios", status_code=status.HTTP_201_CREATED)
def criar_usuario(usuario: UsuarioCreate, response: Response):
    if usuario.email in usuarios_db:
        response.status_code = status.HTTP_200_OK
        return {
            "mensagem": "Usuário já existe",
            "usuario": usuarios_db[usuario.email],
        }

    novo_usuario = {"nome": usuario.nome, "email": usuario.email}
    usuarios_db[usuario.email] = novo_usuario
    return {"mensagem": "Usuário criado com sucesso", "usuario": novo_usuario}
```

**Teste:**

a) Faça `POST /usuarios` com `{"nome": "Ana", "email": "ana@exemplo.com"}`. Qual o status retornado?

b) Repita exatamente o mesmo request. Qual o status desta vez? Qual a mensagem?

c) Por que usamos `response.status_code = status.HTTP_200_OK` dentro da função, em vez de simplesmente usar `status_code=200` no decorador?

**Resposta para c):** O `status_code` no decorador é estático — define o valor padrão para todos os casos. O objeto `Response` permite alterá-lo dinamicamente, caso a caso, dentro da lógica da função.

---

## Exercício 5 — Respostas de Erro Estruturadas (M03-LO04)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária a Avançada

Implemente um endpoint `DELETE /usuarios/{email}` que:
- Retorna `204 No Content` se o usuário foi deletado com sucesso.
- Retorna um erro `404` com um corpo JSON estruturado (não o padrão do FastAPI) quando o usuário não existe.

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse

@app.delete("/usuarios/{email}", status_code=204)
def deletar_usuario(email: str):
    if email not in usuarios_db:
        return JSONResponse(
            status_code=404,
            content={
                "codigo": "USUARIO_NAO_ENCONTRADO",
                "mensagem": f"Nenhum usuário com e-mail '{email}' foi encontrado.",
                "campo": "email",
            },
        )
    del usuarios_db[email]
    return None  # 204 No Content — sem corpo de resposta
```

**Perguntas:**

a) Qual a diferença entre usar `JSONResponse(status_code=404, ...)` e `raise HTTPException(status_code=404, detail="...")`?

b) Por que o endpoint retorna `None` (sem corpo) em vez de um dicionário no caso de sucesso?

c) O que acontece se você tentar retornar `{"mensagem": "Deletado"}` em um endpoint com `status_code=204`? Teste e observe.

**Respostas:**

a) `HTTPException` usa o schema padrão `{"detail": "..."}`. `JSONResponse` permite qualquer estrutura JSON — útil quando a API tem um contrato de erros próprio.

b) HTTP 204 No Content por convenção não inclui corpo de resposta. Retornar `None` (ou um `Response()` vazio) respeita isso.

c) O FastAPI envia o corpo mesmo assim, mas clientes bem implementados devem ignorar o corpo de respostas 204. É má prática retornar corpo em 204.

---

## Exercício 6 — Desafio: Model Validator entre Campos (M03-LO02)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

Crie um modelo `ReservaCreate` para um sistema de reserva de quartos de hotel:

- `data_checkin`: string no formato `YYYY-MM-DD`
- `data_checkout`: string no formato `YYYY-MM-DD`
- `numero_hospedes`: inteiro entre 1 e 10
- `quarto_id`: inteiro positivo

Adicione um `@model_validator` que garante que `data_checkout` é posterior a `data_checkin`. Use o módulo `datetime` do Python para comparar as datas.

**Dica de código:**
```python
from datetime import date
from pydantic import model_validator

@model_validator(mode="after")
def validar_datas(self) -> "ReservaCreate":
    checkin = date.fromisoformat(self.data_checkin)
    checkout = date.fromisoformat(self.data_checkout)
    if checkout <= checkin:
        raise ValueError("data_checkout deve ser posterior a data_checkin.")
    return self
```

---

## Exercício 7 — Integração: Validação + CRUD em Memória (M03-LO01, M03-LO04)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Combine validação Pydantic com persistência simulada (dicionário em memória). Este exercício prepara o terreno para o M05, onde faremos o mesmo com banco de dados real.

```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

class TarefaCreate(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    descricao: str | None = None
    prioridade: int = Field(ge=1, le=5)

# "Banco de dados" em memória
tarefas_db: dict[int, dict] = {}
proximo_id = 1


@app.post("/tarefas", response_model=dict, status_code=201)
def criar_tarefa(tarefa: TarefaCreate):
    global proximo_id
    nova = {"id": proximo_id, **tarefa.model_dump()}
    tarefas_db[proximo_id] = nova
    proximo_id += 1
    return nova


@app.get("/tarefas/{tarefa_id}")
def get_tarefa(tarefa_id: int):
    tarefa = tarefas_db.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarefa com id {tarefa_id} não encontrada.",
        )
    return tarefa
```

**Tarefas:**

a) Crie 3 tarefas via Swagger UI com diferentes prioridades. Confirme que a validação funciona (tente criar com `prioridade: 0` ou `titulo: "AB"`).

b) Busque uma tarefa existente pelo ID. Depois busque um ID inexistente — qual o status retornado?

c) Adicione um endpoint `DELETE /tarefas/{tarefa_id}` que retorna `204` ao deletar e `404` se não existir.

**Respostas:**
- c) O endpoint DELETE deve buscar no dicionário, remover com `del tarefas_db[tarefa_id]` se existir, e retornar `None` com `status_code=204`. Se não existir, lançar `HTTPException(404)`.
