# Guia de Estilo — Tutoriais Interativos HTML
### Programação Web Básica · IFPI · 2º ano do EM Integrado Técnico em Informática

> Este documento descreve **todos os padrões visuais, estruturais e comportamentais** dos tutoriais interativos do curso. Todo agente que confeccionar um novo tutorial HTML deve seguir estas especificações à risca para garantir consistência entre as aulas.

---

## 1. Visão Geral

Cada tutorial é um **único arquivo HTML autocontido** (sem dependências externas além do Google Fonts) que cobre o conteúdo de **uma aula**. A página é dividida em seções navegáveis, exibidas uma por vez, com navegação lateral fixa e controle de progresso.

**Características gerais:**
- Tema escuro (dark mode only — sem alternância de tema)
- Layout de duas colunas: sidebar fixa à esquerda + área de conteúdo à direita
- Navegação por seções (sem rolagem de página entre seções — cada seção substitui a anterior)
- Arquivo único, sem CSS ou JS externo (exceto Google Fonts)
- Idioma: Português brasileiro (pt-BR)

---

## 2. Fontes

Importar via Google Fonts, sempre no `<head>`, antes do `<style>`:

```html
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:ital,wght@0,400;0,500;1,400&family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300&family=DM+Sans:wght@400;500&display=swap" rel="stylesheet">
```

| Família | Uso |
|---|---|
| `DM Sans` (400, 500) | Corpo de texto, UI geral — font padrão do body |
| `Fraunces` (300, 600, itálico) | Títulos principais (`h1` do hero, `h2` de seções) |
| `DM Mono` (400, 500, itálico) | Blocos de código, código inline, labels de abas |

**Regras de aplicação:**
- `body`: `font-family: 'DM Sans', sans-serif; font-size: 16px; line-height: 1.7`
- Títulos de seção (`h2`): `font-family: 'Fraunces', serif; font-weight: 300`
- Hero `h1`: `font-family: 'Fraunces', serif; font-size: 42px; font-weight: 300`
- Código: `font-family: 'DM Mono', monospace; font-size: 13.5px`

---

## 3. Paleta de Cores (CSS Custom Properties)

Declarar no `:root`. Copiar exatamente — não alterar os valores:

```css
:root {
  /* Fundos — do mais escuro ao mais claro */
  --bg:      #0f0f10;   /* fundo da página */
  --bg2:     #17171a;   /* sidebar, cards, objetivos */
  --bg3:     #1e1e22;   /* blocos de código, tabelas alternadas */
  --bg4:     #26262c;   /* cabeçalhos de código, hover de nav */

  /* Bordas */
  --border:  #2e2e35;   /* bordas padrão */
  --border2: #3d3d47;   /* bordas em hover/ênfase */

  /* Texto */
  --text:    #e8e8ec;   /* texto principal */
  --text2:   #9898a8;   /* texto secundário / descritivo */
  --text3:   #5a5a6e;   /* texto terciário / labels */

  /* Accent verde-esmeralda (cor primária do curso) */
  --accent:  #6ee7b7;   /* texto accent, ícones ativos */
  --accent2: #34d399;   /* hover de botões primários */
  --accent3: #059669;   /* fundo de botões primários, gradiente */

  /* Cores semânticas */
  --blue:    #60a5fa;   /* callout info, token prop */
  --blue2:   #3b82f6;   /* borda callout info */
  --orange:  #fb923c;   /* token attr/val em código */
  --pink:    #f472b6;   /* token selector em código */
  --yellow:  #fbbf24;   /* callout warn, token num */
  --purple:  #a78bfa;   /* token keyword, botão "Recomeçar" */
  --red:     #f87171;   /* callout erro, token tag HTML */

  /* Border radius */
  --radius:    10px;    /* cards, blocos maiores */
  --radius-sm:  6px;    /* botões, inputs, itens menores */
}
```

---

## 4. Reset e Base

```css
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: 'DM Sans', sans-serif;
  font-size: 16px;
  line-height: 1.7;
  min-height: 100vh;
}
```

---

## 5. Estrutura HTML Obrigatória

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Aula N — [Título da Aula]</title>
  <!-- Google Fonts aqui -->
  <style>
    /* Todo o CSS aqui */
  </style>
</head>
<body>
  <div class="layout">
    <aside class="sidebar"> ... </aside>
    <main class="main"> ... </main>
  </div>
  <script> /* Todo o JS aqui */ </script>
</body>
</html>
```

---

## 6. Layout

```css
.layout { display: flex; min-height: 100vh; }
```

### 6.1 Sidebar

```css
.sidebar {
  width: 260px;
  flex-shrink: 0;
  background: var(--bg2);
  border-right: 1px solid var(--border);
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  padding: 0 0 2rem;
}
```

**Estrutura interna da sidebar:**

```html
<aside class="sidebar">

  <!-- Bloco de identidade da aula -->
  <div class="sidebar-logo">
    <div class="tag">CSS 3 · Unidade N</div>
    <h2>[Título da Aula]</h2>
  </div>

  <!-- Navegação -->
  <nav>
    <div class="nav-section">
      <div class="nav-section-label">Conteúdo</div>
      <!-- Um botão por seção -->
      <button class="nav-item active" onclick="goTo(0)">
        <span class="nav-dot"></span> [Nome da seção]
      </button>
      <button class="nav-item" onclick="goTo(1)">
        <span class="nav-dot"></span> [Nome da seção]
      </button>
      <!-- ... -->
    </div>
  </nav>

  <!-- Barra de progresso -->
  <div class="progress-bar">
    <div class="label">
      <span>Progresso</span>
      <span id="pct">0%</span>
    </div>
    <div class="progress-track">
      <div class="progress-fill" id="pfill" style="width:0%"></div>
    </div>
  </div>

</aside>
```

**CSS da sidebar:**

```css
.sidebar-logo {
  padding: 1.5rem 1.25rem 1rem;
  border-bottom: 1px solid var(--border);
  margin-bottom: 1rem;
}
.sidebar-logo .tag {
  font-size: 10px; font-weight: 500; letter-spacing: .1em;
  text-transform: uppercase; color: var(--accent); margin-bottom: 4px;
}
.sidebar-logo h2 {
  font-family: 'Fraunces', serif; font-size: 17px;
  font-weight: 600; color: var(--text); line-height: 1.3;
}
.nav-section { padding: 0 .75rem; margin-bottom: .5rem; }
.nav-section-label {
  font-size: 10px; letter-spacing: .08em; text-transform: uppercase;
  color: var(--text3); padding: 0 .5rem; margin-bottom: .25rem;
}
.nav-item {
  display: flex; align-items: center; gap: 8px;
  padding: 7px 10px; border-radius: var(--radius-sm);
  font-size: 13px; color: var(--text2);
  cursor: pointer; border: none; background: none;
  width: 100%; text-align: left;
  transition: background .15s, color .15s;
}
.nav-item:hover { background: var(--bg4); color: var(--text); }
.nav-item.active { background: rgba(110,231,183,.1); color: var(--accent); }
.nav-dot {
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--border2); flex-shrink: 0; transition: background .15s;
}
.nav-item.active .nav-dot { background: var(--accent); }
.progress-bar { margin: 1.5rem 1.25rem 0; padding-top: 1rem; border-top: 1px solid var(--border); }
.progress-bar .label {
  font-size: 11px; color: var(--text3); margin-bottom: 6px;
  display: flex; justify-content: space-between;
}
.progress-track { height: 4px; background: var(--bg4); border-radius: 99px; overflow: hidden; }
.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--accent3), var(--accent));
  border-radius: 99px; transition: width .4s ease;
}
```

### 6.2 Área de conteúdo principal

```css
.main {
  flex: 1;
  min-width: 0;
  padding: 3rem 2.5rem 6rem;
  max-width: 820px;
}
```

---

## 7. Sistema de Seções (Navegação sem scroll de página)

Cada "tela" de conteúdo é uma `div.section`. Apenas a seção com classe `.active` é visível.

```css
.section { display: none; animation: fadeIn .3s ease; }
.section.active { display: block; }
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
```

**HTML padrão de uma seção:**

```html
<div class="section active" id="sec-0">
  <!-- conteúdo da seção -->
  <div class="nav-buttons">
    <button class="nav-btn" disabled>← Anterior</button>
    <span class="step-pill">1 de N</span>
    <button class="nav-btn primary" onclick="goTo(1)">Próximo →</button>
  </div>
</div>

<div class="section" id="sec-1">
  <!-- conteúdo da seção -->
  <div class="nav-buttons">
    <button class="nav-btn" onclick="goTo(0)">← Anterior</button>
    <span class="step-pill">2 de N</span>
    <button class="nav-btn primary" onclick="goTo(2)">Próximo →</button>
  </div>
</div>
```

**CSS dos botões de navegação:**

```css
.nav-buttons {
  display: flex; justify-content: space-between; align-items: center;
  padding-top: 2rem; margin-top: 3rem; border-top: 1px solid var(--border);
}
.nav-btn {
  display: flex; align-items: center; gap: 8px;
  padding: 10px 20px; border-radius: var(--radius-sm);
  font-size: 14px; font-weight: 500; cursor: pointer;
  border: 1px solid var(--border); background: var(--bg2); color: var(--text2);
  transition: all .15s; font-family: 'DM Sans', sans-serif;
}
.nav-btn:hover { border-color: var(--border2); color: var(--text); }
.nav-btn.primary { background: var(--accent3); border-color: var(--accent3); color: #fff; }
.nav-btn.primary:hover { background: var(--accent2); border-color: var(--accent2); }
.nav-btn:disabled { opacity: .3; cursor: not-allowed; }
.step-pill {
  font-size: 12px; color: var(--text3); background: var(--bg3);
  border: 1px solid var(--border); padding: 4px 12px; border-radius: 99px;
}
```

**Regra:** A primeira seção tem o botão "Anterior" com `disabled`. A última seção tem o botão "Próximo" substituído por "↺ Recomeçar" com `onclick="goTo(0)"` e cor `var(--purple)`.

---

## 8. Componentes de Conteúdo

### 8.1 Hero (Seção de abertura — apenas na seção 0)

```html
<div class="hero">
  <div class="lesson-tag">
    <span>●</span> Aula N · 2 horas
  </div>
  <h1>Título com palavra <em>em destaque</em></h1>
  <p class="subtitle">Descrição motivacional do conteúdo, máximo 2 linhas.</p>
  <div class="hero-meta">
    <div class="hero-meta-item">Disciplina: <span>Programação Web Básica</span></div>
    <div class="hero-meta-item">Pré-requisito: <span>[pré-requisito]</span></div>
    <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
  </div>
</div>
```

```css
.hero { margin-bottom: 3rem; padding-bottom: 2.5rem; border-bottom: 1px solid var(--border); }
.hero .lesson-tag {
  display: inline-flex; align-items: center; gap: 6px;
  background: rgba(110,231,183,.08); border: 1px solid rgba(110,231,183,.2);
  color: var(--accent); font-size: 12px; padding: 4px 12px;
  border-radius: 99px; margin-bottom: 1rem;
}
.hero h1 {
  font-family: 'Fraunces', serif; font-size: 42px; font-weight: 300;
  line-height: 1.15; color: var(--text); margin-bottom: .75rem;
}
.hero h1 em { font-style: italic; color: var(--accent); }
.hero .subtitle { font-size: 17px; color: var(--text2); max-width: 560px; line-height: 1.6; }
.hero-meta { display: flex; gap: 1.5rem; margin-top: 1.5rem; }
.hero-meta-item { font-size: 13px; color: var(--text3); }
.hero-meta-item span { color: var(--text2); font-weight: 500; }
```

### 8.2 Card de Objetivos (apenas na seção 0, após o hero)

```html
<div class="objectives">
  <h3>Objetivos desta aula</h3>
  <ul class="obj-list">
    <li class="obj-item">
      <span class="obj-check done">✓</span>
      [Objetivo descrito com verbo no infinitivo]
    </li>
    <!-- repetir para cada objetivo -->
  </ul>
</div>
```

```css
.objectives {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 1.5rem; margin-bottom: 2.5rem;
}
.objectives h3 {
  font-size: 13px; font-weight: 500; text-transform: uppercase;
  letter-spacing: .07em; color: var(--text3); margin-bottom: 1rem;
}
.obj-list { list-style: none; display: flex; flex-direction: column; gap: 8px; }
.obj-item { display: flex; align-items: flex-start; gap: 10px; font-size: 14px; color: var(--text2); }
.obj-check {
  width: 18px; height: 18px; border-radius: 50%;
  border: 1.5px solid var(--border2);
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0; margin-top: 2px; font-size: 10px; transition: all .2s;
}
.obj-check.done { background: var(--accent3); border-color: var(--accent3); color: #fff; }
```

### 8.3 Cabeçalho de Seção de Conteúdo

```html
<div class="content-section">
  <h2>Título da Seção</h2>
  <h3>Subtítulo interno</h3>
  <p>Parágrafo de texto com <strong>ênfase</strong> e <code>código inline</code>.</p>
</div>
```

```css
.content-section { margin-bottom: 3rem; }
.content-section h2 {
  font-family: 'Fraunces', serif; font-size: 28px; font-weight: 300;
  color: var(--text); margin-bottom: 1rem; padding-bottom: .75rem;
  border-bottom: 1px solid var(--border);
}
.content-section h3 { font-size: 17px; font-weight: 500; color: var(--text); margin: 1.5rem 0 .75rem; }
.content-section p { font-size: 15px; color: var(--text2); margin-bottom: 1rem; line-height: 1.75; }
.content-section strong { color: var(--text); font-weight: 500; }
```

### 8.4 Callouts (blocos de destaque)

Quatro variantes: `info`, `tip`, `warn`, `analogy`.

```html
<div class="callout info">
  <div class="callout-title">Informação</div>
  Texto do callout.
</div>

<div class="callout tip">
  <div class="callout-title">Dica</div>
  Texto do callout.
</div>

<div class="callout warn">
  <div class="callout-title">Atenção</div>
  Texto do callout.
</div>

<div class="callout analogy">
  <div class="callout-title">Analogia</div>
  Texto do callout.
</div>
```

```css
.callout {
  border-radius: var(--radius-sm); padding: 1rem 1.25rem;
  margin: 1.25rem 0; font-size: 14px; line-height: 1.6; border-left: 3px solid;
}
.callout-title {
  font-weight: 500; margin-bottom: .25rem;
  font-size: 13px; text-transform: uppercase; letter-spacing: .06em;
}
.callout.info    { background: rgba(96,165,250,.07);  border-color: var(--blue2);  color: #93c5fd; }
.callout.info    .callout-title { color: var(--blue); }
.callout.tip     { background: rgba(110,231,183,.07); border-color: var(--accent3); color: #6ee7b7; }
.callout.tip     .callout-title { color: var(--accent); }
.callout.warn    { background: rgba(251,191,36,.07);  border-color: #d97706;       color: #fcd34d; }
.callout.warn    .callout-title { color: var(--yellow); }
.callout.analogy { background: rgba(167,139,250,.07); border-color: #7c3aed;       color: #c4b5fd; }
.callout.analogy .callout-title { color: var(--purple); }
```

**Quando usar cada variante:**
- `info` — informações contextuais, terminologia, fluxos
- `tip` — dicas profissionais, pontos-chave, regras de ouro
- `warn` — erros comuns, armadilhas, diferenças importantes
- `analogy` — analogias do mundo real para explicar conceitos abstratos

### 8.5 Blocos de Código

```html
<div class="code-block">
  <div class="code-header">
    <span class="code-lang">HTML</span>
    <button class="copy-btn" onclick="copyCode(this)">Copiar</button>
  </div>
  <pre><!-- código com tokens de cor aplicados manualmente --></pre>
</div>
```

```css
.code-block {
  background: var(--bg3); border: 1px solid var(--border);
  border-radius: var(--radius); overflow: hidden; margin: 1.25rem 0;
}
.code-header {
  display: flex; align-items: center; justify-content: space-between;
  padding: .6rem 1rem; background: var(--bg4); border-bottom: 1px solid var(--border);
}
.code-lang {
  font-size: 11px; color: var(--text3); font-family: 'DM Mono', monospace;
  text-transform: uppercase; letter-spacing: .08em;
}
.copy-btn {
  font-size: 11px; color: var(--text3); background: none;
  border: 1px solid var(--border); border-radius: var(--radius-sm);
  padding: 3px 10px; cursor: pointer; transition: all .2s;
  font-family: 'DM Sans', sans-serif;
}
.copy-btn:hover, .copy-btn.copied { color: var(--accent); border-color: var(--accent3); }
pre {
  padding: 1.25rem; overflow-x: auto; font-family: 'DM Mono', monospace;
  font-size: 13.5px; line-height: 1.7; color: var(--text);
}
```

**Tokens de sintaxe** — aplicar com `<span class="tok-*">` dentro do `<pre>`:

| Classe | Cor | Usar para |
|---|---|---|
| `tok-tag` | `var(--red)` | Tags HTML (`<div>`, `</p>`) |
| `tok-attr` | `var(--orange)` | Atributos HTML (`class`, `href`) |
| `tok-str` | `var(--accent)` | Strings/valores de atributos HTML |
| `tok-sel` | `var(--pink)` | Seletores CSS |
| `tok-prop` | `var(--blue)` | Propriedades CSS |
| `tok-val` | `var(--orange)` | Valores CSS |
| `tok-kw` | `var(--purple)` | Palavras-chave JS (`const`, `function`) |
| `tok-num` | `var(--yellow)` | Números |
| `tok-com` | `var(--text3)` | Comentários (itálico também) |

**Exemplo de código colorido:**
```html
<pre><span class="tok-tag">&lt;h1</span> <span class="tok-attr">class</span>=<span class="tok-str">"titulo"</span><span class="tok-tag">&gt;</span>Olá<span class="tok-tag">&lt;/h1&gt;</span></pre>
```

**Rótulos padrão para `code-lang`:** `HTML`, `CSS`, `JavaScript`, `HTML + CSS`, `Estrutura de pastas`

### 8.6 Código Inline

```html
Use a tag <code>display: flex</code> para criar contêineres flexíveis.
```

```css
code {
  font-family: 'DM Mono', monospace; font-size: .85em;
  background: var(--bg3); border: 1px solid var(--border);
  padding: 1px 6px; border-radius: 4px; color: var(--accent);
}
```

### 8.7 Card de Boa Prática / Referência

```html
<div class="best-practice">
  <span class="bp-icon">✅</span>
  <div><strong>Título:</strong> descrição da prática.</div>
</div>
```

```css
.best-practice {
  display: flex; gap: 12px; padding: 1rem 1.25rem;
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: var(--radius-sm); margin: .75rem 0; font-size: 14px; color: var(--text2);
}
.bp-icon { font-size: 18px; flex-shrink: 0; margin-top: 1px; }
```

**Emojis padrão de ícone:**
- `✅` — recomendação positiva
- `❌` — o que evitar
- `⚡` — dica de performance
- `👥` — trabalho em equipe / colaboração
- `♿` — acessibilidade
- `📚` — referência bibliográfica / documentação
- `🎮` — ferramenta interativa / jogo
- `🛠️` — ferramenta de desenvolvimento

### 8.8 Tabelas

Dois estilos de tabela disponíveis:

**Tabela comparativa** (`.compare-table`) — para comparar opções, métodos, abordagens:

```html
<table class="compare-table">
  <thead>
    <tr><th>Característica</th><th>Opção A</th><th>Opção B</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Reutilizável?</strong></td>
      <td><span class="badge badge-bad">Não</span></td>
      <td><span class="badge badge-good">Sim</span></td>
    </tr>
  </tbody>
</table>
```

**Tabela de propriedades** (`.prop-table`) — para listar propriedades, métodos, comandos:

```html
<table class="prop-table">
  <thead>
    <tr><th>Propriedade</th><th>O que faz</th><th>Exemplo de valor</th></tr>
  </thead>
  <tbody>
    <tr><td>color</td><td>Cor do texto</td><td>red, #ff0000</td></tr>
  </tbody>
</table>
```

**Badges para tabelas:**

```html
<span class="badge badge-good">Sim</span>
<span class="badge badge-bad">Não</span>
<span class="badge badge-ok">Parcialmente</span>
```

```css
.badge {
  display: inline-block; font-size: 11px;
  padding: 2px 8px; border-radius: 99px; font-weight: 500;
}
.badge-good { background: rgba(110,231,183,.15); color: var(--accent); }
.badge-bad  { background: rgba(248,113,113,.15); color: var(--red); }
.badge-ok   { background: rgba(251,191,36,.12);  color: var(--yellow); }
```

### 8.9 Separador com Pílula

```html
<div class="pill-separator"><span>Próxima aula</span></div>
```

```css
.pill-separator { display: flex; align-items: center; gap: 10px; margin: 2rem 0; }
.pill-separator::before, .pill-separator::after {
  content: ''; flex: 1; height: 1px; background: var(--border);
}
.pill-separator span {
  font-size: 12px; color: var(--text3); padding: 3px 12px;
  background: var(--bg3); border: 1px solid var(--border); border-radius: 99px;
}
```

### 8.10 Card de Resumo (seção final)

```html
<div class="summary-card">
  <h3>O que aprendemos hoje</h3>
  <ul class="summary-list">
    <li>Primeiro ponto aprendido com <strong>ênfase</strong> no conceito.</li>
    <li>Segundo ponto aprendido.</li>
  </ul>
</div>
```

```css
.summary-card {
  background: linear-gradient(135deg, rgba(110,231,183,.08) 0%, rgba(96,165,250,.05) 100%);
  border: 1px solid rgba(110,231,183,.2);
  border-radius: var(--radius); padding: 1.5rem; margin: 2rem 0;
}
.summary-card h3 {
  font-family: 'Fraunces', serif; font-size: 20px;
  font-weight: 300; color: var(--text); margin-bottom: 1rem;
}
.summary-list { list-style: none; display: flex; flex-direction: column; gap: 8px; }
.summary-list li {
  display: flex; align-items: flex-start; gap: 8px;
  font-size: 14px; color: var(--text2);
}
.summary-list li::before { content: '→'; color: var(--accent); flex-shrink: 0; margin-top: 1px; }
```

---

## 9. Componentes Interativos

### 9.1 Editor ao Vivo (Live Demo)

Permite ao aluno editar código e ver o resultado renderizado em tempo real. Estrutura com dois painéis lado a lado.

```html
<div class="demo-box">
  <div class="demo-header">
    <span class="demo-dot demo-dot-r"></span>
    <span class="demo-dot demo-dot-y"></span>
    <span class="demo-dot demo-dot-g"></span>
    <span style="margin-left:6px;">Editor ao vivo — [Título do demo]</span>
  </div>
  <div class="demo-panes">
    <div class="demo-editor">
      <textarea id="ed-[id]" spellcheck="false">[código inicial]</textarea>
    </div>
    <div class="demo-preview" id="pv-[id]"></div>
  </div>
  <div class="demo-footer">
    <button class="demo-run-btn" onclick="runDemo('[id]')">▶ Executar</button>
    <button class="demo-run-btn" style="background:var(--bg4);color:var(--text2);" onclick="resetDemo('[id]')">↺ Resetar</button>
    <span class="demo-hint">Edite o código e clique em Executar</span>
  </div>
</div>
```

```css
.demo-box {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: var(--radius); overflow: hidden; margin: 1.5rem 0;
}
.demo-header {
  display: flex; align-items: center; gap: 8px; padding: .75rem 1rem;
  background: var(--bg4); border-bottom: 1px solid var(--border);
  font-size: 13px; color: var(--text3);
}
.demo-dot { width: 8px; height: 8px; border-radius: 50%; }
.demo-dot-r { background: #f87171; }
.demo-dot-y { background: #fbbf24; }
.demo-dot-g { background: #34d399; }
.demo-panes { display: flex; }
.demo-editor { width: 50%; border-right: 1px solid var(--border); }
.demo-editor textarea {
  width: 100%; min-height: 200px; background: var(--bg2); color: var(--text);
  border: none; padding: 1rem; font-family: 'DM Mono', monospace;
  font-size: 13px; line-height: 1.6; resize: vertical; outline: none;
}
.demo-preview { width: 50%; padding: 1rem; background: #fff; min-height: 200px; overflow: auto; }
.demo-footer {
  padding: .75rem 1rem; border-top: 1px solid var(--border);
  display: flex; gap: 10px; align-items: center; background: var(--bg3);
}
.demo-run-btn {
  display: flex; align-items: center; gap: 6px; background: var(--accent3);
  color: #fff; border: none; border-radius: var(--radius-sm);
  padding: 7px 16px; font-size: 13px; cursor: pointer;
  transition: background .15s; font-family: 'DM Sans', sans-serif; font-weight: 500;
}
.demo-run-btn:hover { background: var(--accent2); }
.demo-hint { font-size: 12px; color: var(--text3); margin-left: auto; }
```

**JS necessário para o editor ao vivo:**

```javascript
// Salvar valores iniciais dos editores (deve rodar após o DOM estar pronto)
const defaults = {};
document.querySelectorAll('[id^="ed-"]').forEach(ta => {
  defaults[ta.id.replace('ed-', '')] = ta.value;
});

function runDemo(id) {
  const code = document.getElementById('ed-' + id).value;
  const preview = document.getElementById('pv-' + id);
  preview.innerHTML = code;
}

function resetDemo(id) {
  document.getElementById('ed-' + id).value = defaults[id];
  runDemo(id);
}

// Executar todos os demos ao carregar
setTimeout(() => {
  document.querySelectorAll('[id^="ed-"]').forEach(ta => {
    const id = ta.id.replace('ed-', '');
    runDemo(id);
  });
}, 100);
```

### 9.2 Quiz de Múltipla Escolha

Cada questão é um `div.quiz-card`. A função `answer()` gerencia o estado (correta/errada, feedback, bloqueio das opções).

```html
<div class="quiz-card">
  <div class="quiz-num">Questão N de TOTAL</div>
  <div class="quiz-q">[Enunciado da questão]</div>
  <div class="quiz-options" id="qN">
    <div class="quiz-option" onclick="answer(this,'qN',false)">
      <span class="quiz-radio"></span> [Alternativa errada]
    </div>
    <div class="quiz-option" onclick="answer(this,'qN',true)">
      <span class="quiz-radio"></span> [Alternativa correta]
    </div>
    <div class="quiz-option" onclick="answer(this,'qN',false)">
      <span class="quiz-radio"></span> [Alternativa errada]
    </div>
    <div class="quiz-option" onclick="answer(this,'qN',false)">
      <span class="quiz-radio"></span> [Alternativa errada]
    </div>
  </div>
  <div class="quiz-feedback" id="fb-qN"></div>
</div>
```

**Regras de construção do quiz:**
- Sempre 4 alternativas por questão (1 correta, 3 erradas)
- O parâmetro `true`/`false` no `onclick` indica se a opção é a correta
- O `id` do container de opções é `qN` (ex: `q1`, `q2`)
- O `id` do feedback é `fb-qN` (ex: `fb-q1`, `fb-q2`)
- Mínimo de 5 questões por aula, máximo de 8

```css
.quiz-card {
  background: var(--bg2); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 1.5rem; margin: 1.5rem 0;
}
.quiz-num { font-size: 11px; color: var(--text3); margin-bottom: .5rem; text-transform: uppercase; letter-spacing: .06em; }
.quiz-q { font-size: 15px; font-weight: 500; color: var(--text); margin-bottom: 1rem; }
.quiz-options { display: flex; flex-direction: column; gap: 8px; }
.quiz-option {
  display: flex; align-items: center; gap: 10px; padding: 10px 14px;
  border: 1px solid var(--border); border-radius: var(--radius-sm);
  cursor: pointer; font-size: 14px; color: var(--text2);
  transition: all .15s; background: var(--bg3); user-select: none;
}
.quiz-option:hover { border-color: var(--border2); color: var(--text); }
.quiz-option.correct { border-color: var(--accent3); background: rgba(110,231,183,.08); color: var(--accent); }
.quiz-option.wrong   { border-color: var(--red);     background: rgba(248,113,113,.08); color: var(--red); }
.quiz-option.disabled { pointer-events: none; opacity: .5; }
.quiz-option.disabled.correct { opacity: 1; }
.quiz-radio {
  width: 16px; height: 16px; border-radius: 50%; border: 1.5px solid var(--border2);
  flex-shrink: 0; display: flex; align-items: center; justify-content: center; font-size: 9px;
}
.quiz-option.correct .quiz-radio { background: var(--accent3); border-color: var(--accent3); color: #fff; }
.quiz-option.wrong   .quiz-radio { background: var(--red);     border-color: var(--red);     color: #fff; }
.quiz-feedback {
  margin-top: 1rem; padding: .75rem 1rem; border-radius: var(--radius-sm);
  font-size: 14px; display: none;
}
.quiz-feedback.show { display: block; }
.quiz-feedback.ok  { background: rgba(110,231,183,.08); border: 1px solid var(--accent3); color: var(--accent); }
.quiz-feedback.nok { background: rgba(248,113,113,.08); border: 1px solid var(--red);     color: var(--red); }
```

**JS do quiz:**

```javascript
// Objeto com feedbacks de cada questão
const feedbacks = {
  q1: {
    ok:  'Correto! [Explicação do acerto].',
    nok: 'Incorreto. [Explicação do erro e qual seria a resposta correta].'
  },
  // ... repetir para cada questão
};

function answer(el, qid, correct) {
  const container = document.getElementById(qid);
  const opts = container.querySelectorAll('.quiz-option');
  const fb = document.getElementById('fb-' + qid);
  opts.forEach(o => o.classList.add('disabled'));
  el.classList.add(correct ? 'correct' : 'wrong');
  el.querySelector('.quiz-radio').textContent = correct ? '✓' : '✗';
  if (!correct) {
    opts.forEach(o => {
      if (o.getAttribute('onclick').includes('true')) {
        o.classList.remove('disabled');
        o.classList.add('correct');
        o.querySelector('.quiz-radio').textContent = '✓';
      }
    });
  }
  fb.className = 'quiz-feedback show ' + (correct ? 'ok' : 'nok');
  fb.innerHTML = feedbacks[qid][correct ? 'ok' : 'nok'];
}
```

### 9.3 Botão de Copiar Código

```javascript
function copyCode(btn) {
  const pre = btn.closest('.code-block').querySelector('pre');
  const text = pre.innerText;
  navigator.clipboard.writeText(text).then(() => {
    btn.textContent = 'Copiado!';
    btn.classList.add('copied');
    setTimeout(() => {
      btn.textContent = 'Copiar';
      btn.classList.remove('copied');
    }, 2000);
  });
}
```

---

## 10. JavaScript de Navegação (Obrigatório)

Este bloco de JS deve estar **sempre presente** no arquivo, antes do `</body>`:

```javascript
const sections = document.querySelectorAll('.section');
const navItems = document.querySelectorAll('.nav-item');
const pfill    = document.getElementById('pfill');
const pct      = document.getElementById('pct');
let current    = 0;
const visited  = new Set([0]);

function goTo(idx) {
  sections[current].classList.remove('active');
  navItems[current].classList.remove('active');
  current = idx;
  sections[current].classList.add('active');
  navItems[current].classList.add('active');
  visited.add(idx);
  updateProgress();
  window.scrollTo({ top: 0 });
}

function updateProgress() {
  const p = Math.round((visited.size / sections.length) * 100);
  pfill.style.width = p + '%';
  pct.textContent   = p + '%';
}

updateProgress();
```

**Como funciona o progresso:** o `Set visited` rastreia quais índices de seção foram visitados. A porcentagem é calculada como `visitadas / total`. O progresso nunca regride — visitar uma seção já contada não altera o percentual.

---

## 11. Responsive / Mobile

```css
@media (max-width: 800px) {
  .sidebar { display: none; }
  .main { padding: 1.5rem 1.25rem 4rem; }
  /* Ajustar grids de 3 colunas para 1 */
  .method-cards { grid-template-columns: 1fr; }
  /* Empilhar painéis do editor */
  .demo-panes { flex-direction: column; }
  .demo-editor, .demo-preview { width: 100%; }
  /* Reduzir hero */
  .hero h1 { font-size: 30px; }
}
```

---

## 12. Scrollbar Personalizada

```css
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--bg4); border-radius: 99px; }
::-webkit-scrollbar-thumb:hover { background: var(--border2); }
```

---

## 13. Tooltip via CSS (opcional)

Para dicas ao passar o mouse sobre elementos:

```html
<span data-tip="Texto da dica">elemento</span>
```

```css
[data-tip] { position: relative; }
[data-tip]:hover::after {
  content: attr(data-tip);
  position: absolute; bottom: calc(100% + 6px); left: 50%;
  transform: translateX(-50%);
  background: var(--bg4); border: 1px solid var(--border2); color: var(--text);
  font-size: 12px; font-family: 'DM Sans', sans-serif;
  padding: 5px 10px; border-radius: 6px; white-space: nowrap;
  pointer-events: none; z-index: 10;
}
```

---

## 14. Estrutura de Seções por Aula

Toda aula deve seguir esta ordem de seções:

| Posição | Tipo de seção | Obrigatória? |
|---|---|---|
| 0 | Abertura: Hero + Objetivos + Introdução ao tema | Sim |
| 1 … N-3 | Seções de conteúdo teórico e/ou prático | Sim (≥ 4 seções) |
| N-2 | Seção com editor(es) ao vivo ou diagramas interativos | Recomendada |
| N-1 | Quiz (mínimo 5 questões) | Sim |
| N | Resumo + Próxima aula + Referências + Tarefa para casa | Sim |

**Total recomendado:** 8 a 12 seções por aula (incluindo abertura e resumo).

---

## 15. Checklist de Qualidade

Antes de entregar um tutorial, verificar:

- [ ] `lang="pt-BR"` no `<html>`
- [ ] `charset="UTF-8"` como primeira `<meta>` do `<head>`
- [ ] Google Fonts importado corretamente
- [ ] Todas as variáveis CSS declaradas no `:root`
- [ ] Seção 0 com hero + objetivos
- [ ] Última seção com resumo, próxima aula e tarefa
- [ ] Cada seção com botões "Anterior" e "Próximo" (primeiro: Anterior desabilitado; último: botão roxo "Recomeçar")
- [ ] Contador "N de TOTAL" correto em cada seção
- [ ] Sidebar com um `<button class="nav-item">` por seção
- [ ] IDs das seções sequenciais: `sec-0`, `sec-1`, `sec-2`…
- [ ] Função `goTo()` chamada corretamente em todos os botões
- [ ] Quiz com feedbacks `ok` e `nok` para todas as questões
- [ ] Blocos de código com botão "Copiar" funcional
- [ ] Editores ao vivo com botões "Executar" e "Resetar" funcionais
- [ ] Responsividade aplicada (media query para ≤ 800px)
- [ ] Scrollbar personalizada
- [ ] Nenhuma dependência externa além do Google Fonts

---

## 16. Template Mínimo de Arquivo

Use este esqueleto como ponto de partida para cada nova aula:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Aula N — [Título]</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:ital,wght@0,400;0,500;1,400&family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300&family=DM+Sans:wght@400;500&display=swap" rel="stylesheet">
<style>
  /* 1. VARIÁVEIS — copiar integralmente da seção 3 deste guia */
  /* 2. RESET E BASE — copiar da seção 4 */
  /* 3. LAYOUT — copiar das seções 6.1 e 6.2 */
  /* 4. SEÇÕES — copiar da seção 7 */
  /* 5. COMPONENTES — copiar apenas os usados nesta aula */
  /* 6. RESPONSIVO — copiar da seção 11 */
  /* 7. SCROLLBAR — copiar da seção 12 */
</style>
</head>
<body>
<div class="layout">

  <aside class="sidebar">
    <div class="sidebar-logo">
      <div class="tag">[Disciplina] · Unidade N</div>
      <h2>[Título da Aula]</h2>
    </div>
    <nav>
      <div class="nav-section">
        <div class="nav-section-label">Conteúdo</div>
        <button class="nav-item active" onclick="goTo(0)"><span class="nav-dot"></span> [Seção 0]</button>
        <button class="nav-item" onclick="goTo(1)"><span class="nav-dot"></span> [Seção 1]</button>
        <!-- ... -->
      </div>
    </nav>
    <div class="progress-bar">
      <div class="label"><span>Progresso</span><span id="pct">0%</span></div>
      <div class="progress-track"><div class="progress-fill" id="pfill" style="width:0%"></div></div>
    </div>
  </aside>

  <main class="main">

    <!-- SEÇÃO 0: Abertura -->
    <div class="section active" id="sec-0">
      <div class="hero">
        <div class="lesson-tag"><span>●</span> Aula N · 2 horas</div>
        <h1>Título com palavra <em>em destaque</em></h1>
        <p class="subtitle">Subtítulo motivacional.</p>
        <div class="hero-meta">
          <div class="hero-meta-item">Disciplina: <span>Programação Web Básica</span></div>
          <div class="hero-meta-item">Pré-requisito: <span>[pré-req]</span></div>
          <div class="hero-meta-item">Nível: <span>Iniciante</span></div>
        </div>
      </div>
      <div class="objectives">
        <h3>Objetivos desta aula</h3>
        <ul class="obj-list">
          <li class="obj-item"><span class="obj-check done">✓</span> [Objetivo 1]</li>
        </ul>
      </div>
      <div class="content-section">
        <h2>[Título do primeiro tópico]</h2>
        <p>[Conteúdo]</p>
      </div>
      <div class="nav-buttons">
        <button class="nav-btn" disabled>← Anterior</button>
        <span class="step-pill">1 de N</span>
        <button class="nav-btn primary" onclick="goTo(1)">Próximo →</button>
      </div>
    </div>

    <!-- SEÇÕES DE CONTEÚDO: sec-1, sec-2, ... -->

    <!-- SEÇÃO N-1: Quiz -->
    <div class="section" id="sec-[N-1]">
      <div class="content-section">
        <h2>Exercícios</h2>
        <p>Teste seus conhecimentos sobre o conteúdo da aula.</p>
        <!-- quiz-cards aqui -->
      </div>
      <div class="nav-buttons">
        <button class="nav-btn" onclick="goTo([N-2])">← Anterior</button>
        <span class="step-pill">[N-1] de N</span>
        <button class="nav-btn primary" onclick="goTo([N])">Próximo →</button>
      </div>
    </div>

    <!-- SEÇÃO FINAL: Resumo -->
    <div class="section" id="sec-[N]">
      <div class="content-section">
        <h2>Resumo da Aula N</h2>
        <div class="summary-card">
          <h3>O que aprendemos hoje</h3>
          <ul class="summary-list">
            <li>[Item 1]</li>
          </ul>
        </div>
        <div class="pill-separator"><span>Próxima aula</span></div>
        <div class="callout info">
          <div class="callout-title">Aula N+1 — [Título]</div>
          [Descrição do que vem a seguir.]
        </div>
        <div class="callout tip">
          <div class="callout-title">Tarefa para casa</div>
          [Descrição da tarefa.]
        </div>
      </div>
      <div class="nav-buttons">
        <button class="nav-btn" onclick="goTo([N-1])">← Anterior</button>
        <span class="step-pill">N de N</span>
        <button class="nav-btn primary" onclick="goTo(0)" style="background:var(--purple);border-color:var(--purple);">↺ Recomeçar</button>
      </div>
    </div>

  </main>
</div>

<script>
  /* Navegação — copiar integralmente da seção 10 deste guia */
  /* Quiz feedbacks e função answer() — copiar da seção 9.2 */
  /* copyCode() — copiar da seção 9.3 */
  /* runDemo() / resetDemo() — copiar da seção 9.1, se houver demos */
</script>
</body>
</html>
```

---

*Documento gerado a partir da análise do tutorial `aula1-css-tutorial.html`. Versão 1.0.*
