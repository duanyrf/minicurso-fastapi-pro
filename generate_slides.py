#!/usr/bin/env python3
"""Gerador de apresentações HTML e PDF para os slides do minicurso."""

from __future__ import annotations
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
