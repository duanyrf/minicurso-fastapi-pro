# M04 — Roteiro de Slides: Infraestrutura Local com Docker Compose

**Módulo:** M04  
**Duração estimada:** 20 minutos  
**Total de slides:** 9

---

## Slide 1 — Capa

**Título:** Infraestrutura Local com Docker Compose  
**Subtítulo:** PostgreSQL e Redis sem instalar nada na sua máquina

**Fala do instrutor:**
"Quem aqui já passou pela experiência clássica: instala o PostgreSQL, funciona no seu computador, mas no computador do colega dá erro porque a versão é diferente? Docker resolve exatamente isso. Neste módulo, vamos subir nosso banco de dados e o Redis em containers — isolados, reproduzíveis, descartáveis."

---

## Slide 2 — O Problema que o Docker Resolve

**Título:** Por que usar Docker para desenvolvimento?

**Conteúdo visual — coluna "Sem Docker":**
- Instala PostgreSQL diretamente
- Versão diferente entre devs
- "Funciona na minha máquina"
- Difícil resetar para estado limpo
- Conflitos entre projetos

**Coluna "Com Docker":**
- Container isolado por projeto
- Versão definida no arquivo YAML
- Mesmo ambiente para todos
- `down -v` para resetar tudo
- Zero conflitos

**Fala do instrutor:**
"Docker não é só para produção. Para desenvolvimento, ele é uma ferramenta incrível: você define exatamente qual versão do PostgreSQL quer, com quais configurações, e qualquer pessoa com Docker consegue reproduzir o mesmo ambiente. Projetos diferentes podem usar versões diferentes do banco sem conflito."

---

## Slide 3 — Conceitos Básicos

**Título:** Vocabulário Docker essencial

**Conteúdo visual — 5 cartões:**

**Image (Imagem)**
Template somente-leitura. Ex.: `postgres:18`

**Container**
Instância em execução de uma imagem

**Volume**
Armazenamento persistente fora do container

**Port Mapping**
`5432:5432` → porta do host:porta do container

**Network**
Rede virtual entre containers (criada automaticamente pelo Compose)

**Fala do instrutor:**
"A imagem é como uma receita — o container é o prato preparado. O volume é onde guardamos os dados para sobreviverem além do ciclo de vida do container. Sem volume, apagou o container, apagou os dados. Com volume, os dados persistem."

---

## Slide 4 — O docker-compose.yml (Parte 1)

**Título:** Definindo os serviços

**Conteúdo visual:**

```yaml
services:
  postgres:
    image: postgres:18
    container_name: api_postgres
    environment:
      POSTGRES_USER: api_user
      POSTGRES_PASSWORD: api_password
      POSTGRES_DB: api_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
```

**Fala do instrutor:**
"Cada bloco em `services` é um container. `image` define qual imagem usar — buscada automaticamente no Docker Hub. `environment` passa variáveis de ambiente ao container — o PostgreSQL usa essas para criar o usuário e banco na primeira inicialização. `ports` expõe a porta do container na sua máquina."

---

## Slide 5 — O docker-compose.yml (Parte 2)

**Título:** Redis e volumes

**Conteúdo visual:**

```yaml
  redis:
    image: redis:latest
    container_name: api_redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      retries: 5

volumes:
  postgres_data:
  redis_data:
```

**Destaque:**
> Seção `volumes:` raiz declara volumes nomeados gerenciados pelo Docker

**Fala do instrutor:**
"O `healthcheck` configura uma verificação de saúde periódica. O Docker executa `redis-cli ping` de 10 em 10 segundos — se passar 5 vezes seguidas, o status muda para `(healthy)`. Outros serviços podem aguardar pelo healthcheck antes de iniciar, evitando erros de conexão prematura."

---

## Slide 6 — Comandos Essenciais

**Título:** Controlando os serviços

**Conteúdo visual:**

| Comando | O que faz |
|---|---|
| `docker compose up -d` | Inicia os containers em background |
| `docker compose ps` | Lista o status dos containers |
| `docker compose logs -f postgres` | Segue os logs do PostgreSQL |
| `docker compose stop` | Para sem remover containers |
| `docker compose down` | Para e remove containers (preserva volumes) |
| `docker compose down -v` | Para, remove containers E volumes ⚠️ |

**Aviso em destaque:**
> `down -v` apaga todos os dados do banco!

**Fala do instrutor:**
"O `-d` no `up` é 'detached mode' — roda em segundo plano sem travar o terminal. Sem `-d`, o terminal fica preso nos logs. O `stop` para os containers mas os mantém — dados preservados. O `down` remove os containers, mas os volumes continuam — dados preservados. O `down -v` é o reset total — use com cuidado."

---

## Slide 7 — Verificando Conectividade

**Título:** Confirmando que tudo funciona

**Conteúdo visual:**

**PostgreSQL via psql (no container):**
```bash
docker compose exec postgres psql \
  -U api_user -d api_db
```

**PostgreSQL via Python:**
```python
import psycopg2
conn = psycopg2.connect(
    host="localhost", port=5432,
    database="api_db",
    user="api_user", password="api_password"
)
```

**String de conexão para SQLModel (M05):**
```
postgresql://api_user:api_password@localhost:5432/api_db
```

**Fala do instrutor:**
"Não precisa instalar o cliente psql na sua máquina — use o `docker compose exec` para executar comandos dentro do container. Para o Python, instalamos o `psycopg2-binary` como driver. E a string de conexão que vamos usar no SQLModel no próximo módulo é exatamente essa."

---

## Slide 8 — Boas Práticas de Segurança

**Título:** Credenciais fora do código

**Conteúdo visual:**

**Arquivo `.env`:**
```
POSTGRES_USER=api_user
POSTGRES_PASSWORD=api_password
POSTGRES_DB=api_db
```

**`docker-compose.yml`:**
```yaml
environment:
  POSTGRES_USER: ${POSTGRES_USER}
  POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
```

**`.gitignore`:**
```
.env
```

**Destaque:**
> Nunca comite senhas no repositório — nem em projetos privados

**Fala do instrutor:**
"Para o curso, podemos usar credenciais hardcoded no `docker-compose.yml` — é um ambiente local de aprendizado. Mas em projetos reais, sempre use variáveis de ambiente via `.env`, e sempre adicione `.env` ao `.gitignore`. O Docker Compose lê automaticamente o `.env` na mesma pasta."

---

## Slide 9 — Resumo e Próximos Passos

**Título:** Resumo do módulo

**Conteúdo:**
- Docker isola serviços em containers — zero conflitos de versão
- `docker-compose.yml` define toda a infraestrutura em um arquivo declarativo
- `up -d` sobe; `down` para; `ps` lista; `logs` acompanha
- Volumes nomeados garantem persistência além do ciclo de vida dos containers
- String de conexão: `postgresql://api_user:api_password@localhost:5432/api_db`

**Próximo módulo:**
> M05: Persistência com SQLModel — vamos usar esse banco que acabamos de subir!

**Fala do instrutor:**
"Agora temos nossa infraestrutura rodando. No próximo módulo, vamos conectar nossa API FastAPI a esse PostgreSQL usando o SQLModel como ORM. Subam os containers com `docker compose up -d` e verifiquem com `docker compose ps` que os dois estão `(healthy)` antes de continuar."

*[Pausa para a turma executar os comandos — ~2 minutos]*
