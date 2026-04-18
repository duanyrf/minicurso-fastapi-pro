# M02 — Ambiente de Desenvolvimento com UV e FastAPI

**Duração estimada:** 15 minutos  
**Pré-requisitos:** M01 — Fundamentos de APIs Web Backend e REST  
**Objetivos de aprendizagem:** M02-LO01, M02-LO02, M02-LO03

---

## 1. Por que o UV?

Quem já trabalhou com Python sabe que gerenciar ambientes virtuais e dependências pode ser doloroso. O fluxo clássico envolve `python -m venv`, `pip install`, `requirements.txt` gerado manualmente — e ainda assim é fácil quebrar o ambiente ou ter conflitos de versão.

O **UV** é uma ferramenta desenvolvida pela Astral (os mesmos criadores do linter Ruff) que resolve isso de forma elegante. Escrito em Rust, o UV é extremamente rápido e serve como **gerenciador de projetos, ambientes virtuais e dependências**, tudo em um único binário. Pensa nele como o `npm` ou o `cargo` do mundo Python.

### Por que não só usar pip/venv?

- O UV cria e gerencia o virtualenv automaticamente, sem passos manuais.
- A resolução de dependências é muito mais rápida (benchmarks mostram 10-100x comparado ao pip).
- O arquivo `pyproject.toml` centraliza toda a configuração do projeto.
- Suporte nativo a workspaces (monorepos Python).

---

## 2. Instalando o UV

A forma recomendada de instalar o UV é via script oficial, que não requer Python preinstalado:

**Linux / macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

> **Dica:** Se você não está familiarizado com o terminal, consulte o [guia de introdução ao terminal para Windows](https://learn.microsoft.com/pt-br/windows/terminal/) antes de prosseguir.

Após a instalação, feche e reabra o terminal, e verifique:

```bash
uv --version
# uv 0.5.x (ou superior)
```

Documentação oficial: https://docs.astral.sh/uv/

---

## 3. Criando um Novo Projeto

Com o UV instalado, criar um projeto Python é simples:

```bash
uv init minha-api
cd minha-api
```

O UV cria a seguinte estrutura:

```
minha-api/
├── .venv/              ← virtualenv criado automaticamente
├── pyproject.toml      ← configuração do projeto e dependências
├── README.md
└── main.py             ← ponto de entrada padrão (pode ser renomeado)
```

O arquivo `pyproject.toml` já está configurado com o nome do projeto, versão e compatibilidade Python. O virtualenv `.venv` é criado automaticamente dentro do diretório do projeto.

### Comandos UV essenciais

| Comando | Descrição |
|---|---|
| `uv init <nome>` | Cria um novo projeto |
| `uv add <pacote>` | Adiciona uma dependência ao projeto |
| `uv remove <pacote>` | Remove uma dependência |
| `uv sync` | Sincroniza o ambiente com as dependências declaradas |
| `uv run <comando>` | Executa um comando no contexto do virtualenv do projeto |
| `uv lock` | Gera/atualiza o arquivo de lock (`uv.lock`) |

---

## 4. Adicionando FastAPI ao Projeto

FastAPI precisa de um servidor ASGI para rodar. A combinação mais comum é **FastAPI + Uvicorn**:

```bash
uv add fastapi uvicorn
```

O UV automaticamente:
1. Resolve as versões compatíveis de `fastapi` e `uvicorn`.
2. Atualiza o `pyproject.toml` com as novas dependências.
3. Instala os pacotes no `.venv` local.

Você pode verificar o que foi adicionado no `pyproject.toml`:

```toml
[project]
name = "minha-api"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "fastapi>=0.115.0",
    "uvicorn>=0.32.0",
]
```

---

## 5. Criando a Aplicação FastAPI Básica

Crie (ou edite) o arquivo `main.py` com o seguinte conteúdo:

```python
from fastapi import FastAPI

app = FastAPI(
    title="Minha API",
    description="Uma API de exemplo com FastAPI",
    version="0.1.0",
)


@app.get("/")
def root():
    """Endpoint raiz — verifica se a API está online."""
    return {"message": "API funcionando!"}


@app.get("/health")
def health_check():
    """Endpoint de verificação de saúde da aplicação."""
    return {"status": "ok"}
```

Vamos entender cada parte:

- **`FastAPI()`**: cria a instância da aplicação. Os parâmetros `title`, `description` e `version` aparecem automaticamente na documentação interativa.
- **`@app.get("/")`**: decorador que registra a função como um endpoint HTTP GET na rota `/`.
- O valor retornado pela função (um dicionário Python) é automaticamente convertido para JSON pelo FastAPI.
- Docstrings das funções se tornam descrições dos endpoints na documentação.

---

## 6. Executando a Aplicação

Com o UV, não é necessário ativar o virtualenv manualmente:

```bash
uv run uvicorn main:app --reload
```

- `main:app` → arquivo `main.py`, variável `app` (a instância FastAPI).
- `--reload` → reinicia o servidor automaticamente ao detectar mudanças no código. **Use apenas em desenvolvimento!**

Você verá uma saída similar a:

```
INFO:     Will watch for changes in these directories: ['/caminho/para/minha-api']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## 7. Explorando a Documentação Interativa

Uma das funcionalidades mais poderosas do FastAPI é a **geração automática de documentação interativa** a partir do código. Assim que o servidor está rodando, você tem acesso a:

### Swagger UI
Acesse: `http://127.0.0.1:8000/docs`

A Swagger UI exibe todos os endpoints registrados, permite enviar requisições diretamente pelo navegador e mostra os schemas de entrada e saída. É a ferramenta de teste mais usada durante o desenvolvimento.

### ReDoc
Acesse: `http://127.0.0.1:8000/redoc`

O ReDoc oferece uma visualização mais limpa e estilo "documentação de referência". Ideal para compartilhar com consumidores da API.

### OpenAPI Schema (JSON)
Acesse: `http://127.0.0.1:8000/openapi.json`

O FastAPI gera automaticamente o schema OpenAPI 3.x da sua API. Esse JSON pode ser importado em ferramentas como Postman, Insomnia, ou usado para geração de clientes em outras linguagens.

> **Dica prática:** durante o desenvolvimento, mantenha o Swagger UI aberto no navegador. Cada endpoint que você criar aparece ali imediatamente (graças ao `--reload`), pronto para testar — sem precisar de Postman ou curl.

---

## 8. Testando os Endpoints

Você pode testar os endpoints de diferentes formas:

**Via Swagger UI** (recomendado para iniciantes): clique em um endpoint, depois em "Try it out" e "Execute".

**Via curl** (terminal):
```bash
curl http://127.0.0.1:8000/
# {"message":"API funcionando!"}

curl http://127.0.0.1:8000/health
# {"status":"ok"}
```

**Via Python com httpx:**
```python
import httpx

response = httpx.get("http://127.0.0.1:8000/")
print(response.json())  # {'message': 'API funcionando!'}
```

---

## Resumo do Módulo

- O UV é o gerenciador de projetos e dependências moderno para Python — mais rápido e conveniente que pip+venv.
- `uv init` cria a estrutura do projeto com virtualenv automático; `uv add` instala dependências.
- Uma aplicação FastAPI mínima precisa de uma instância `FastAPI()` e ao menos um endpoint decorado.
- `uv run uvicorn main:app --reload` inicia o servidor de desenvolvimento com hot-reload.
- O FastAPI gera documentação interativa (Swagger UI em `/docs`, ReDoc em `/redoc`) automaticamente a partir do código.
