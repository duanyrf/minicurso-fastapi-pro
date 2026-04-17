import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from generate_slides import md_to_html


def test_bullet_list():
    md = "- Item um\n- Item dois\n- Item três"
    html = md_to_html(md)
    assert '<ul' in html
    assert '<li>Item um</li>' in html
    assert '<li>Item dois</li>' in html


def test_inline_code():
    md = "Use `display: flex` para layouts."
    html = md_to_html(md)
    assert '<code>display: flex</code>' in html


def test_bold():
    md = "Texto com **ênfase** aqui."
    html = md_to_html(md)
    assert '<strong>ênfase</strong>' in html


def test_code_block():
    md = "```python\ndef hello():\n    return 'world'\n```"
    html = md_to_html(md)
    assert 'class="code-block"' in html
    assert 'class="code-lang"' in html
    assert 'python' in html.lower()
    assert 'def hello()' in html


def test_blockquote():
    md = "> Dica importante aqui."
    html = md_to_html(md)
    assert 'class="callout' in html
    assert 'Dica importante aqui.' in html


def test_markdown_table():
    md = (
        "| Método | Semântica |\n"
        "|--------|----------|\n"
        "| GET    | Buscar   |\n"
        "| POST   | Criar    |"
    )
    html = md_to_html(md)
    assert '<table' in html
    assert '<th>' in html or '<th ' in html
    assert 'GET' in html
    assert 'Criar' in html


def test_empty_string():
    assert md_to_html("") == ""
