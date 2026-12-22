# SPDX-License-Identifier: MIT
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The verifier compares the day root with the stamped one; the append-only guard really compares.

Purpose
-------
Checks (1) ``conferir_raiz`` and the day-root line and exit code of ``verificar.py``; (2) the
append-only guard ``anexo.py`` against a scratch git history; (3) that the version is written
once in the code and every metadata file and README agrees with it.

Inputs
------
``selo/``, ``verificar.py``, ``anexo.py``, ``CITATION.cff``, ``codemeta.json``, ``.zenodo.json``,
the five README files. A scratch copy of the code in a temporary directory.

Outputs
-------
Test results only; nothing is written to the repository.

How to run
----------
``python3 -m pytest tests`` or ``python3 run_all.py`` from the repository root.

Status
------
Behaviour checks added with version 0.1.1.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/mundo-politico-selo
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from selo import __version__
from selo.registro import _linhas, adicionar, conferir_raiz, raiz_do_dia, so_cresceu

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://example.org/a"
DIA = "2026-01-01"


def _hora(dia: str) -> str:
    """A registration time of ``dia`` in the format the record stores."""
    return datetime.fromisoformat(dia).replace(hour=12, minute=30, second=45).strftime("%Y-%m-%dT%H:%M:%SZ")


AGORA = _hora(DIA)
PAGINA = "<p>texto</p>"


def _copia(destino: Path) -> Path:
    """A scratch copy of the code, so a record can be written without touching the repository."""
    repo = destino / "repo"
    repo.mkdir()
    shutil.copytree(RAIZ / "selo", repo / "selo", ignore=shutil.ignore_patterns("__pycache__"))
    for nome in ("verificar.py", "anexo.py"):
        shutil.copy(RAIZ / nome, repo / nome)
    (repo / "registro").mkdir()
    (repo / "carimbos").mkdir()
    return repo


def _verifica(repo: Path) -> subprocess.CompletedProcess:
    (repo / "pagina.html").write_text(f"<!--selo:ini-->{PAGINA}<!--selo:fim-->", encoding="utf-8")
    return subprocess.run(
        [sys.executable, "verificar.py", URL, "--html", "pagina.html"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )


def _registra(repo: Path) -> str:
    arq = repo / "registro" / "registro.jsonl"
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    raiz = raiz_do_dia(DIA, arq)
    assert raiz is not None
    return raiz


def test_the_day_root_matches_when_the_stamped_file_is_the_recomputed_root(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    raiz = _registra(repo)
    (repo / "carimbos" / f"{DIA}.root").write_text(raiz + "\n", encoding="utf-8")
    assert conferir_raiz(DIA, repo / "carimbos", repo / "registro" / "registro.jsonl") is None
    r = _verifica(repo)
    assert f"raiz do dia {DIA}: confere" in r.stdout
    assert r.returncode == 0


def test_a_day_root_that_differs_from_the_stamped_one_gives_exit_code_four(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    _registra(repo)
    (repo / "carimbos" / f"{DIA}.root").write_text("0" * 64 + "\n", encoding="utf-8")
    r = _verifica(repo)
    assert "INALTERADO" in r.stdout
    assert f"raiz do dia {DIA}: NÃO CONFERE" in r.stdout
    assert r.returncode == 4


def test_a_rewritten_last_line_passes_the_chain_and_is_caught_by_the_root(tmp_path: Path) -> None:
    """The case the chain check cannot see: the last line is replaced and re-hashed."""
    repo = _copia(tmp_path)
    arq = repo / "registro" / "registro.jsonl"
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    carimbada = raiz_do_dia(DIA, arq)
    (repo / "carimbos" / f"{DIA}.root").write_text(f"{carimbada}\n", encoding="utf-8")
    arq.unlink()
    adicionar("<p>outro texto</p>", {"url": URL}, arq, AGORA)
    r = _verifica(repo)
    assert "cadeia: íntegra" in r.stdout
    assert "ALTERADO" in r.stdout
    assert f"raiz do dia {DIA}: NÃO CONFERE" in r.stdout
    assert r.returncode == 1


def test_a_missing_root_file_is_reported_not_skipped(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    _registra(repo)
    assert "ausente" in (conferir_raiz(DIA, repo / "carimbos", repo / "registro" / "registro.jsonl") or "")
    r = _verifica(repo)
    assert f"raiz do dia {DIA}: NÃO CONFERE" in r.stdout
    assert r.returncode == 4


def test_so_cresceu_accepts_only_a_text_that_starts_with_the_old_one() -> None:
    assert so_cresceu("", "a\n")
    assert so_cresceu("a\nb\n", "a\nb\nc\n")
    assert not so_cresceu("a\nb\n", "a\nB\nc\n")
    assert not so_cresceu("a\nb\n", "a\n")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-c", "user.email=scratch@" + "example.org", "-c", "user.name=t", "-c", "commit.gpgsign=false", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )


def _anexo(repo: Path, base: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "anexo.py", base], cwd=repo, capture_output=True, text=True, check=False
    )


def test_the_append_only_guard_compares_the_record_with_a_base_commit(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    arq = repo / "registro" / "registro.jsonl"
    _git(repo, "init", "-q", "-b", "main")
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    raiz = raiz_do_dia(DIA, arq)
    (repo / "carimbos" / f"{DIA}.root").write_text(f"{raiz}\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD").stdout.strip()

    adicionar("<p>v2</p>", {"url": URL, "correcao": "typo"}, arq, _hora("2026-01-02"))
    _git(repo, "commit", "-qam", "grow")
    r = _anexo(repo, base)
    assert r.returncode == 0, r.stdout
    assert "só cresceu" in r.stdout

    linhas = arq.read_text(encoding="utf-8").splitlines()
    linhas[0] = linhas[0].replace("example.org", "example.com")
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    _git(repo, "commit", "-qam", "edit an old line")
    r = _anexo(repo, base)
    assert r.returncode == 1
    assert "uma linha antiga mudou ou sumiu" in r.stdout


def test_the_append_only_guard_flags_a_changed_stamped_root_and_a_missing_base(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    _git(repo, "init", "-q", "-b", "main")
    raiz_arq = repo / "carimbos" / f"{DIA}.root"
    raiz_arq.write_text("a" * 64 + "\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD").stdout.strip()
    raiz_arq.write_text("b" * 64 + "\n", encoding="utf-8")
    _git(repo, "commit", "-qam", "change the root")
    r = _anexo(repo, base)
    assert r.returncode == 1
    assert "raiz carimbada alterada ou removida" in r.stdout
    assert _anexo(repo, "0" * 40).returncode == 2


def test_the_version_is_the_same_everywhere() -> None:
    cff = re.search(r'^version:\s*"?([^"\n]+)"?', (RAIZ / "CITATION.cff").read_text(encoding="utf-8"), re.MULTILINE)
    assert cff and cff.group(1) == __version__
    assert json.loads((RAIZ / "codemeta.json").read_text(encoding="utf-8"))["version"] == __version__
    assert json.loads((RAIZ / ".zenodo.json").read_text(encoding="utf-8"))["version"] == __version__
    for nome in ("README.md", "README.pt-BR.md", "README.es.md", "README.it.md", "README.he.md"):
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        assert f"version-{__version__}--beta" in texto, nome
        assert f"version = {{{__version__}}}" in texto, nome
        assert not re.search(r"\b0\.1\.0\b", texto), nome


def _carimba(repo: Path, dia: str) -> None:
    """Write ``carimbos/<dia>.root`` with the root recomputed from the record."""
    raiz = raiz_do_dia(dia, repo / "registro" / "registro.jsonl")
    (repo / "carimbos" / f"{dia}.root").write_text(f"{raiz}\n", encoding="utf-8")


def test_a_deleted_correction_is_caught_by_the_root_of_its_day(tmp_path: Path) -> None:
    """Version 2 is registered and stamped on day 2; its line is then removed from the record."""
    repo = _copia(tmp_path)
    arq = repo / "registro" / "registro.jsonl"
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    _carimba(repo, DIA)
    adicionar("<p>v2</p>", {"url": URL, "correcao": "typo"}, arq, _hora("2026-01-02"))
    _carimba(repo, "2026-01-02")
    arq.write_text(arq.read_text(encoding="utf-8").split("\n")[0] + "\n", encoding="utf-8")
    r = _verifica(repo)
    assert "cadeia: íntegra" in r.stdout
    assert "INALTERADO" in r.stdout
    assert "raiz do dia 2026-01-02: NÃO CONFERE" in r.stdout
    assert r.returncode == 4


def test_the_day_of_the_version_the_page_shows_is_checked_too(tmp_path: Path) -> None:
    """An older version on the page: the root of the day that version was registered must match."""
    repo = _copia(tmp_path)
    arq = repo / "registro" / "registro.jsonl"
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    adicionar("<p>v2</p>", {"url": URL, "correcao": "typo"}, arq, _hora("2026-01-02"))
    _carimba(repo, DIA)
    _carimba(repo, "2026-01-02")
    (repo / "carimbos" / f"{DIA}.root").write_text("f" * 64 + "\n", encoding="utf-8")
    r = _verifica(repo)
    assert "DESATUALIZADO" in r.stdout
    assert f"raiz do dia {DIA}: NÃO CONFERE" in r.stdout
    assert r.returncode == 3


def test_a_unicode_line_separator_inside_a_field_does_not_break_the_record(tmp_path: Path) -> None:
    """``str.splitlines`` also splits on U+2028; the record is split on newline only."""
    arq = tmp_path / "registro.jsonl"
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    adicionar("<p>v2</p>", {"url": URL, "correcao": "line\u2028separator"}, arq, _hora("2026-01-02"))
    assert len(_linhas(arq)) == 2


def test_the_stamping_script_refuses_a_day_that_has_not_ended(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    shutil.copy(RAIZ / "carimbar.py", repo / "carimbar.py")
    r = subprocess.run(
        [sys.executable, "carimbar.py", "2999-01-01"], cwd=repo, capture_output=True, text=True, check=False
    )
    assert r.returncode != 0
    assert "ainda não terminou" in r.stderr
    assert not (repo / "carimbos" / "2999-01-01.root").exists()


def test_the_append_only_guard_flags_a_symlinked_root_and_a_changed_line_ending(tmp_path: Path) -> None:
    repo = _copia(tmp_path)
    arq = repo / "registro" / "registro.jsonl"
    _git(repo, "init", "-q", "-b", "main")
    adicionar(PAGINA, {"url": URL}, arq, AGORA)
    _carimba(repo, DIA)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD").stdout.strip()

    arq.write_bytes(arq.read_bytes().replace(b"\n", b"\r\n"))
    _git(repo, "commit", "-qam", "crlf")
    r = _anexo(repo, base)
    assert r.returncode == 1
    assert "uma linha antiga mudou ou sumiu" in r.stdout

    _git(repo, "reset", "-q", "--hard", base)
    raiz = repo / "carimbos" / f"{DIA}.root"
    raiz.unlink()
    os.symlink("../registro/registro.jsonl", raiz)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "symlink")
    r = _anexo(repo, base)
    assert r.returncode == 1
    assert "raiz carimbada alterada ou removida" in r.stdout
