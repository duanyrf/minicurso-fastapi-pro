# M02 — Roteiro de Slides: Ambiente de Desenvolvimento com UV e FastAPI

**Módulo:** M02  
**Duração estimada:** 15 minutos  
**Total de slides:** 10

> **Nota de convenção:** Por convenção, código Python neste curso usa nomes de variáveis em inglês. Comentários e descrições pedagógicas serão em português.

---

## Slide 1 — Capa

**Título:** Configurando o Ambiente com UV e FastAPI  
**Subtítulo:** Do zero a uma API rodando em minutos

**Fala do instrutor:**
"Neste módulo vamos colocar a mão na massa. Vamos instalar o UV, criar um projeto Python, adicionar o FastAPI e ter uma API rodando no seu computador antes de acabar essa aula. Se você nunca instalou o UV antes, não se preocupe — é simples e rápido."

---

## Slide 2 — Por que UV?

**Título:** O problema do ambiente Python tradicional

**Conteúdo visual:** Duas colunas:

**Jeito antigo:**
```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi
pip freeze > requirements.txt
```

**Com UV:**
```bash
uv init minha-api
uv add fastapi uvicorn
```

**Destaque:** "10-100x mais rápido que pip na resolução de dependências"

**Fala do instrutor:**
"Quem já sofreu com `requirements.txt` desatualizado, conflitos de versão ou esqueceu de ativar o venv antes de instalar um pacote — levanta a mão. O UV resolve todos esses problemas. É um único binário escrito em Rust que gerencia projetos, ambientes virtuais e dependências. Pensa nele como o npm do Python."

---

## Slide 3 — Instalando o UV

**Título:** Instalando o UV

**Conteúdo visual:**

**Linux / macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verificação:**
```bash
uv --version
```

**Fala do instrutor:**
"Escolha o comando para o seu sistema operacional e execute no terminal. Pode levar alguns segundos. Após instalar, feche e reabra o terminal — isso garante que o PATH seja atualizado. Confirme com `uv --version`. Quem está com problema na instalação, me chame no chat."

*[Pausa para a turma instalar — ~1 minuto]*

---

## Slide 4 — Criando o Projeto

**Título:** Criando um projeto com UV

**Conteúdo visual:**

```bash
uv init minha-api
cd minha-api
```

**Estrutura criada:**
```
minha-api/
├── .venv/          ← virtualenv automático
├── pyproject.toml  ← configuração do projeto
├── README.md
└── main.py
```

**Fala do instrutor:**
"O `uv init` cria toda a estrutura do projeto, incluindo o virtualenv automaticamente. Não precisa de `python -m venv` manual. O `pyproject.toml` é o coração do projeto — ele vai conter o nome, versão e todas as dependências."

---

## Slide 5 — Adicionando FastAPI

**Título:** Instalando FastAPI e Uvicorn

**Conteúdo visual:**

```bash
uv add fastapi uvicorn
```

**O que isso faz:**
1. Resolve versões compatíveis de `fastapi` e `uvicorn`
2. Atualiza o `pyproject.toml`
3. Instala no `.venv` local

```toml
[project]
dependencies = [
    "fastapi>=0.115.0",
    "uvicorn>=0.32.0",
]
```

**Fala do instrutor:**
"Um único comando. Compare com o pip: `pip install fastapi uvicorn && pip freeze > requirements.txt`. Com UV, o arquivo de lock é gerado automaticamente — versões exatas, reproduzíveis em qualquer máquina."

---

## Slide 6 — A Aplicação Mínima

**Título:** Código mínimo de uma API FastAPI

**Conteúdo visual:**

```python
from fastapi import FastAPI

app = FastAPI(
    title="Minha API",
    version="0.1.0",
)

@app.get("/")
def root():
    return {"message": "API funcionando!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
```

**Fala do instrutor:**
"Isso é tudo que você precisa para ter uma API funcionando. `FastAPI()` cria a aplicação. `@app.get("/")` registra um endpoint GET na rota `/`. O dicionário retornado é automaticamente convertido para JSON — sem `json.dumps()`, sem imports extras. A docstring de cada função vira a descrição do endpoint na documentação automática."

---

## Slide 7 — Executando a API

**Título:** Rodando o servidor de desenvolvimento

**Conteúdo visual:**

```bash
uv run uvicorn main:app --reload
```

**Explicação dos parâmetros:**
- `main:app` → arquivo `main.py`, variável `app`
- `--reload` → hot-reload ao salvar arquivos

**Terminal esperado:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Aviso:**
> --reload é apenas para desenvolvimento! Nunca em produção.

**Nota:**
> O Uvicorn é o servidor ASGI mais popular, mas existem alternativas como [Hypercorn](https://github.com/pgjones/hypercorn) e [Granian](https://github.com/emmett-framework/granian) que podem ser preferidas em certos contextos (ex.: Granian para performance, Hypercorn para HTTP/2).

**Nota:**
> O Uvicorn é o servidor ASGI mais popular, mas existem alternativas como [Hypercorn](https://github.com/pgjones/hypercorn) e [Granian](https://github.com/emmett-framework/granian) que podem ser preferidas em certos contextos (ex.: Granian para performance, Hypercorn para HTTP/2).

**Fala do instrutor:**
"O `uv run` executa o comando no contexto do virtualenv do projeto sem precisar ativá-lo manualmente. O `--reload` é mágico durante desenvolvimento — salva o arquivo, a API reinicia sozinha. Em produção, use `uvicorn main:app --workers 4` ou um gerenciador como Gunicorn."

---

## Slide 8 — Documentação Automática: Swagger UI

**Título:** Documentação gerada automaticamente

**Conteúdo visual:**
- Screenshot ou mock do Swagger UI em `/docs`
- Seta apontando para a URL: `http://127.0.0.1:8000/docs`

**Pontos:**
- Gerada automaticamente a partir do código
- Permite testar endpoints sem Postman/curl
- Inclui schemas de entrada e saída

**Fala do instrutor:**
"Acesse `localhost:8000/docs`. O FastAPI gerou essa documentação interativa a partir do seu código — sem nenhuma configuração extra. Você pode expandir qualquer endpoint, clicar em 'Try it out' e enviar uma requisição real. Durante o curso, vamos usar muito o Swagger para testar nossas APIs."

---

## Slide 9 — Swagger vs ReDoc vs OpenAPI JSON

**Título:** Três faces da mesma documentação

**Conteúdo visual:** Três cartões:

**`/docs` — Swagger UI**
- Interativo
- Teste de endpoints
- Ideal para desenvolvimento

**`/redoc` — ReDoc**
- Estético, limpo
- Referência de API
- Ideal para compartilhar

**`/openapi.json` — Schema**
- JSON puro OpenAPI 3.x
- Importável em Postman, Insomnia
- Gerador de clientes

**Fala do instrutor:**
"Todos os três leem o mesmo arquivo JSON gerado pelo FastAPI. O `/openapi.json` é o padrão da indústria — qualquer ferramenta que suporte OpenAPI consegue importar sua API. Isso significa que documentação bem escrita no código vira automaticamente docs, testes e até clientes gerados automaticamente."

---

## Slide 10 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- `uv init` cria projeto + virtualenv automaticamente
- `uv add` instala dependências e atualiza `pyproject.toml`
- FastAPI mínimo: instância `FastAPI()` + endpoints decorados
- `uv run uvicorn main:app --reload` para desenvolvimento
- Documentação interativa em `/docs` sem configuração

**Próximo módulo:**
> M03: Validação de dados com Pydantic e controle de status HTTP

**Fala do instrutor:**
"Agora que todos têm o ambiente rodando, vamos evoluir. No próximo módulo, aprenderemos a validar os dados que chegam nos endpoints — porque confiar cegamente nos dados do cliente é pedir problema. Quem conseguiu rodar a API e acessar o `/docs`?"

*[Verificar com a turma se todos conseguiram]*
