# Glossário — Termos Técnicos do Curso

Este glossário reúne os principais termos técnicos usados ao longo do curso. Consulte-o sempre que encontrar um termo desconhecido.

---

## A

**API (Application Programming Interface)**  
Interface de programação de aplicações. Um contrato que define como dois sistemas de software se comunicam entre si.

**ASGI (Asynchronous Server Gateway Interface)**  
Especificação padrão para servidores web assíncronos em Python. É o sucessor do WSGI, com suporte a WebSockets e código assíncrono. Exemplos: Uvicorn, Hypercorn, Granian.

## C

**Cache**  
Mecanismo de armazenamento temporário de dados frequentemente acessados, para reduzir o tempo de resposta e a carga no sistema de origem.

**Cache-Aside**  
Padrão de cache onde a aplicação verifica o cache primeiro; se não encontrar (miss), busca na fonte original e armazena no cache.

**Cache HIT / Cache MISS**  
HIT: o dado foi encontrado no cache. MISS: o dado não estava no cache e precisa ser buscado na fonte original.

**CRUD (Create, Read, Update, Delete)**  
As quatro operações básicas de persistência de dados: criar, ler, atualizar e remover registros.

**Cursor-Based Pagination**  
Abordagem de paginação que usa um "cursor" (geralmente o ID do último item) para buscar os próximos resultados, em vez de pular N registros.

## D

**Dependência (Dependency Injection)**  
Padrão onde o FastAPI fornece automaticamente objetos (como sessões de banco ou clientes Redis) para os endpoints através do parâmetro `Depends()`.

**Docker**  
Plataforma de containerização que isola aplicações e seus ambientes em containers portáteis e reproduzíveis.

**Docker Compose**  
Ferramenta que define e gerencia múltiplos containers Docker através de um arquivo YAML.

## F

**Foreign Key (Chave Estrangeira)**  
Restrição de banco de dados que garante a integridade referencial entre tabelas — um registro não pode referenciar algo que não existe.

## H

**HTTPException**  
Exceção do FastAPI usada para retornar erros HTTP com corpo padrão `{"detail": "..."}`.

**Healthcheck**  
Verificação periódica de saúde de um serviço. No Docker, determina se um container está pronto para receber conexões.

## I

**Idempotente**  
Propriedade de uma operação onde executá-la uma vez ou múltiplas vezes produz o mesmo resultado. `GET`, `PUT` e `DELETE` devem ser idempotentes.

**IntegrityError**  
Exceção do SQLAlchemy/SQLModel lançada quando uma operação viola uma restrição de integridade do banco (ex.: chave duplicada, foreign key inválida).

## J

**JSONResponse**  
Classe do FastAPI que permite retornar respostas HTTP com corpo JSON customizado e código de status específico.

## L

**Lifespan**  
Context manager do FastAPI (`@asynccontextmanager`) que executa código na inicialização e no encerramento da aplicação. Substitui o deprecated `@app.on_event("startup")`.

## M

**Migrations**  
Arquivos versionados que descrevem mudanças no esquema do banco de dados (criar tabela, adicionar coluna, etc.). Gerenciadas pelo Alembic no ecossistema SQLAlchemy.

**Modelo Pydantic**  
Classe Python com anotações de tipo que define e valida a estrutura de dados de entrada e saída de uma API.

## O

**Offset/Limit Pagination**  
Abordagem de paginação que pula N registros (offset) e retorna M registros (limit). Simples mas ineficiente em tabelas grandes.

**OpenAPI**  
Especificação padrão para descrever APIs REST em formato JSON/YAML. O FastAPI gera automaticamente o schema OpenAPI a partir do código.

**ORM (Object-Relational Mapping)**  
Padrão que mapeia tabelas de banco de dados para objetos Python, permitindo manipular dados com código em vez de SQL direto.

## P

**Pydantic**  
Biblioteca de validação de dados Python baseada em type hints. Usada internamente pelo FastAPI para validar requisições e respostas.

## R

**REST (Representational State Transfer)**  
Estilo arquitetural para sistemas distribuídos baseado em recursos, interface uniforme, statelessness e outras constraints.

**RESTful**  
Adjetivo para uma API que segue os princípios REST.

**response_model**  
Parâmetro do decorador de endpoint FastAPI que define o schema de resposta, filtrando campos e documentando a saída no OpenAPI.

## S

**Schema**  
Estrutura esperada de dados. No contexto deste curso, refere-se aos modelos Pydantic/SQLModel que definem campos e tipos.

**Stateless (Sem estado)**  
Princípio REST onde cada requisição contém todas as informações necessárias. O servidor não guarda estado de sessão entre requisições.

**SQLModel**  
Biblioteca criada pelo autor do FastAPI que unifica ORM (SQLAlchemy) e validação de dados (Pydantic) em uma única classe.

## T

**TTL (Time To Live)**  
Tempo de vida de uma chave no Redis. Após expirar, o dado é automaticamente removido do cache.

## U

**Uvicorn**  
Servidor ASGI para Python, usado para rodar aplicações FastAPI. Suporta modo de desenvolvimento com hot-reload (`--reload`).

**UV**  
Gerenciador de projetos Python criado pela Astral (mesmos criadores do Ruff). Combina virtualenv, pip e resolução de dependências em um único binário rápido.

## V

**Volume (Docker)**  
Mecanismo de persistência de dados do Docker. Volumes nomeados sobrevivem à remoção de containers, garantindo que dados de banco não se percam.
