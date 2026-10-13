"""Testes do contrato de canonicalização, da cadeia e da correção append-only."""
import json
from pathlib import Path

import pytest

from selo.canonico import canonico, hashes
from selo.registro import adicionar, buscar, conferir_cadeia, raiz_do_dia

HTML = '<p class="a" data-track="x">Olá  mundo</p>\r\n<script>evil()</script>\n\n\n<p>fim</p>'


def test_canonico_ignora_ruido():
    a = hashes(HTML)
    b = hashes('<p>Olá mundo</p>\n\n<p>fim</p>')
    assert a == b
    assert "evil" not in canonico(HTML)[0]


def test_mudanca_de_palavra_muda_hash():
    assert hashes("<p>a</p>") != hashes("<p>b</p>")


def test_nfc():
    assert hashes("<p>é</p>") == hashes("<p>é</p>")


def _meta(url="https://x/a", **kw):
    return {"url": url, "prompt_sha256": "ab", **kw}


def test_cadeia_e_adulteracao(tmp_path: Path):
    r = tmp_path / "r.jsonl"
    adicionar("<p>1</p>", _meta(), r, "2026-10-13T10:00:00Z")
    adicionar("<p>2</p>", _meta("https://x/b"), r, "2026-10-13T11:00:00Z")
    assert conferir_cadeia(r) == []
    linhas = r.read_text().splitlines()
    adulterada = json.loads(linhas[0])
    adulterada["texto_sha256"] = "0" * 64
    r.write_text(json.dumps(adulterada) + "\n" + linhas[1] + "\n")
    assert conferir_cadeia(r)


def test_correcao_nova_versao_sem_editar(tmp_path: Path):
    r = tmp_path / "r.jsonl"
    v1 = adicionar("<p>1</p>", _meta(), r, "2026-10-13T10:00:00Z")
    with pytest.raises(ValueError):
        adicionar("<p>1b</p>", _meta(), r, "2026-10-14T10:00:00Z")
    v2 = adicionar("<p>1b</p>", _meta(correcao="erro de data"), r, "2026-10-14T10:00:00Z")
    assert v2["versao"] == 2 and v2["versao_anterior_sha256"] == v1["linha_sha256"]
    assert len(buscar("https://x/a", r)) == 2 and conferir_cadeia(r) == []


def test_lista_branca(tmp_path: Path):
    with pytest.raises(ValueError):
        adicionar("<p>1</p>", _meta(prompt="TEXTO SECRETO"), tmp_path / "r.jsonl")


def test_raiz_do_dia(tmp_path: Path):
    r = tmp_path / "r.jsonl"
    assert raiz_do_dia("2026-10-13", r) is None
    adicionar("<p>1</p>", _meta(), r, "2026-10-13T10:00:00Z")
    adicionar("<p>2</p>", _meta("https://x/b"), r, "2026-10-13T11:00:00Z")
    assert len(raiz_do_dia("2026-10-13", r)) == 64
