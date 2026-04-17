# M07 — Roteiro de Slides: Cache de Dados com Redis

**Módulo:** M07  
**Duração estimada:** 50 minutos  
**Total de slides:** 13

---

## Slide 1 — Capa

**Título:** Cache de Dados com Redis  
**Subtítulo:** Menos carga no banco, mais velocidade na resposta

**Fala do instrutor:**
"Imagine que seu endpoint `GET /produtos/42` é chamado 10.000 vezes por minuto. A cada chamada, o servidor consulta o banco, deserializa o resultado, serializa para JSON. Com cache, a primeira chamada faz o trabalho pesado; as 9.999 seguintes pegam o resultado pronto do Redis em menos de 1 milissegundo."

---

## Slide 2 — O que é Cache e por que Redis?

**Título:** Cache: a camada entre você e o banco

**Conteúdo visual — diagrama:**
```
[Cliente] → [FastAPI] → [Redis] → HIT: resposta imediata
                     ↘ MISS: [PostgreSQL] → armazena no Redis
```

**Por que Redis?**
- Banco de dados em memória (RAM) — muito mais rápido que disco
- Operações GET/SET em < 1ms
- TTL (expiração automática) nativo
- Estruturas de dados ricas (strings, hashes, lists, sets...)
- Amplamente usado na indústria

**Fala do instrutor:**
"Redis é um banco de dados em memória — ao contrário do PostgreSQL que persiste em disco. Por isso é muito mais rápido para leituras. Ele não substitui o PostgreSQL — é complementar. O banco de verdade ainda armazena os dados de forma persistente; o Redis guarda cópias temporárias dos dados mais acessados."

---

## Slide 3 — Instalação e Configuração

**Título:** Conectando ao Redis no FastAPI

**Conteúdo visual:**

```bash
uv add redis
```

```python
# cache.py
import redis

redis_client = redis.from_url(
    "redis://localhost:6379",
    decode_responses=True  # string em vez de bytes
)

def get_redis() -> redis.Redis:
    return redis_client
```

**Destaque:**
> `decode_responses=True` → strings Python, não bytes

**Fala do instrutor:**
"O `redis.from_url` cria um cliente com pool de conexões interno — sem precisar criar uma nova conexão TCP por operação. O `decode_responses=True` faz o Redis retornar strings Python em vez de bytes, o que é essencial para trabalhar com JSON."

---

## Slide 4 — O Padrão Cache-Aside

**Título:** Cache-Aside (Lazy Loading)

**Conteúdo visual — fluxograma:**

```
Requisição chega
       ↓
Verificar cache (Redis)
       ↓
    HIT? ──────────────► Retornar dado do cache
       ↓ (MISS)
Buscar no banco (PostgreSQL)
       ↓
Armazenar no Redis com TTL
       ↓
Retornar dado ao cliente
```

**Fala do instrutor:**
"Cache-Aside é o padrão mais comum — e o mais simples. A aplicação é responsável por consultar o cache, popular o cache e invalidar o cache. O banco nunca sabe que o cache existe. A vantagem é flexibilidade; a desvantagem é que você precisa implementar essa lógica em cada endpoint que quiser cachear."

---

## Slide 5 — Implementação: Cache HIT e MISS

**Título:** Cache-Aside na prática

**Conteúdo visual:**

```python
import json
CACHE_TTL = 300  # 5 minutos

@app.get("/produtos/{produto_id}")
def get_produto(
    produto_id: int,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    cache_key = f"produto:{produto_id}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)  # ← CACHE HIT

    produto = session.get(Produto, produto_id)
    if not produto:
        raise HTTPException(status_code=404, ...)

    redis_client.setex(              # ← SET + EXpire
        cache_key,
        CACHE_TTL,
        produto.model_dump_json()
    )
    return produto
```

**Fala do instrutor:**
"O `setex` é equivalente a `SET key value EX ttl` — define o valor e o TTL em uma única operação atômica. O TTL é em segundos: `300` = 5 minutos. Após 5 minutos, o Redis apaga a chave automaticamente. Na próxima requisição, haverá um cache miss e o banco será consultado novamente."

---

## Slide 6 — Chaves de Cache Padronizadas

**Título:** Convenções para naming das chaves

**Conteúdo visual:**

```python
# Recurso individual
f"produto:{produto_id}"           # "produto:42"

# Lista com parâmetros
f"produtos:list:offset={offset}:limit={limit}"
# "produtos:list:offset=0:limit=10"

# Com filtros
f"produtos:nome={nome}:ativo={ativo}:pg={page}"

# Helper function
def make_key(resource: str, id: int | str) -> str:
    return f"{resource}:{id}"
```

**Destaque:**
> Use prefixos hierárquicos: `recurso:subtipo:id`

**Fala do instrutor:**
"Padronizar as chaves é importante para conseguir invalidar grupos de chaves depois. Com prefixos bem definidos, você pode usar `scan_iter('produto:*')` para encontrar todas as chaves de produtos. Chaves aleatórias ou inconsistentes tornam a invalidação um pesadelo."

---

## Slide 7 — Invalidação: A Parte Difícil

**Título:** Invalidar cache nas operações de escrita

**Conteúdo visual:**

```python
@app.patch("/produtos/{produto_id}")
def atualizar_produto(
    produto_id: int,
    ...
    redis_client: redis.Redis = Depends(get_redis),
):
    # ... atualiza no banco ...

    # Invalida o cache individual
    redis_client.delete(f"produto:{produto_id}")

    # Invalida caches de listas
    for key in redis_client.scan_iter("produtos:list:*"):
        redis_client.delete(key)

    return produto
```

**Fala do instrutor:**
"Atualizar sem invalidar o cache é garantia de dados desatualizados sendo retornados para os clientes. O `delete` remove a chave — a próxima leitura será um cache miss e buscará o dado atualizado no banco. O `scan_iter` com padrão invalida todas as listas em cache, porque uma atualização pode afetar qualquer lista."

---

## Slide 8 — scan_iter vs KEYS

**Título:** Por que NUNCA usar KEYS em produção

**Conteúdo visual:**

```python
# NÃO FAÇA ISSO em produção
chaves = redis_client.keys("produto:*")
# Bloqueia o Redis enquanto escaneia TODAS as chaves!

# CORRETO
for key in redis_client.scan_iter("produto:*"):
    redis_client.delete(key)
# Usa SCAN incremental — não bloqueia
```

**Comparação:**
| | `KEYS` | `scan_iter` |
|---|---|---|
| Bloqueio | Sim | Não |
| Uso em produção | Nunca | Sim |
| Performance | O(N) bloqueante | O(N) incremental |

**Fala do instrutor:**
"O comando `KEYS` no Redis bloqueia o servidor enquanto percorre todas as chaves — se você tiver 10 milhões de chaves, todos os outros clientes ficam esperando. O `SCAN` (usado pelo `scan_iter`) percorre de forma incremental, em lotes, sem bloquear. É sempre a escolha certa."

---

## Slide 9 — Estratégias de Invalidação

**Título:** Delete vs Write-Through

**Conteúdo visual:**

**Delete (invalidação):**
```python
# Após UPDATE no banco:
redis_client.delete(cache_key)
# Próxima leitura: cache miss → busca no banco
```
✓ Simples  ✓ Sempre correto  ✗ Um cache miss após a escrita

**Write-Through:**
```python
# Após UPDATE no banco:
redis_client.setex(
    cache_key, TTL, produto_atualizado.model_dump_json()
)
# Próxima leitura: cache hit imediato
```
✓ Sem cache miss após escrita  ✗ Mais complexo

**Fala do instrutor:**
"Invalidação por delete é mais simples e mais segura — há um pequeno custo (uma query ao banco na próxima leitura), mas o dado nunca fica desatualizado. Write-through é mais sofisticado — mantém o cache sempre fresco, mas exige que você serialize e grave no Redis logo após cada escrita. Para a maioria dos casos, delete é suficiente."

---

## Slide 10 — TTL: Consistência vs Performance

**Título:** Estratégias de TTL

**Conteúdo visual:**

| Tipo de dado | TTL recomendado |
|---|---|
| Detalhes de produto | 5–15 min |
| Lista de produtos | 1–5 min |
| Configurações do sistema | 1–6 horas |
| Resultados de busca | 1–2 min |
| Dados de sessão | 15–60 min |

**Trade-off:**
```
TTL longo  → mais performance, dado pode ficar desatualizado
TTL curto  → dado mais fresco, mais queries no banco
TTL + invalidação → melhor dos dois mundos ✓
```

**Fala do instrutor:**
"O TTL é o seu seguro — mesmo que a invalidação falhe por algum bug, o cache vai expirar em algum momento. Comece com TTLs conservadores (5 minutos para a maioria dos dados) e ajuste com base em métricas reais. A combinação ideal é: TTL moderado + invalidação explícita nas escritas."

---

## Slide 11 — Cacheando Listas

**Título:** Cuidados ao cachear coleções

**Conteúdo visual:**

```python
@app.get("/produtos")
def listar_produtos(
    nome: str | None = None,
    ativo: bool | None = True,
    offset: int = 0, limit: int = 10,
    session: Session = Depends(get_session),
    redis_client: redis.Redis = Depends(get_redis),
):
    # Chave inclui TODOS os parâmetros
    cache_key = (f"produtos:list:nome={nome}:"
                 f"ativo={ativo}:offset={offset}:"
                 f"limit={limit}")
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    # ... query no banco e cache com TTL menor (60s)
```

**Alerta:**
> Listas podem gerar muitas chaves únicas. Use TTL curto (60s) para listas.

**Fala do instrutor:**
"Cachear listas é mais complexo que cachear itens individuais. A chave precisa refletir todos os parâmetros de filtro e paginação — se não, usuários com filtros diferentes recebem a mesma resposta cacheada. E como listas mudam com qualquer inserção, use TTL menor para elas."

---

## Slide 12 — Estrutura do Projeto

**Título:** Organização final do projeto

**Conteúdo visual:**

```
minha-api/
├── docker-compose.yml
├── pyproject.toml
├── main.py          ← endpoints com cache
├── database.py      ← engine e sessão PostgreSQL
├── cache.py         ← cliente Redis e get_redis
└── models.py        ← modelos SQLModel
```

**Fluxo de uma requisição GET:**
```
Request → FastAPI → Redis?
           → HIT: retorna JSON
           → MISS: PostgreSQL → Redis (TTL) → retorna
```

**Fala do instrutor:**
"O `cache.py` é responsável por toda a configuração Redis. Os endpoints injetam tanto a `Session` do banco quanto o `redis_client` via `Depends`. A separação de responsabilidades fica clara: `database.py` cuida da persistência, `cache.py` cuida da performance."

---

## Slide 13 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- Cache Redis reduz carga no banco e latência nas leituras
- Padrão Cache-Aside: verificar → miss → banco → armazenar com TTL
- `redis.from_url()` com pool de conexões; injetar via `Depends(get_redis)`
- Invalidar cache nos endpoints de escrita (POST, PUT, PATCH, DELETE)
- `scan_iter` para invalidação em massa (nunca `KEYS` em produção)
- TTL + invalidação explícita = melhor equilíbrio consistência/performance

**Próximo módulo (extra):**
> M08: Scalar UI — documentação mais bonita para sua API

**Fala do instrutor:**
"Com paginação e cache implementados, temos uma API que escala. Se ainda houver tempo, vamos dar um toque final na documentação com o Scalar UI — uma interface muito mais elegante que o Swagger padrão."
