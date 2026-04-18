# M03 — Validação de Dados com Pydantic e Controle de Status HTTP

**Duração estimada:** 30 minutos  
**Pré-requisitos:** M02 — Ambiente de Desenvolvimento com UV e FastAPI  
**Objetivos de aprendizagem:** M03-LO01, M03-LO02, M03-LO03, M03-LO04

---

## 1. Por que Validar Dados de Entrada?

Toda API recebe dados de fora — de clientes, aplicativos mobile, outros serviços. Esses dados podem vir incompletos, com tipos errados, com valores fora do esperado. Se você não validar antes de processar, abre brechas para:

- Erros de runtime difíceis de rastrear.
- Dados inválidos sendo persistidos no banco.
- Vulnerabilidades de segurança.

O FastAPI integra-se nativamente com o **Pydantic**, que transforma validação de dados em algo declarativo e elegante. Você define a estrutura esperada com uma classe Python, e o Pydantic (e o FastAPI) fazem o resto.

---

## 2. Modelos Pydantic com BaseModel

O Pydantic usa classes Python com anotações de tipo para definir schemas de validação. Instale o Pydantic (já vem como dependência do FastAPI):

```python
from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    preco: float
    estoque: int
    ativo: bool = True  # campo com valor padrão
```

Quando este modelo é usado como tipo de parâmetro de um endpoint FastAPI, o framework:
1. Lê o corpo JSON da requisição.
2. Tenta converter e validar os campos segundo os tipos declarados.
3. Se a validação falhar, retorna automaticamente um `422 Unprocessable Entity` com detalhes do erro.
4. Se a validação passar, a função recebe um objeto Python `ProdutoCreate` já validado.

### Usando o modelo no endpoint

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ProdutoCreate(BaseModel):
    nome: str
    preco: float
    estoque: int
    ativo: bool = True


@app.post("/produtos", status_code=201)
def criar_produto(produto: ProdutoCreate):
    # 'produto' já está validado quando chega aqui
    return {
        "mensagem": "Produto criado com sucesso",
        "produto": produto.model_dump(),
    }
```

Se o cliente enviar `{"nome": "Teclado", "preco": "não é um número", "estoque": 10}`, o FastAPI retorna automaticamente:

```json
{
  "detail": [
    {
      "type": "float_parsing",
      "loc": ["body", "preco"],
      "msg": "Input should be a valid number, unable to parse string as a number",
      "input": "não é um número"
    }
  ]
}
```

---

## 3. Validação Avançada com Field

O `Field` do Pydantic permite adicionar restrições e metadados aos campos:

```python
from pydantic import BaseModel, Field

class ProdutoCreate(BaseModel):
    nome: str = Field(
        min_length=2,
        max_length=100,
        description="Nome do produto"
    )
    preco: float = Field(
        gt=0,           # greater than — preço deve ser > 0
        description="Preço em reais"
    )
    estoque: int = Field(
        ge=0,           # greater than or equal — estoque >= 0
        description="Quantidade em estoque"
    )
    categoria: str = Field(
        default="geral",
        pattern=r"^[a-z_]+$",  # apenas letras minúsculas e underscore
        description="Categoria do produto"
    )
```

Parâmetros de validação úteis do `Field`:

| Parâmetro | Tipo | Significado |
|---|---|---|
| `min_length` | str | Comprimento mínimo |
| `max_length` | str | Comprimento máximo |
| `gt` | number | Maior que (strictly greater than) |
| `ge` | number | Maior ou igual (greater than or equal) |
| `lt` | number | Menor que (strictly less than) |
| `le` | number | Menor ou igual (less than or equal) |
| `pattern` | str | Expressão regular que o valor deve respeitar |
| `default` | qualquer | Valor padrão se o campo não for enviado |
| `description` | str | Aparece na documentação OpenAPI |
| `examples` | list | Exemplos para a documentação |

---

## 4. Validadores Personalizados

Às vezes, as restrições simples do `Field` não são suficientes. O Pydantic permite criar validadores customizados com os decoradores `@field_validator` e `@model_validator`.

### @field_validator — Valida um campo específico

```python
from pydantic import BaseModel, Field, field_validator

class UsuarioCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=80)
    email: str
    senha: str = Field(min_length=8)

    @field_validator("email")
    @classmethod
    def validar_email_dominio(cls, v: str) -> str:
        """Garante que o e-mail é de um domínio permitido."""
        dominios_permitidos = ["gmail.com", "outlook.com", "empresa.com.br"]
        dominio = v.split("@")[-1]
        if dominio not in dominios_permitidos:
            raise ValueError(f"Domínio '{dominio}' não é permitido.")
        return v.lower()  # normaliza para minúsculas

    @field_validator("senha")
    @classmethod
    def validar_forca_senha(cls, v: str) -> str:
        """Garante que a senha tem ao menos um número e uma letra maiúscula."""
        if not any(c.isdigit() for c in v):
            raise ValueError("A senha deve conter ao menos um número.")
        if not any(c.isupper() for c in v):
            raise ValueError("A senha deve conter ao menos uma letra maiúscula.")
        return v
```

### @model_validator — Valida o modelo como um todo (útil para validações entre campos)

```python
from pydantic import BaseModel, model_validator

class EventoCreate(BaseModel):
    data_inicio: str
    data_fim: str
    titulo: str

    @model_validator(mode="after")
    def validar_datas(self) -> "EventoCreate":
        """Garante que data_fim é posterior a data_inicio."""
        if self.data_fim <= self.data_inicio:
            raise ValueError("data_fim deve ser posterior a data_inicio.")
        return self
```

> **Dica:** Use `mode="after"` quando precisar acessar os valores já validados e convertidos. Use `mode="before"` quando precisar manipular os dados brutos antes da validação de tipos.

---

## 5. Modelos de Resposta com response_model

Além de validar a entrada, o Pydantic também pode validar e filtrar a **saída** dos endpoints. Isso é especialmente útil para garantir que campos sensíveis (como senhas) nunca apareçam nas respostas.

```python
class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str  # campo sensível

class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    # 'senha' intencionalmente ausente

@app.post("/usuarios", response_model=UsuarioResponse, status_code=201)
def criar_usuario(usuario: UsuarioCreate):
    # Simula a criação com ID gerado
    novo_usuario = {"id": 1, **usuario.model_dump()}
    return novo_usuario  # 'senha' está aqui, mas será filtrada pelo response_model
```

O FastAPI usa o `response_model` para:
1. Filtrar campos que não estão no modelo de resposta.
2. Validar que a resposta tem a estrutura correta.
3. Gerar a documentação do schema de resposta no OpenAPI.

---

## 6. Controlando o Código de Status HTTP

### Definindo o status padrão de um endpoint

O parâmetro `status_code` do decorador define o código retornado em caso de sucesso:

```python
@app.post("/produtos", status_code=201)   # 201 Created
def criar_produto(produto: ProdutoCreate):
    ...

@app.delete("/produtos/{id}", status_code=204)  # 204 No Content
def deletar_produto(id: int):
    ...
```

Você também pode usar as constantes do módulo `status` do FastAPI para deixar o código mais legível:

```python
from fastapi import FastAPI, status

@app.post("/produtos", status_code=status.HTTP_201_CREATED)
def criar_produto(produto: ProdutoCreate):
    ...
```

### Retornando um status diferente dinamicamente com Response

E se a criação de um produto precisar retornar `200` quando o produto já existe (em vez de criar duplicata) e `201` quando é novo? Para isso, injete o objeto `Response` como parâmetro do endpoint:

```python
from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

# Simulando um "banco de dados" em memória
produtos_db: dict[int, dict] = {}
proximo_id = 1

class ProdutoCreate(BaseModel):
    nome: str
    preco: float


@app.post("/produtos", status_code=status.HTTP_201_CREATED)
def criar_ou_atualizar_produto(produto: ProdutoCreate, response: Response):
    global proximo_id

    # Verifica se produto com mesmo nome já existe
    for produto_existente in produtos_db.values():
        if produto_existente["nome"] == produto.nome:
            # Produto já existe — retorna 200 em vez de 201
            response.status_code = status.HTTP_200_OK
            return {"mensagem": "Produto já existe", "produto": produto_existente}

    # Novo produto — cria e retorna 201 (o padrão do decorator)
    novo_produto = {"id": proximo_id, **produto.model_dump()}
    produtos_db[proximo_id] = novo_produto
    proximo_id += 1
    return {"mensagem": "Produto criado", "produto": novo_produto}
```

> **Como funciona:** O FastAPI injeta automaticamente o objeto `Response` quando você o declara como parâmetro da função. Modificar `response.status_code` antes de retornar altera o status da resposta HTTP — o corpo retornado pela função não muda.

---

## 7. Retornando Erros Estruturados com JSONResponse e HTTPException

### HTTPException — a forma idiomática

Para retornar erros com corpo padrão `{"detail": "..."}`, use `HTTPException`:

```python
from fastapi import FastAPI, HTTPException, status

@app.get("/produtos/{produto_id}")
def get_produto(produto_id: int):
    produto = produtos_db.get(produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )
    return produto
```

### JSONResponse — para erros com corpo personalizado

Quando você precisa de uma estrutura de erro diferente de `{"detail": "..."}`:

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

class ErroResponse(BaseModel):
    codigo: str
    mensagem: str
    campo: str | None = None

@app.post("/usuarios")
def criar_usuario(usuario: UsuarioCreate):
    # Verifica e-mail duplicado
    # Em produção, esta função verificaria no banco de dados
    if email_ja_cadastrado(usuario.email):
        return JSONResponse(
            status_code=409,
            content=ErroResponse(
                codigo="EMAIL_DUPLICADO",
                mensagem="Este e-mail já está cadastrado no sistema.",
                campo="email",
            ).model_dump(),
        )
    # ...resto da lógica
```

> **Quando usar cada um:**
> - `HTTPException`: para erros simples e padrão — é o mais comum no dia a dia.
> - `JSONResponse`: quando você precisa de uma estrutura de erro customizada para contratos de API específicos.
> - `Response` com `status_code`: quando precisa variar o status de **respostas de sucesso** (não erros).

---

## Resumo do Módulo

- Modelos Pydantic (`BaseModel`) definem e validam a estrutura dos dados de entrada.
- `Field` adiciona restrições (tamanho, faixa numérica, regex) e metadados aos campos.
- `@field_validator` e `@model_validator` permitem validações customizadas complexas.
- `response_model` filtra e valida a saída, evitando vazar dados sensíveis.
- O parâmetro `status_code` no decorador define o status de sucesso padrão.
- O objeto `Response` injetado como dependência permite alterar o status dinamicamente.
- `HTTPException` é a forma idiomática de retornar erros; `JSONResponse` é usado para estruturas customizadas.
