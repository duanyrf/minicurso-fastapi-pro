import textwrap
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from generate_slides import parse_module, Slide, Module


SAMPLE_MD = textwrap.dedent("""\
    # M01 — Roteiro de Slides: Fundamentos de APIs

    **Módulo:** M01
    **Duração estimada:** 15 minutos
    **Total de slides:** 2

    ---

    ## Slide 1 — Capa

    **Título:** Fundamentos de APIs Web Backend e REST
    **Subtítulo:** O que você precisa saber antes de codar

    **Fala do instrutor:**
    "Texto da fala do instrutor aqui."

    ---

    ## Slide 2 — O que é uma API?

    **Título:** O que é uma API Web Backend?

    **Conteúdo visual:**
    - API = contrato de comunicação entre sistemas
    - Backend expõe funcionalidades via HTTP

    **Fala do instrutor:**
    "Segunda fala aqui."
""")


def test_parse_module_metadata():
    module = parse_module(SAMPLE_MD)
    assert module.number == "M01"
    assert module.title == "Fundamentos de APIs"
    assert module.duration == "15 minutos"
    assert module.total_slides == 2


def test_parse_slide_count():
    module = parse_module(SAMPLE_MD)
    assert len(module.slides) == 2


def test_parse_cover_slide():
    module = parse_module(SAMPLE_MD)
    slide = module.slides[0]
    assert slide.number == 1
    assert slide.titulo == "Fundamentos de APIs Web Backend e REST"
    assert slide.subtitulo == "O que você precisa saber antes de codar"
    assert "Texto da fala" in slide.fala_instrutor


def test_parse_content_slide():
    module = parse_module(SAMPLE_MD)
    slide = module.slides[1]
    assert slide.number == 2
    assert slide.titulo == "O que é uma API Web Backend?"
    assert slide.subtitulo is None
    assert "contrato" in slide.conteudo_raw
    assert "Segunda fala" in slide.fala_instrutor
