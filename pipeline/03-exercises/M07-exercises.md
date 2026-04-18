# M07 — Exercícios: Cache de Dados com Redis

**Módulo:** M07 — Cache de Dados com Redis  
**Objetivos cobertos:** M07-LO01, M07-LO02, M07-LO03, M07-LO04

---

## Exercício 1 — Configurando a Conexão com Redis (M07-LO01)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Básica

Com o Redis rodando via Docker Compose, configure o cliente Redis como dependência injetável:

```bash
uv add redis
```

Crie o arquivo `cache.py`:

```python
import redis

redis_client = redis.from_url("redis://localhost:6379", decode_responses=True)


def get_redis() -> redis.Redis:
    return redis_client
```

Teste a conexão com um script separado:

```python
# test_redis.py
from cache import redis_client

# Teste básico
redis_client.set("ping", "pong", ex=10)
resultado = redis_client.get("ping")
print(f"Redis respondeu: {resultado}")

# Verificar TTL
ttl = redis_client.ttl("ping")
print(f"TTL restante: {ttl} segundos")
```

```bash
uv run python test_redis.py
```

**Perguntas:**

a) O que acontece se você executar o script com o Redis parado (`docker compose stop redis`)? Qual exceção é lançada?

b) O que faz `decode_responses=True`? Tente remover esse parâmetro e observe o tipo do valor retornado por `redis_client.get("ping")`.

c) O que é um "pool de conexões" no contexto do Redis? Por que `redis.from_url()` é preferível a criar múltiplas instâncias de `redis.Redis()`?

**Respostas:**

a) `redis.exceptions.ConnectionError: Error 111 connecting to localhost:6379.`

b) Sem `decode_responses=True`, o Redis retorna bytes: `b"pong"` em vez de `"pong"`. Para trabalhar com JSON (strings), é mais conveniente usar `decode_responses=True`.

c) Um pool de conexões mantém um conjunto de conexões TCP abertas e reutilizáveis. `redis.from_url()` cria um cliente com pool embutido — em vez de abrir e fechar uma conexão TCP por operação, ele reutiliza conexões existentes, reduzindo latência e overhead.

---

## Exercício 2 — Implementando Cache-Aside em Endpoint de Leitura (M07-LO02)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Adicione cache ao endpoint `GET /produtos/{produto_id}`:

```python
import json
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session
import redis
from database import get_session
from cache import get_redis
from models import Produto


CACHE_TTL = 300  # 5 minutos


@app.get("/produtos/{produto_id}", response_model=Produto)
def get_produto(
    produto_id: int,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    cache_key = f"produto:{produto_id}"

    # 1. Verificar cache
    cached = redis_client.get(cache_key)
    if cached:
        print(f"[CACHE HIT] {cache_key}")
        return json.loads(cached)

    # 2. Cache miss — buscar no banco
    print(f"[CACHE MISS] {cache_key}")
    produto = session.get(Produto, produto_id)
    if produto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto com id {produto_id} não encontrado.",
        )

    # 3. Armazenar no cache
    redis_client.setex(cache_key, CACHE_TTL, produto.model_dump_json())

    return produto
```

**Tarefas:**

a) Faça `GET /produtos/1` pela primeira vez. Observe o terminal — aparece `[CACHE MISS]`?

b) Faça `GET /produtos/1` novamente. Agora aparece `[CACHE HIT]`?

c) Verifique no Redis que a chave foi criada:
```bash
docker compose exec redis redis-cli keys "produto:*"
docker compose exec redis redis-cli ttl "produto:1"
```

d) Compare o tempo de resposta entre a primeira chamada (MISS) e as subsequentes (HIT). Use o campo de tempo na aba de rede do Swagger UI ou `curl -w "%{time_total}"`.

---

## Exercício 3 — Invalidação de Cache nas Operações de Escrita (M07-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária

Implemente a invalidação de cache no endpoint `PATCH /produtos/{produto_id}`:

```python
from typing import Optional
from pydantic import BaseModel


class ProdutoUpdate(BaseModel):
    nome: Optional[str] = None
    preco: Optional[float] = None
    ativo: Optional[bool] = None


@app.patch("/produtos/{produto_id}", response_model=Produto)
def atualizar_produto(
    produto_id: int,
    update_data: ProdutoUpdate,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado.")

    dados = update_data.model_dump(exclude_unset=True)
    for campo, valor in dados.items():
        setattr(produto, campo, valor)

    session.add(produto)
    session.commit()
    session.refresh(produto)

    # Invalidar cache do produto
    cache_key = f"produto:{produto_id}"
    redis_client.delete(cache_key)
    print(f"[CACHE INVALIDATED] {cache_key}")

    return produto
```

**Tarefas:**

a) Faça `GET /produtos/1` para popular o cache.

b) Verifique que a chave existe: `docker compose exec redis redis-cli exists "produto:1"` (deve retornar `1`).

c) Faça `PATCH /produtos/1` alterando o preço.

d) Verifique que a chave foi deletada: `docker compose exec redis redis-cli exists "produto:1"` (deve retornar `0`).

e) Faça `GET /produtos/1` novamente. O cache miss acontece? O preço retornado está atualizado?

**Pergunta:** O que aconteceria se você **não** invalidasse o cache após o PATCH? O cliente que fizer `GET /produtos/1` logo após veria o preço antigo ou o novo?

**Resposta:** Veria o preço antigo — o cache stale (desatualizado) seria retornado até o TTL expirar. Isso é uma inconsistência de dados que pode causar problemas sérios em sistemas de e-commerce (ex.: cliente comprando por preço desatualizado).

---

## Exercício 4 — Invalidação em Massa com scan_iter (M07-LO03)

**Tipo:** Prático (hands-on)  
**Dificuldade:** Intermediária a Avançada

Adicione cache ao endpoint de listagem e implemente invalidação em massa:

```python
@app.get("/produtos")
def listar_produtos(
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
    offset: int = 0,
    limit: int = 10,
):
    cache_key = f"produtos:list:offset={offset}:limit={limit}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    from sqlmodel import select
    produtos = session.exec(select(Produto).offset(offset).limit(limit)).all()
    redis_client.setex(
        cache_key, 60, json.dumps([p.model_dump() for p in produtos])
    )
    return produtos


def invalidar_caches_lista(redis_client: redis.Redis):
    """Invalida todos os caches de listas de produtos."""
    chaves = list(redis_client.scan_iter("produtos:list:*"))
    if chaves:
        redis_client.delete(*chaves)
        print(f"[CACHE INVALIDATED] {len(chaves)} chaves de lista removidas")


# Adicione a chamada ao endpoint PATCH:
# invalidar_caches_lista(redis_client)
```

**Perguntas:**

a) Por que usamos `scan_iter` em vez de `keys("produtos:list:*")`?

b) O que acontece se a lista de chaves retornada por `scan_iter` for vazia? O `redis_client.delete(*chaves)` lançaria erro?

c) Com 100 combinações diferentes de `offset`/`limit` já no cache, o `scan_iter` precisaria percorrer todas as 100 chaves para deletá-las. Em escala maior (10.000 chaves), isso seria um problema?

**Respostas:**

a) `keys()` bloqueia o Redis enquanto escaneia — em produção com muitas chaves, isso pode causar lentidão para outros clientes. `scan_iter` usa o comando incremental `SCAN`, que não bloqueia.

b) Se `chaves` é lista vazia, `redis_client.delete(*[])` é `redis_client.delete()` sem argumentos, o que retorna `0` sem erro.

c) Com 10.000 chaves para percorrer, `scan_iter` ainda é seguro (não bloqueia), mas pode demorar. Em escala muito grande, prefira prefixos mais específicos ou use grupos de invalidação baseados em versão (ex.: uma chave `produtos:version` cujo valor é incrementado — e a chave do cache inclui a versão).

---

## Exercício 5 — Análise de TTL e Trade-offs (M07-LO04)

**Tipo:** Dissertativo  
**Dificuldade:** Intermediária a Avançada

Para cada cenário abaixo, indique o TTL mais adequado e justifique:

**a)** Endpoint `GET /produtos/{id}` — detalhes de um produto de e-commerce que raramente muda de preço.

**Resposta esperada:** 5-15 minutos. Produtos são relativamente estáveis; um TTL de 5 minutos é um bom equilíbrio. Se houver invalidação explícita no PATCH, pode-se usar TTL maior (30 minutos) como fallback de segurança.

**b)** Endpoint `GET /noticias` — últimas notícias de um portal de informações, atualizado a cada minuto.

**Resposta esperada:** 30-60 segundos. Dados mudam frequentemente; TTL muito longo causaria notícias desatualizadas. Se invalidação explícita não for viável, um TTL de 30s garante que o cache seja revalidado frequentemente.

**c)** Endpoint `GET /configuracoes` — configurações do sistema (tema, idioma, flags de feature) que só mudam quando um administrador altera manualmente.

**Resposta esperada:** 1-6 horas. Dados extremamente estáveis. Combine TTL longo com invalidação explícita quando o administrador salvar configurações.

**d)** Endpoint `GET /busca?q=termo` — resultado de busca textual em produtos. A mesma busca pode ser feita por muitos usuários simultâneos.

**Resposta esperada:** 1-2 minutos. Resultados de busca mudam com inserções/atualizações de produtos, mas o benefício de cachear buscas populares (ex.: "iPhone", "notebook") é enorme em picos de acesso. TTL curto garante freshness razoável.

---

## Exercício 6 — Desafio: Cache com Decorator (M07-LO02)

**Tipo:** Desafio (opcional para alunos avançados)  
**Dificuldade:** Avançada

Implemente um decorator Python reutilizável que encapsula a lógica de Cache-Aside, evitando duplicação de código em múltiplos endpoints:

```python
import json
import functools
from fastapi import Request

def cached(ttl: int = 300, key_prefix: str = "cache"):
    """
    Decorator que implementa Cache-Aside para endpoints FastAPI.
    A chave do cache é gerada a partir do prefixo + path da requisição.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Extrai a Request e redis_client dos kwargs
            request: Request = kwargs.get("request")
            redis_client = kwargs.get("redis_client")

            if request and redis_client:
                cache_key = f"{key_prefix}:{request.url.path}"
                if request.url.query:
                    cache_key += f"?{request.url.query}"

                cached_value = redis_client.get(cache_key)
                if cached_value:
                    return json.loads(cached_value)

            result = func(*args, **kwargs)

            if request and redis_client:
                redis_client.setex(cache_key, ttl, json.dumps(result))

            return result
        return wrapper
    return decorator
```

**Dica:** Para que esse decorator funcione com endpoints FastAPI, o endpoint precisa declarar `request: Request` como parâmetro. Pesquise como o `Request` do FastAPI pode ser injetado em endpoints.
