# M01 — Fundamentos de APIs Web Backend e REST

**Duração estimada:** 15 minutos  
**Pré-requisitos:** Nenhum  
**Objetivos de aprendizagem:** M01-LO01, M01-LO02, M01-LO03

---

## 1. O que é uma API Web Backend?

Antes de mergulharmos em código, vale ter uma visão clara do que estamos construindo. Uma **API** (Application Programming Interface) é um contrato que define como dois sistemas de software se comunicam. Quando falamos de **API Web Backend**, estamos falando de um servidor que expõe funcionalidades pela internet usando o protocolo HTTP — o mesmo protocolo que o seu navegador usa para carregar páginas.

Pensa assim: o seu aplicativo de delivery tem um front-end bonito (app ou site), mas quem realmente sabe onde estão os pedidos, os restaurantes e os preços é o **backend**. O front-end conversa com esse backend por meio de uma API. Essa API recebe requisições, processa, consulta o banco de dados e devolve respostas — tudo em frações de segundo.

Quando o backend segue o estilo arquitetural **REST**, chamamos essa API de **REST API** ou **RESTful API**.

---

## 2. Métodos HTTP

O protocolo HTTP define **métodos** (também chamados de "verbos") que indicam a intenção de uma requisição. Em APIs REST, cada método tem uma semântica bem definida:

| Método   | Semântica                                      | Exemplo de uso                          |
|----------|------------------------------------------------|-----------------------------------------|
| `GET`    | Recuperar um recurso (somente leitura)         | Listar todos os usuários                |
| `POST`   | Criar um novo recurso                          | Cadastrar um novo produto               |
| `PUT`    | Substituir um recurso inteiro                  | Atualizar todos os campos de um produto |
| `PATCH`  | Atualizar parcialmente um recurso              | Alterar só o preço de um produto        |
| `DELETE` | Remover um recurso                             | Excluir um usuário pelo ID              |

Uma regra importante: `GET` deve ser **idempotente e seguro** — ele não modifica dados. `PUT` e `DELETE` também devem ser idempotentes (chamar duas vezes deve produzir o mesmo resultado). `POST` não precisa ser idempotente — cada chamada pode criar um novo recurso.

### Quando usar PUT vs PATCH?

Essa é uma dúvida comum. Use `PUT` quando o cliente envia a representação **completa** do recurso (todos os campos). Use `PATCH` quando quer alterar **somente alguns campos**. Na prática, muitos times optam por só usar `PUT`, mas em APIs que expõem muitos campos, `PATCH` reduz o tráfego de dados e deixa a intenção mais clara.

---

## 3. Códigos de Status HTTP

Toda resposta HTTP inclui um **código de status numérico** que indica o resultado da operação. Eles são agrupados por famílias:

### Família 2xx — Sucesso

| Código | Nome               | Quando usar                                              |
|--------|--------------------|----------------------------------------------------------|
| `200`  | OK                 | Requisição bem-sucedida (GET, PUT, PATCH)                |
| `201`  | Created            | Recurso criado com sucesso (POST)                        |
| `204`  | No Content         | Sucesso sem corpo de resposta (DELETE bem-sucedido)      |

### Família 4xx — Erro do cliente

| Código | Nome               | Quando usar                                              |
|--------|--------------------|----------------------------------------------------------|
| `400`  | Bad Request        | Dados de entrada inválidos ou malformados                |
| `401`  | Unauthorized       | Autenticação necessária ou token inválido                |
| `403`  | Forbidden          | Autenticado, mas sem permissão para o recurso            |
| `404`  | Not Found          | Recurso não encontrado                                   |
| `409`  | Conflict           | Conflito de estado (ex.: e-mail já cadastrado)           |
| `422`  | Unprocessable Entity | Dados sintaticamente corretos, mas semanticamente inválidos |

### Família 5xx — Erro do servidor

| Código | Nome                   | Quando usar                                          |
|--------|------------------------|------------------------------------------------------|
| `500`  | Internal Server Error  | Erro inesperado no servidor                          |
| `503`  | Service Unavailable    | Servidor temporariamente indisponível                |

> **Dica:** Retornar o código de status certo não é frescura — é documentação viva. Um cliente que recebe `404` sabe que o recurso não existe. Um cliente que recebe `409` sabe que deve tentar com dados diferentes. Códigos errados geram bugs difíceis de rastrear.

---

## 4. O Padrão REST

**REST** (Representational State Transfer) é um estilo arquitetural definido por Roy Fielding em sua tese de doutorado em 2000. Não é um protocolo nem um padrão formal — é um conjunto de **restrições (constraints)** que, quando seguidas, resultam em sistemas distribuídos escaláveis, simples e interoperáveis.

As principais restrições do REST são:

### 4.1 Stateless (Sem estado)

Cada requisição ao servidor deve conter **todas as informações necessárias** para ser compreendida e processada. O servidor não armazena estado de sessão entre requisições. Isso significa que tokens de autenticação, parâmetros de contexto e dados relevantes devem ser enviados a cada chamada.

**Por que isso importa?** Facilita escalar horizontalmente — qualquer instância do servidor pode responder qualquer requisição, sem precisar de memória compartilhada de sessão.

### 4.2 Interface Uniforme

A API expõe recursos via URLs bem definidas e utiliza os métodos HTTP com sua semântica padrão. Exemplos de URLs RESTful:

```
GET    /produtos          → lista todos os produtos
POST   /produtos          → cria um novo produto
GET    /produtos/42       → retorna o produto com id 42
PUT    /produtos/42       → substitui o produto 42
PATCH  /produtos/42       → atualiza parcialmente o produto 42
DELETE /produtos/42       → remove o produto 42
```

Observe: a URL identifica o **recurso** (`/produtos/42`), e o **método HTTP** indica a ação. Evite verbos na URL como `/criarProduto` ou `/deletarUsuario` — isso quebra o princípio da interface uniforme.

### 4.3 Baseado em Recursos

Em REST, tudo é um **recurso** — uma entidade do mundo real que o sistema gerencia. Recursos são identificados por URIs e sua representação é transmitida nos corpos de requisição/resposta, tipicamente em JSON.

### 4.4 Outras Constraints (para conhecimento)

- **Client-Server:** separação de responsabilidades entre front-end e backend.
- **Cacheable:** respostas podem ser cacheadas quando apropriado.
- **Layered System:** o cliente não precisa saber se fala diretamente com o servidor final ou com um proxy/load balancer.

---

## 5. REST vs RESTful vs "REST na prática"

É importante saber que pouquíssimas APIs no mundo são 100% RESTful segundo a definição formal de Fielding. O que chamamos de "API REST" no mercado geralmente é uma API HTTP que segue as convenções de URL, métodos e status HTTP de forma razoável. Não se preocupe em ser "puro" — preocupe-se em ser **consistente** e **previsível** para quem consome a sua API.

---

## Resumo do Módulo

- APIs Web Backend expõem funcionalidades via HTTP para que clientes possam consumi-las.
- Os métodos HTTP (GET, POST, PUT, PATCH, DELETE) indicam a intenção da operação.
- Os códigos de status (2xx, 4xx, 5xx) comunicam o resultado da operação ao cliente.
- REST é um estilo arquitetural baseado em recursos, interface uniforme e statelessness — não um protocolo.
- URLs bem projetadas identificam recursos (substantivos), e os métodos HTTP indicam ações.

---

## Leitura Complementar

- [MDN Web Docs — Métodos de requisição HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Methods)
- [MDN Web Docs — Códigos de status de respostas HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Status)
- [RESTful API Design — Best Practices](https://restfulapi.net/)
