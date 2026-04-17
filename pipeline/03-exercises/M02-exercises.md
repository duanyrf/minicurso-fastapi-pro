# M02 — Exercícios: Ambiente de Desenvolvimento com UV e FastAPI

**Módulo:** M02 — Ambiente de Desenvolvimento com UV e FastAPI  
**Objetivos cobertos:** M02-LO01, M02-LO02, M02-LO03

---

## Exercício 1 — Criação do Projeto com UV (M02-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Siga os passos abaixo para criar seu primeiro projeto Python com UV:

1. Instale o UV conforme as instruções do módulo para o seu sistema operacional.
2. Verifique a instalação com `uv --version`.
3. Crie um novo projeto chamado `exercicio-fastapi`:
   ```bash
   uv init exercicio-fastapi
   cd exercicio-fastapi
   ```
4. Adicione as dependências `fastapi` e `uvicorn`:
   ```bash
   uv add fastapi uvicorn
   ```
5. Abra o arquivo `pyproject.toml` e confirme que `fastapi` e `uvicorn` aparecem na seção `[project] > dependencies`.

**Entrega:** Mostre o conteúdo do `pyproject.toml` gerado ao instrutor ou tire um screenshot.

**Critério de avaliação:** O arquivo deve conter `requires-python = ">=3.12"` e listar `fastapi` e `uvicorn` como dependências.

---

## Exercício 2 — Primeira Aplicação FastAPI (M02-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Dentro do projeto criado no Exercício 1, edite (ou crie) o arquivo `main.py` com o seguinte código:

```python
from fastapi import FastAPI

app = FastAPI(
    title="Exercício FastAPI",
    description="Minha primeira API com FastAPI e UV",
    version="1.0.0",
)


@app.get("/")
def root():
    """Endpoint de boas-vindas."""
    return {"mensagem": "Olá, FastAPI!"}


@app.get("/sobre")
def sobre():
    """Informações sobre esta API."""
    return {
        "nome": "Exercício FastAPI",
        "versao": "1.0.0",
        "autor": "Seu Nome Aqui",
    }
```

Execute a aplicação:
```bash
uv run uvicorn main:app --reload
```

**Perguntas para reflexão:**

a) O que acontece se você alterar o texto de retorno do endpoint `/` enquanto o servidor está rodando com `--reload`? Você precisa reiniciar o servidor?

b) O que o parâmetro `--reload` faz? Por que ele não deve ser usado em produção?

c) O que acontece se você tentar acessar uma rota que não existe, como `http://127.0.0.1:8000/inexistente`? Qual código de status é retornado?

**Respostas esperadas:**

a) Com `--reload`, o Uvicorn detecta a mudança no arquivo e reinicia automaticamente — você não precisa parar e reiniciar manualmente.

b) `--reload` ativa o "hot-reload": o servidor monitora os arquivos do projeto e reinicia quando detecta alterações. Em produção, isso tem overhead desnecessário e pode causar instabilidade.

c) O FastAPI retorna `404 Not Found` com a mensagem `{"detail": "Not Found"}`.

---

## Exercício 3 — Explorando a Documentação Automática (M02-LO03)

**Tipo:** Exploração guiada  
**Dificuldade:** Básica

Com o servidor do Exercício 2 rodando, acesse os seguintes endereços e responda:

**a)** Acesse `http://127.0.0.1:8000/docs`.
- Quantos endpoints aparecem listados?
- Clique em `GET /sobre`, depois em "Try it out" e "Execute". Qual foi o response body retornado?
- Qual foi o código de status retornado?

**b)** Acesse `http://127.0.0.1:8000/redoc`.
- Qual a diferença visual entre o Swagger UI (`/docs`) e o ReDoc (`/redoc`)?
- Em qual situação você preferiria usar o ReDoc?

**c)** Acesse `http://127.0.0.1:8000/openapi.json`.
- O que é esse arquivo JSON? Para que ele serve?
- Consegue identificar onde aparecem os dois endpoints que você criou?

---

## Exercício 4 — Adicionando Endpoints com Parâmetros de Path (M02-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Adicione ao `main.py` os seguintes endpoints:

```python
@app.get("/usuarios/{usuario_id}")
def get_usuario(usuario_id: int):
    """Retorna informações de um usuário pelo ID."""
    # Simulando dados (sem banco de dados por enquanto)
    usuarios_mockados = {
        1: {"id": 1, "nome": "Ana Silva", "email": "ana@exemplo.com"},
        2: {"id": 2, "nome": "Bruno Costa", "email": "bruno@exemplo.com"},
    }
    usuario = usuarios_mockados.get(usuario_id)
    if usuario is None:
        return {"erro": "Usuário não encontrado"}
    return usuario


@app.get("/usuarios/{usuario_id}/posts")
def get_posts_do_usuario(usuario_id: int):
    """Lista os posts de um usuário específico."""
    return {
        "usuario_id": usuario_id,
        "posts": [
            {"id": 101, "titulo": "Primeiro Post"},
            {"id": 102, "titulo": "Segundo Post"},
        ],
    }
```

**Tarefas:**

a) Acesse `http://127.0.0.1:8000/usuarios/1` — qual resposta foi retornada?

b) Acesse `http://127.0.0.1:8000/usuarios/99` — o que aconteceu? O código de status está correto? (Dica: pense em qual código deveria ser retornado para um recurso não encontrado.)

c) O que acontece se você acessar `http://127.0.0.1:8000/usuarios/abc`? Por quê?

**Respostas esperadas:**

a) `{"id": 1, "nome": "Ana Silva", "email": "ana@exemplo.com"}`

b) Retornou `{"erro": "Usuário não encontrado"}` com status `200`. Isso está semanticamente errado — o correto seria retornar `404`. Corrigiremos isso no módulo sobre controle de status HTTP (M03).

c) O FastAPI retorna `422 Unprocessable Entity` — porque `usuario_id` foi declarado como `int`, e `abc` não pode ser convertido para inteiro. O FastAPI valida o tipo automaticamente.

---

## Exercício 5 — Desafio: Estruturando Melhor o Projeto (M02-LO01, M02-LO02)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

O UV suporta a estrutura de pacote Python. Reorganize o projeto para:

1. Criar um diretório `src/minha_api/` com um `__init__.py`.
2. Mover o `main.py` para `src/minha_api/main.py`.
3. Ajustar o `pyproject.toml` para reconhecer o pacote em `src/`.
4. Executar o servidor com o novo caminho: `uv run uvicorn src.minha_api.main:app --reload`.

**Dica:** Pesquise sobre `[tool.uv] > package = true` e `[project] > packages` no `pyproject.toml` ou simplesmente adicione o diretório `src` ao `PYTHONPATH`.

Esse exercício simula como projetos reais de médio/grande porte organizam o código Python.
