"""Registro append-only encadeado por hash (registro/registro.jsonl) e raiz diária."""
from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from .canonico import hashes, json_canonico, sha256

RAIZ = Path(__file__).resolve().parent.parent
REGISTRO = RAIZ / "registro" / "registro.jsonl"
GENESIS = "0" * 64
# Campos aceitos (lista branca): nada além disto entra no repo público.
CAMPOS = {"url", "video_id", "publicado_em", "fontes", "prompt_id", "prompt_sha256",
          "validadores", "modelo", "correcao"}


def _linhas(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    # só "\n" separa linhas: splitlines() também quebraria em U+2028 dentro de um campo
    return [json.loads(x) for x in caminho.read_text(encoding="utf-8").split("\n") if x.strip()]


def hash_linha(linha: dict) -> str:
    """Hash da linha sem o próprio campo `linha_sha256`."""
    return sha256(json_canonico({k: v for k, v in linha.items() if k != "linha_sha256"}))


def adicionar(html: str, meta: dict, caminho: Path = REGISTRO, agora: str | None = None) -> dict:
    """Acrescenta uma versão do artigo. Mesma URL de novo = nova versão (correção), nunca edição."""
    extra = set(meta) - CAMPOS
    if extra:
        raise ValueError(f"campos fora da lista branca: {sorted(extra)}")
    if not meta.get("url"):
        raise ValueError("url obrigatória")
    existentes = _linhas(caminho)
    anteriores = [x for x in existentes if x["url"] == meta["url"]]
    versao = len(anteriores) + 1
    if versao > 1 and not meta.get("correcao"):
        raise ValueError("nova versão de URL já registrada exige `correcao` (motivo)")
    linha = {
        **meta,
        **hashes(html),
        "versao": versao,
        "versao_anterior_sha256": anteriores[-1]["linha_sha256"] if anteriores else None,
        "registrado_em": agora or datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "anterior_sha256": existentes[-1]["linha_sha256"] if existentes else GENESIS,
    }
    linha["linha_sha256"] = hash_linha(linha)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("a", encoding="utf-8") as f:
        f.write(json_canonico(linha) + "\n")
    return linha


def conferir_cadeia(caminho: Path = REGISTRO) -> list[str]:
    """Lista de problemas da cadeia (vazia = íntegra)."""
    erros, prev = [], GENESIS
    for i, x in enumerate(_linhas(caminho), 1):
        if x.get("anterior_sha256") != prev:
            erros.append(f"linha {i}: elo quebrado")
        if hash_linha(x) != x.get("linha_sha256"):
            erros.append(f"linha {i}: conteúdo alterado")
        prev = x.get("linha_sha256", "")
    return erros


def raiz_do_dia(dia: str, caminho: Path = REGISTRO) -> str | None:
    """Raiz Merkle (pares, último duplicado) das linhas registradas no dia AAAA-MM-DD."""
    nivel = [x["linha_sha256"] for x in _linhas(caminho) if x["registrado_em"].startswith(dia)]
    if not nivel:
        return None
    while len(nivel) > 1:
        if len(nivel) % 2:
            nivel.append(nivel[-1])
        nivel = [sha256(nivel[i] + nivel[i + 1]) for i in range(0, len(nivel), 2)]
    return nivel[0]


def conferir_raiz(dia: str, raizes: Path | None = None, caminho: Path = REGISTRO) -> str | None:
    """Compara a raiz do dia recalculada do registro com a gravada em ``carimbos/<dia>.root``.

    Devolve ``None`` se conferem; senão, o motivo (arquivo ausente ou raiz diferente).
    """
    pasta = raizes if raizes is not None else RAIZ / "carimbos"
    esperada = raiz_do_dia(dia, caminho)
    if esperada is None:
        return f"nenhuma linha registrada em {dia}"
    arq = pasta / f"{dia}.root"
    if not arq.exists():
        return f"{arq.name} ausente"
    gravada = arq.read_text(encoding="utf-8").strip()
    if gravada != esperada:
        return f"raiz recalculada {esperada[:16]}… difere da carimbada {gravada[:16]}…"
    return None


def dias_carimbados(raizes: Path | None = None) -> list[str]:
    """Dias (AAAA-MM-DD) que têm um arquivo ``carimbos/<dia>.root``."""
    pasta = raizes if raizes is not None else RAIZ / "carimbos"
    return sorted(x.name[: -len(".root")] for x in pasta.glob("*.root"))


def so_cresceu(antes: str | bytes, depois: str | bytes) -> bool:
    """O conteúdo novo do registro começa, byte a byte, pelo antigo (só acrescentou linhas)."""
    return depois.startswith(antes)


def buscar(url: str, caminho: Path = REGISTRO) -> list[dict]:
    """Versões registradas de uma URL."""
    return [x for x in _linhas(caminho) if x["url"] == url]
