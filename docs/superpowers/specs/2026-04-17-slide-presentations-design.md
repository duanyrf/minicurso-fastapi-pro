# Design: Geração de Apresentações de Slides (HTML + PDF)

**Data:** 2026-04-17  
**Status:** Aprovado

---

## Objetivo

Converter os 8 arquivos Markdown de roteiros de slides (`pipeline/05-slides/M01–M08-slides.md`) em apresentações interativas HTML e PDFs, ambos com tema dark alinhado ao `guides/tutorial-style-guide.md`.

---

## Arquitetura

### Script principal

`generate_slides.py` na raiz do projeto. Execução:

```bash
python generate_slides.py
```

Saída em `pipeline/05-slides/presentations/`:

```
presentations/
  M01-slides.html
  M01-slides.pdf
  M02-slides.html
  M02-slides.pdf
  ...
  M08-slides.html
  M08-slides.pdf
```

### Dependências

- Python 3.12 (já disponível)
- `playwright` Python package — o script verifica e instrui o usuário a rodar `pip install playwright && playwright install chromium` caso não esteja instalado (não instala automaticamente)
- Google Fonts (DM Sans, Fraunces, DM Mono) — única dependência de rede, igual ao style guide

---

## Parser

Cada arquivo `M0X-slides.md` tem estrutura:

```
# MXX — Roteiro de Slides: Título do Módulo
**Módulo:** MXX
**Duração estimada:** X minutos
**Total de slides:** N

---

## Slide 1 — Nome do Slide
**Título:** ...
**Subtítulo:** ...        (opcional)
**Conteúdo visual:** ... (texto, tabelas MD, blocos de código, listas, callouts >)
**Fala do instrutor:** "..."
```

O parser usa regex para:
1. Extrair metadados do módulo (número, título, duração, total de slides)
2. Dividir o documento em blocos por `## Slide N`
3. Para cada bloco, extrair: título, subtítulo, conteúdo visual, fala do instrutor
4. Converter Markdown do conteúdo visual para HTML inline (tabelas, code blocks, listas, blockquotes)

---

## HTML Gerado

### Características

- **Self-contained:** tudo embutido em um único arquivo `.html`; única dependência externa = Google Fonts
- **Sem bibliotecas externas JS** (sem Reveal.js, sem dependências npm)
- **Tema dark:** exatamente as mesmas variáveis CSS do style guide (`--bg`, `--bg2`, `--bg3`, `--bg4`, `--accent`, `--text`, etc.)
- **Fontes:** DM Sans (corpo), Fraunces (títulos), DM Mono (código)

### Layout de cada slide

```
┌─────────────────────────────────────────┐
│  [TAG DO MÓDULO]                        │
│                                         │
│  Título do Slide (Fraunces)             │
│  Subtítulo (DM Sans, text2)             │
│                                         │
│  [Conteúdo principal: bullets/tabela/   │
│   código/callout]                       │
│                                         │
│─────────────────────────────────────────│
│  ← →  [barra de progresso]  N / Total  │
└─────────────────────────────────────────┘
```

### Tipos de slide

| Tipo | Quando | Características |
|---|---|---|
| Capa | Slide 1 de cada módulo | Título grande Fraunces, subtítulo, tag de módulo |
| Conteúdo | Demais slides | h2 no topo, área de conteúdo flexível |
| Resumo | Último slide | Summary card com bullets `→` |

### Controles de teclado

| Tecla | Ação |
|---|---|
| `→` / `Espaço` | Próximo slide |
| `←` | Slide anterior |
| `N` | Abre/fecha painel de notas do instrutor |
| `F` | Fullscreen |
| `Home` / `End` | Primeiro / último slide |

### Painel de notas

- Drawer deslizante à direita (tecla N)
- Fundo `--bg2`, borda `--border`
- Exibe a "Fala do instrutor" formatada
- Ícone de microfone no rodapé indica que há notas no slide atual

---

## PDF Gerado

### Método

Playwright (Chromium headless) abre cada HTML gerado e chama `page.pdf()` com:

- `width: 1280px, height: 720px` (16:9 exato — ideal para apresentações)
- `print_background: True` para preservar cores do tema dark
- `@media print` no CSS: uma página por slide, oculta controles de teclado e painel de notas

### CSS de impressão

```css
@media print {
  .slide { display: block !important; page-break-after: always; }
  .controls, .notes-panel, .notes-toggle { display: none !important; }
  body { overflow: visible; }
}
```

---

## Componentes de Conteúdo

O parser converte Markdown para os mesmos componentes visuais do style guide:

| Elemento MD | Componente HTML |
|---|---|
| `\`\`\`lang ... \`\`\`` | `.code-block` com header de linguagem |
| `\| tabela \|` | `.prop-table` ou `.compare-table` |
| `> texto` | `.callout.info` |
| `- item` | Lista com marcadores accent |
| `**texto**` | `<strong>` colorido |
| `\`inline\`` | `<code>` styled |

---

## Fluxo de Execução do Script

```
1. Escanear pipeline/05-slides/*.md
2. Para cada arquivo:
   a. parse_module(arquivo) → Module(slides=[Slide(...)])
   b. render_html(module) → string HTML
   c. Salvar HTML em presentations/
3. Para cada HTML gerado:
   a. Playwright abre o arquivo
   b. page.pdf() → salva PDF em presentations/
5. Fechar Playwright
```

---

## Fora de Escopo

- Animações entre slides
- Múltiplos temas
- Exportação para PowerPoint/PPTX
- Servidor web para as apresentações
