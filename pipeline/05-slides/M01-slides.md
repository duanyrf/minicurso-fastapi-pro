# M01 — Roteiro de Slides: Fundamentos de APIs Web Backend e REST

**Módulo:** M01  
**Duração estimada:** 15 minutos  
**Total de slides:** 10

---

## Slide 1 — Capa

**Título:** Fundamentos de APIs Web Backend e REST  
**Subtítulo:** O que você precisa saber antes de codar  
**Tags visuais:** ícone de servidor e seta bidirecional para cliente

**Fala do instrutor:**
"Antes de entrarmos em código, vamos garantir que todos estamos alinhados com o vocabulário e os conceitos que vamos usar durante todo o curso. Este módulo é uma revisão rápida — quem já conhece o assunto vai confirmar o que sabe; quem tem dúvidas vai sanar agora."

---

## Slide 2 — O que é uma API Web Backend?

**Título:** O que é uma API Web Backend?

**Conteúdo visual:**
- Diagrama simples: `[App Mobile / Browser] ←→ [API REST] ←→ [Banco de Dados]`
- Setas com labels: "HTTP Request / Response" e "SQL"

**Pontos do slide:**
- API = contrato de comunicação entre sistemas
- Backend expõe funcionalidades pela internet via HTTP
- REST é o estilo arquitetural mais popular para APIs HTTP

**Fala do instrutor:**
"Pense em um aplicativo de delivery. O app que você usa no celular é o front-end — bonito, visual. Mas quem realmente sabe onde estão os pedidos, os restaurantes, os preços? O backend. E o app conversa com esse backend através de uma API REST. Toda vez que você abre o app e vê os restaurantes, uma requisição HTTP foi feita para uma API como essa que vamos construir."

---

## Slide 3 — Métodos HTTP (Parte 1)

**Título:** Os Verbos do HTTP

**Conteúdo visual:** Tabela com 3 colunas: Método | Semântica | Exemplo

| Método | Semântica | Exemplo |
|--------|-----------|---------|
| GET | Ler, buscar dados | `GET /produtos` |
| POST | Criar novo recurso | `POST /pedidos` |
| PUT | Substituir recurso inteiro | `PUT /usuarios/42` |

**Fala do instrutor:**
"Os métodos HTTP são os verbos da nossa linguagem de APIs. GET é somente leitura — nunca deve modificar dados. POST cria algo novo — cada chamada pode gerar um novo registro. PUT substitui tudo — você envia o recurso completo e ele sobrescreve o que está no banco."

---

## Slide 4 — Métodos HTTP (Parte 2)

**Título:** PATCH e DELETE

**Conteúdo visual:**

| Método | Semântica | Exemplo |
|--------|-----------|---------|
| PATCH | Atualizar parcialmente | `PATCH /produtos/5` |
| DELETE | Remover recurso | `DELETE /usuarios/42` |

**Caixa de destaque:**
> PUT vs PATCH: PUT envia tudo, PATCH envia só o que mudou.

**Fala do instrutor:**
"PATCH é onde a maioria se confunde. A diferença para PUT é simples: PUT exige o recurso completo, PATCH aceita só os campos que você quer atualizar. Se eu quero só mudar o preço de um produto sem tocar no nome, estoque ou categoria — uso PATCH. DELETE é direto: remove o recurso. E deve ser idempotente — chamar DELETE duas vezes no mesmo recurso não deve dar erro na segunda chamada (o recurso já não existe mais)."

---

## Slide 5 — Códigos de Status HTTP

**Título:** O idioma das respostas

**Conteúdo visual:** Três colunas coloridas:

**Verde (2xx — Sucesso)**
- 200 OK
- 201 Created
- 204 No Content

**Amarelo (4xx — Erro do cliente)**
- 400 Bad Request
- 401 Unauthorized
- 403 Forbidden
- 404 Not Found
- 409 Conflict
- 422 Unprocessable Entity

**Vermelho (5xx — Erro do servidor)**
- 500 Internal Server Error
- 503 Service Unavailable

**Fala do instrutor:**
"Os códigos de status são a forma da API se comunicar com o cliente sobre o resultado da operação. Retornar o código certo não é capricho — é documentação. Um cliente que recebe 404 sabe que o recurso não existe. Um cliente que recebe 409 sabe que há conflito de dados. Se você retornar 200 para tudo, os consumidores da sua API vão precisar ler o corpo da resposta para descobrir se deu certo ou não — isso é uma API mal projetada."

---

## Slide 6 — Confusões Comuns nos Status

**Título:** 401 vs 403 — Qual a diferença?

**Conteúdo visual:** Dois cartões lado a lado:

**401 Unauthorized**
- "Eu não sei quem você é"
- Token ausente ou expirado
- "Faça login primeiro"

**403 Forbidden**
- "Eu sei quem você é, mas não posso deixar passar"
- Autenticado, mas sem permissão
- "Você não tem acesso a este recurso"

**Fala do instrutor:**
"Essa é a confusão mais clássica. 401 é 'você não se identificou' — autenticação falhou. 403 é 'você se identificou, mas não tem permissão' — autorização falhou. Um usuário comum tentando acessar uma rota de administrador recebe 403, não 401."

---

## Slide 7 — O Padrão REST: Princípio 1

**Título:** REST — Stateless

**Conteúdo visual:**
- Diagrama: duas requisições independentes chegando ao servidor
- Label: "Cada requisição traz tudo que o servidor precisa"

**Destaque:**
> Sem sessão no servidor = escalabilidade horizontal

**Fala do instrutor:**
"Stateless é um dos princípios mais importantes — e mais mal compreendidos. Significa que o servidor não guarda estado de sessão entre requisições. Cada chamada precisa trazer tudo necessário para ser processada: token de auth, parâmetros de contexto, tudo. Por que isso importa? Porque sem estado no servidor, qualquer instância do cluster pode responder qualquer requisição. Você pode ter 10, 100, 1000 servidores e nenhum precisa 'lembrar' de nada sobre o cliente."

---

## Slide 8 — REST: Interface Uniforme e Recursos

**Título:** REST — Recursos e Interface Uniforme

**Conteúdo visual — coluna esquerda (Certo):**
```
GET    /produtos
POST   /produtos
GET    /produtos/42
PUT    /produtos/42
DELETE /produtos/42
```

**Coluna direita (Errado):**
```
POST /criarProduto
GET  /deletarProduto?id=42
POST /produtos/buscar
GET  /listarTodosProdutos
```

**Destaque:**
> URL = substantivo (recurso). Método HTTP = verbo (ação).

**Fala do instrutor:**
"Na coluna da esquerda, a URL identifica o recurso e o método HTTP indica a ação. Na coluna da direita, verbos na URL — o que é uma violação do princípio de interface uniforme. A regra é simples: substantivos na URL, verbos no método HTTP. `/produtos` é um recurso. `criarProduto` é uma ação — não pertence à URL."

---

## Slide 9 — REST na Prática

**Título:** REST na prática vs REST "puro"

**Conteúdo visual:**
- Citação de Roy Fielding (2000): "REST" definido na tese de doutorado
- Barra de escala: "APIs do mercado" (em torno de 60-70%) vs "REST 100% formal" (raramente atingido)

**Pontos:**
- Quase nenhuma API do mercado é 100% RESTful segundo Fielding
- O que chamamos de "API REST" é: HTTP + convenções de URL + status corretos
- Consistência > pureza teórica

**Fala do instrutor:**
"Não se preocupe em ser um purista REST. Na prática, o que importa é ser consistente e previsível para quem consome a sua API. Os princípios que vimos — statelessness, interface uniforme, recursos — são guias, não dogmas. Siga-os como padrão, mas não paralise por uma discussão filosófica sobre o que é ou não RESTful."

---

## Slide 10 — Resumo e Próximos Passos

**Título:** O que aprendemos

**Conteúdo visual — lista de bullets:**
- APIs Web Backend expõem funcionalidades via HTTP
- Métodos HTTP: GET (ler), POST (criar), PUT (substituir), PATCH (atualizar), DELETE (remover)
- Códigos de status: 2xx (sucesso), 4xx (erro do cliente), 5xx (erro do servidor)
- REST = stateless + interface uniforme + baseado em recursos
- URLs identificam recursos; métodos HTTP indicam ações

**Call to action:**
> Próximo módulo: configurando o ambiente com UV e criando nossa primeira API FastAPI!

**Fala do instrutor:**
"Esses conceitos parecem teóricos agora, mas vocês vão ver que nas próximas horas, cada decisão de design que tomarmos no código vai ser justificada por um desses princípios. Quando escolhermos o método de um endpoint, quando definirmos um código de status, quando nomearmos uma rota — tudo vai voltar aqui. Vamos para o código?"
