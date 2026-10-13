"""Canonicalização do corpo do artigo e hashes (contrato único do registrador e do verificador)."""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from html.parser import HTMLParser

_SKIP = {"script", "style"}
_TRACK = re.compile(r"^(on\w+|data-.*|id|class|style)$")


class _Limpa(HTMLParser):
    """Reemite o HTML sem scripts, estilos e atributos de rastreio/estilo."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.texto: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in _SKIP:
            self._skip += 1
            return
        if self._skip:
            return
        keep = "".join(f' {k}="{v}"' for k, v in attrs if not _TRACK.match(k) and v is not None)
        self.out.append(f"<{tag}{keep}>")

    def handle_endtag(self, tag):
        if tag in _SKIP:
            self._skip = max(0, self._skip - 1)
            return
        if not self._skip:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if not self._skip:
            self.out.append(data)
            self.texto.append(data)


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s).replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t ]+", " ", s)
    s = re.sub(r" ?\n ?", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def canonico(html: str) -> tuple[str, str]:
    """Devolve (html_canonico, texto_puro) do corpo do artigo."""
    p = _Limpa()
    p.feed(html)
    p.close()
    return _norm("".join(p.out)), _norm("".join(p.texto))


def sha256(s: str) -> str:
    """SHA-256 hex de uma string UTF-8."""
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def hashes(html: str) -> dict[str, str]:
    """Os dois hashes do contrato: HTML canônico e texto puro."""
    h, t = canonico(html)
    return {"html_sha256": sha256(h), "texto_sha256": sha256(t)}


def json_canonico(obj: dict) -> str:
    """JSON determinístico (chaves ordenadas, sem espaços, UTF-8); subconjunto prático do JCS/RFC 8785."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
