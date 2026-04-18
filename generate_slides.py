#!/usr/bin/env python3
"""Gerador de apresentações HTML e PDF para os slides do minicurso."""

from __future__ import annotations
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


# ---------------------------------------------------------------------------
# Estruturas de dados
# ---------------------------------------------------------------------------

@dataclass
class Slide:
    number: int
    name: str
    titulo: str
    subtitulo: Optional[str]
    conteudo_raw: str   # Markdown bruto do conteúdo visual
    fala_instrutor: str


@dataclass
class Module:
    number: str         # "M01", "M02", etc.
    title: str
    duration: str
    total_slides: int
    slides: list[Slide] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------

# Campos a ignorar como rótulos visuais (são metadados do roteiro, não conteúdo)
_LABEL_RE = re.compile(
    r'^\*\*(?:Conteúdo visual|Pontos do slide|Pontos|Destaque|'
    r'Caixa de destaque|Aviso|Tags visuais|Nota|'
    r'Explicação dos parâmetros|O que isso faz|'
    r'Call to action|Conteúdo):\*\*\s*',
    re.MULTILINE,
)


def _extract_field(text: str, field_name: str) -> Optional[str]:
    """Extrai o valor de um campo **Field:** do texto do slide."""
    pattern = rf'\*\*{re.escape(field_name)}:\*\*\s*(.*?)(?=\n\*\*|\Z)'
    m = re.search(pattern, text, re.DOTALL)
    if not m:
        return None
    return m.group(1).strip()


def _extract_fala(text: str) -> str:
    """Extrai o conteúdo após **Fala do instrutor:** até o fim do bloco."""
    m = re.search(r'\*\*Fala do instrutor:\*\*\s*([\s\S]+)', text)
    if not m:
        return ""
    return m.group(1).strip()


def _extract_conteudo(text: str) -> str:
    """Extrai tudo entre o cabeçalho (título/subtítulo) e a fala do instrutor."""
    # Remove campos de metadado do topo
    text = re.sub(r'\*\*Título:\*\*.*?\n', '', text)
    text = re.sub(r'\*\*Subtítulo:\*\*.*?\n', '', text)
    # Corta na fala do instrutor
    text = re.split(r'\*\*Fala do instrutor:\*\*', text)[0]
    # Remove rótulos de campo (mantém o conteúdo abaixo deles)
    text = _LABEL_RE.sub('', text)
    return text.strip()


def parse_module(text: str) -> Module:
    """Parseia o texto completo de um arquivo de slides e retorna um Module."""
    # Metadados do módulo
    num_m = re.search(r'\*\*Módulo:\*\*\s*(M\d+)', text)
    title_m = re.search(r'^# M\d+ — Roteiro de Slides:\s*(.+)', text, re.MULTILINE)
    dur_m = re.search(r'\*\*Duração estimada:\*\*\s*(.+)', text)
    total_m = re.search(r'\*\*Total de slides:\*\*\s*(\d+)', text)

    module = Module(
        number=num_m.group(1) if num_m else "M00",
        title=title_m.group(1).strip() if title_m else "Sem título",
        duration=dur_m.group(1).strip() if dur_m else "",
        total_slides=int(total_m.group(1)) if total_m else 0,
    )

    # Divide em blocos de slide pelo padrão "## Slide N — Nome"
    slide_pattern = re.compile(r'^## Slide (\d+) — (.+)$', re.MULTILINE)
    matches = list(slide_pattern.finditer(text))

    for i, match in enumerate(matches):
        slide_num = int(match.group(1))
        slide_name = match.group(2).strip()

        # Conteúdo do bloco vai até o próximo slide ou fim do texto
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end].strip()

        titulo = _extract_field(block, 'Título') or slide_name
        subtitulo = _extract_field(block, 'Subtítulo')
        fala = _extract_fala(block)
        conteudo = _extract_conteudo(block)

        module.slides.append(Slide(
            number=slide_num,
            name=slide_name,
            titulo=titulo,
            subtitulo=subtitulo,
            conteudo_raw=conteudo,
            fala_instrutor=fala,
        ))

    return module


# ---------------------------------------------------------------------------
# Renderer de Markdown → HTML
# ---------------------------------------------------------------------------

import html as _html_mod


def _escape(text: str) -> str:
    return _html_mod.escape(text)


def _inline(text: str) -> str:
    """Converte formatação inline: **bold**, `code`, *italic*."""
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    # Inline code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    return text


def _render_code_block(lang: str, code: str) -> str:
    lang_label = lang.upper() if lang else "CÓDIGO"
    escaped = _escape(code.rstrip())
    return (
        f'<div class="code-block">'
        f'<div class="code-header">'
        f'<span class="code-lang">{lang_label}</span>'
        f'</div>'
        f'<pre>{escaped}</pre>'
        f'</div>'
    )


def _render_table(lines: list[str]) -> str:
    """Converte linhas de tabela Markdown em HTML."""
    rows = []
    for line in lines:
        if re.match(r'^\|[-| :]+\|$', line.strip()):
            continue  # separador
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)

    if not rows:
        return ""

    thead_cells = "".join(f"<th>{_inline(_escape(c))}</th>" for c in rows[0])
    tbody_rows = ""
    for row in rows[1:]:
        cells = "".join(f"<td>{_inline(_escape(c))}</td>" for c in row)
        tbody_rows += f"<tr>{cells}</tr>"

    return (
        f'<table class="prop-table">'
        f'<thead><tr>{thead_cells}</tr></thead>'
        f'<tbody>{tbody_rows}</tbody>'
        f'</table>'
    )


def md_to_html(text: str) -> str:
    """Converte subset de Markdown para HTML usando os componentes do style guide."""
    if not text.strip():
        return ""

    lines = text.split('\n')
    output: list[str] = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # Bloco de código fenced
        fence_m = re.match(r'^```(\w*)', line)
        if fence_m:
            lang = fence_m.group(1)
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code_lines.append(lines[i])
                i += 1
            output.append(_render_code_block(lang, '\n'.join(code_lines)))
            i += 1
            continue

        # Tabela Markdown
        if line.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[-| :]+\|', lines[i + 1]):
            table_lines = []
            while i < len(lines) and lines[i].startswith('|'):
                table_lines.append(lines[i])
                i += 1
            output.append(_render_table(table_lines))
            continue

        # Blockquote → callout info
        if line.startswith('> '):
            content = _inline(_escape(line[2:]))
            output.append(f'<div class="callout info">{content}</div>')
            i += 1
            continue

        # Lista não-ordenada
        if line.startswith('- ') or line.startswith('* '):
            items: list[str] = []
            while i < len(lines) and (lines[i].startswith('- ') or lines[i].startswith('* ')):
                items.append(_inline(_escape(lines[i][2:])))
                i += 1
            li_html = "".join(f"<li>{item}</li>" for item in items)
            output.append(f'<ul class="slide-list">{li_html}</ul>')
            continue

        # Título H3
        if line.startswith('### '):
            output.append(f'<h3>{_inline(_escape(line[4:]))}</h3>')
            i += 1
            continue

        # Linha em branco
        if not line.strip():
            i += 1
            continue

        # Parágrafo genérico
        output.append(f'<p>{_inline(_escape(line))}</p>')
        i += 1

    return '\n'.join(output)


# ---------------------------------------------------------------------------
# Template HTML
# ---------------------------------------------------------------------------

CSS = """
:root {
  --bg:      #0f0f10;
  --bg2:     #17171a;
  --bg3:     #1e1e22;
  --bg4:     #26262c;
  --border:  #2e2e35;
  --border2: #3d3d47;
  --text:    #e8e8ec;
  --text2:   #9898a8;
  --text3:   #5a5a6e;
  --accent:  #6ee7b7;
  --accent2: #34d399;
  --accent3: #059669;
  --blue:    #60a5fa;
  --blue2:   #3b82f6;
  --orange:  #fb923c;
  --pink:    #f472b6;
  --yellow:  #fbbf24;
  --purple:  #a78bfa;
  --red:     #f87171;
  --radius:    10px;
  --radius-sm:  6px;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
  background: var(--bg);
  color: var(--text);
  font-family: 'DM Sans', sans-serif;
  font-size: 16px;
  line-height: 1.6;
  overflow: hidden;
  height: 100vh;
  width: 100vw;
}

/* ── Deck ─────────────────────────────────────── */
.deck {
  position: fixed;
  inset: 0;
  overflow: hidden;
}

.slide {
  position: absolute;
  inset: 0;
  display: none;
  flex-direction: column;
  padding: 3.5rem 5rem 5rem;
  overflow: hidden;
}

.slide.active { display: flex; }

/* ── Cover slide ──────────────────────────────── */
.slide.cover {
  justify-content: center;
  background: radial-gradient(ellipse at 20% 50%, rgba(110,231,183,.06) 0%, transparent 60%);
}

.cover-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(110,231,183,.08);
  border: 1px solid rgba(110,231,183,.2);
  color: var(--accent);
  font-size: 12px;
  padding: 4px 14px;
  border-radius: 99px;
  margin-bottom: 2rem;
  width: fit-content;
  letter-spacing: .04em;
}

.slide.cover h1 {
  font-family: 'Fraunces', serif;
  font-size: clamp(32px, 4.5vw, 58px);
  font-weight: 300;
  line-height: 1.15;
  color: var(--text);
  margin-bottom: 1.25rem;
  max-width: 820px;
}

.slide.cover h1 em {
  font-style: italic;
  color: var(--accent);
}

.cover-subtitle {
  font-size: clamp(15px, 1.8vw, 20px);
  color: var(--text2);
  max-width: 600px;
  line-height: 1.55;
}

.cover-meta {
  display: flex;
  gap: 2rem;
  margin-top: 2.5rem;
}

.cover-meta-item {
  font-size: 13px;
  color: var(--text3);
}

.cover-meta-item span {
  color: var(--text2);
  font-weight: 500;
}

/* ── Content slides ───────────────────────────── */
.slide-tag {
  font-size: 10px;
  font-weight: 500;
  letter-spacing: .1em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 1.25rem;
}

.slide h2 {
  font-family: 'Fraunces', serif;
  font-size: clamp(22px, 2.8vw, 34px);
  font-weight: 300;
  color: var(--text);
  margin-bottom: 1.5rem;
  padding-bottom: .75rem;
  border-bottom: 1px solid var(--border);
}

.slide h3 {
  font-size: 16px;
  font-weight: 500;
  color: var(--text);
  margin: 1rem 0 .5rem;
}

.slide p {
  font-size: 15px;
  color: var(--text2);
  margin-bottom: .75rem;
  line-height: 1.7;
}

.slide strong { color: var(--text); font-weight: 500; }

.slide-content {
  flex: 1;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  gap: .5rem;
}

/* ── Lists ────────────────────────────────────── */
.slide-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.slide-list li {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: clamp(14px, 1.5vw, 17px);
  color: var(--text2);
  line-height: 1.55;
}

.slide-list li::before {
  content: '→';
  color: var(--accent);
  flex-shrink: 0;
  margin-top: 1px;
  font-size: 14px;
}

/* ── Code ─────────────────────────────────────── */
.code-block {
  background: var(--bg3);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
  margin: .5rem 0;
}

.code-header {
  display: flex;
  align-items: center;
  padding: .45rem 1rem;
  background: var(--bg4);
  border-bottom: 1px solid var(--border);
}

.code-lang {
  font-size: 10px;
  color: var(--text3);
  font-family: 'DM Mono', monospace;
  text-transform: uppercase;
  letter-spacing: .08em;
}

pre {
  padding: 1rem 1.25rem;
  overflow-x: auto;
  font-family: 'DM Mono', monospace;
  font-size: clamp(11px, 1.1vw, 13.5px);
  line-height: 1.65;
  color: var(--text);
}

code {
  font-family: 'DM Mono', monospace;
  font-size: .85em;
  background: var(--bg3);
  border: 1px solid var(--border);
  padding: 1px 6px;
  border-radius: 4px;
  color: var(--accent);
}

/* ── Tables ───────────────────────────────────── */
.prop-table {
  width: 100%;
  border-collapse: collapse;
  font-size: clamp(13px, 1.3vw, 15px);
}

.prop-table th {
  text-align: left;
  padding: 8px 14px;
  background: var(--bg4);
  border-bottom: 1px solid var(--border);
  color: var(--text3);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: .06em;
  font-weight: 500;
}

.prop-table td {
  padding: 9px 14px;
  border-bottom: 1px solid var(--border);
  color: var(--text2);
  vertical-align: top;
}

.prop-table tr:last-child td { border-bottom: none; }
.prop-table tr:nth-child(even) td { background: var(--bg3); }

/* ── Callouts ─────────────────────────────────── */
.callout {
  border-radius: var(--radius-sm);
  padding: .85rem 1.15rem;
  margin: .5rem 0;
  font-size: clamp(13px, 1.3vw, 15px);
  line-height: 1.6;
  border-left: 3px solid var(--blue2);
  background: rgba(96,165,250,.07);
  color: #93c5fd;
}

/* ── Controls (rodapé) ────────────────────────── */
.controls {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  height: 44px;
  background: var(--bg2);
  border-top: 1px solid var(--border);
  display: flex;
  align-items: center;
  padding: 0 2rem;
  gap: 1.25rem;
  z-index: 100;
}

.slide-counter {
  font-size: 12px;
  color: var(--text3);
  font-variant-numeric: tabular-nums;
  min-width: 55px;
}

.progress-track {
  flex: 1;
  height: 3px;
  background: var(--bg4);
  border-radius: 99px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--accent3), var(--accent));
  border-radius: 99px;
  transition: width .35s ease;
  width: 0%;
}

.keys-hint {
  font-size: 11px;
  color: var(--text3);
  letter-spacing: .04em;
}

.notes-indicator {
  font-size: 11px;
  color: var(--text3);
  cursor: pointer;
  padding: 3px 8px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  transition: all .15s;
  user-select: none;
}

.notes-indicator:hover,
.notes-indicator.active {
  color: var(--accent);
  border-color: var(--accent3);
}

/* ── Notes panel ──────────────────────────────── */
.notes-panel {
  position: fixed;
  top: 0;
  right: -360px;
  width: 360px;
  bottom: 44px;
  background: var(--bg2);
  border-left: 1px solid var(--border);
  z-index: 200;
  transition: right .3s ease;
  display: flex;
  flex-direction: column;
}

.notes-panel.open { right: 0; }

.notes-header {
  padding: 1rem 1.25rem;
  border-bottom: 1px solid var(--border);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: .08em;
  color: var(--text3);
}

.notes-body {
  flex: 1;
  overflow-y: auto;
  padding: 1.25rem;
  font-size: 14px;
  color: var(--text2);
  line-height: 1.7;
  white-space: pre-wrap;
}

/* ── Scrollbar ────────────────────────────────── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--bg4); border-radius: 99px; }

/* ── Print / PDF ──────────────────────────────── */
@media print {
  body { overflow: visible; height: auto; }
  .deck { position: static; overflow: visible; }
  .slide {
    display: block !important;
    position: relative !important;
    height: 720px;
    width: 1280px;
    page-break-after: always;
    overflow: hidden;
    padding: 3.5rem 5rem 4.5rem;
  }
  .slide:last-child { page-break-after: avoid; }
  .controls, .notes-panel { display: none !important; }
}
"""

FONTS_URL = (
    "https://fonts.googleapis.com/css2?family=DM+Mono:ital,wght@0,400;0,500;1,400"
    "&family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,600;1,9..144,300"
    "&family=DM+Sans:wght@400;500&display=swap"
)

NAV_JS = """
const slides = document.querySelectorAll('.slide');
const notes = NOTES_PLACEHOLDER;
let cur = 0;
const visited = new Set([0]);

function goTo(n) {
  slides[cur].classList.remove('active');
  cur = Math.max(0, Math.min(n, slides.length - 1));
  slides[cur].classList.add('active');
  visited.add(cur);
  updateUI();
  window.scrollTo(0, 0);
}

function updateUI() {
  document.querySelector('.slide-counter').textContent = (cur + 1) + ' / ' + slides.length;
  const pct = slides.length > 1 ? (cur / (slides.length - 1)) * 100 : 100;
  document.querySelector('.progress-fill').style.width = pct + '%';
  document.querySelector('.notes-body').textContent = notes[cur] || '';
}

function toggleNotes() {
  const panel = document.querySelector('.notes-panel');
  const btn   = document.querySelector('.notes-indicator');
  panel.classList.toggle('open');
  btn.classList.toggle('active');
}

function toggleFullscreen() {
  if (!document.fullscreenElement) {
    document.documentElement.requestFullscreen();
  } else {
    document.exitFullscreen();
  }
}

document.addEventListener('keydown', e => {
  const tag = e.target.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA') return;
  if (e.key === 'ArrowRight' || e.key === ' ')  { e.preventDefault(); goTo(cur + 1); }
  if (e.key === 'ArrowLeft')                     { e.preventDefault(); goTo(cur - 1); }
  if (e.key === 'n' || e.key === 'N')            toggleNotes();
  if (e.key === 'f' || e.key === 'F')            toggleFullscreen();
  if (e.key === 'Home')                          { e.preventDefault(); goTo(0); }
  if (e.key === 'End')                           { e.preventDefault(); goTo(slides.length - 1); }
});

updateUI();
"""


def _render_cover(slide: Slide, module: Module) -> str:
    subtitle_html = f'<p class="cover-subtitle">{_escape(slide.subtitulo)}</p>' if slide.subtitulo else ''
    return (
        f'<div class="cover-tag">● {module.number} · {_escape(module.duration)}</div>'
        f'<h1>{_inline(_escape(slide.titulo))}</h1>'
        f'{subtitle_html}'
        f'<div class="cover-meta">'
        f'<div class="cover-meta-item">Módulo: <span>{_escape(module.number)}</span></div>'
        f'<div class="cover-meta-item">Total: <span>{module.total_slides} slides</span></div>'
        f'</div>'
    )


def _render_content_slide(slide: Slide, module: Module) -> str:
    content_html = md_to_html(slide.conteudo_raw)
    return (
        f'<div class="slide-tag">{module.number} · {_escape(module.duration)}</div>'
        f'<h2>{_inline(_escape(slide.titulo))}</h2>'
        f'<div class="slide-content">{content_html}</div>'
    )


def render_html(module: Module) -> str:
    """Gera o HTML completo da apresentação de um módulo."""
    slides_html_parts = []
    notes_list = []

    for i, slide in enumerate(module.slides):
        active = ' active' if i == 0 else ''
        is_cover = i == 0
        cover_class = ' cover' if is_cover else ''

        inner = _render_cover(slide, module) if is_cover else _render_content_slide(slide, module)
        slides_html_parts.append(
            f'<div class="slide{cover_class}{active}" id="slide-{i}">{inner}</div>'
        )
        notes_list.append(slide.fala_instrutor)

    slides_html = '\n'.join(slides_html_parts)
    notes_json = json.dumps(notes_list, ensure_ascii=False)
    js = NAV_JS.replace('NOTES_PLACEHOLDER', notes_json)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_escape(module.number)} — {_escape(module.title)}</title>
<link href="{FONTS_URL}" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<div class="deck">
{slides_html}
</div>
<div class="controls">
  <span class="slide-counter">1 / {len(module.slides)}</span>
  <div class="progress-track"><div class="progress-fill"></div></div>
  <span class="keys-hint">← → N F</span>
  <span class="notes-indicator" onclick="toggleNotes()">📝 Notas</span>
</div>
<div class="notes-panel">
  <div class="notes-header">Notas do Instrutor</div>
  <div class="notes-body"></div>
</div>
<script>
{js}
</script>
</body>
</html>"""


# ---------------------------------------------------------------------------
# Gerador de PDF
# ---------------------------------------------------------------------------

def generate_pdfs(html_files: list[Path]) -> list[Path]:
    """Converte lista de arquivos HTML em PDFs usando Playwright (Chromium)."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERRO: playwright não instalado.")
        print("Execute: pip install playwright && playwright install chromium")
        sys.exit(1)

    pdf_files: list[Path] = []

    if not html_files:
        return pdf_files

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        context = browser.new_context()

        for html_file in html_files:
            page = context.new_page()
            try:
                uri = html_file.resolve().as_uri()
                page.goto(uri)
                page.wait_for_load_state('networkidle', timeout=15_000)

                pdf_path = html_file.with_suffix('.pdf')
                page.pdf(
                    path=str(pdf_path),
                    width='1280px',
                    height='720px',
                    print_background=True,
                )
                pdf_files.append(pdf_path)
                print(f"  PDF: {pdf_path.name}")
            except Exception as e:
                print(f"  ERRO ao gerar PDF para {html_file.name}: {e}")
            finally:
                page.close()

        context.close()
        browser.close()

    return pdf_files


# ---------------------------------------------------------------------------
# Orquestrador principal
# ---------------------------------------------------------------------------

def main() -> None:
    slides_dir = Path('pipeline/05-slides')
    output_dir = slides_dir / 'presentations'
    output_dir.mkdir(exist_ok=True)

    md_files = sorted(slides_dir.glob('M*-slides.md'))
    if not md_files:
        print(f"Nenhum arquivo .md encontrado em {slides_dir}")
        sys.exit(1)

    print(f"Encontrados {len(md_files)} módulos\n")

    # 1. Gerar HTMLs
    html_files: list[Path] = []
    for md_file in md_files:
        try:
            print(f"Processando {md_file.name}...")
            text = md_file.read_text(encoding='utf-8')
            module = parse_module(text)
            html = render_html(module)

            html_file = output_dir / md_file.name.replace('.md', '.html')
            html_file.write_text(html, encoding='utf-8')
            html_files.append(html_file)
            print(f"  HTML: {html_file.name} ({len(module.slides)} slides)")
        except Exception as e:
            print(f"  ERRO ao processar {md_file.name}: {e}")

    # 2. Gerar PDFs
    print(f"\nGerando PDFs com Playwright...")
    pdf_files = generate_pdfs(html_files)

    print(f"\nConcluido: {len(html_files)} HTMLs e {len(pdf_files)} PDFs em {output_dir}")


if __name__ == '__main__':
    main()
