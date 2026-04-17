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
