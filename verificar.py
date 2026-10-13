"""Verifica um artigo: python3 verificar.py <URL | arquivo.html> [--html arquivo].

Saída: INALTERADO / ALTERADO / NÃO REGISTRADO, mais estado da cadeia e do carimbo.
"""
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

from selo.canonico import hashes
from selo.registro import RAIZ, buscar, conferir_cadeia

# Corpo do artigo = o que está entre estes marcadores no portal (ajustar ao HTML real: pendência P2).
INI, FIM = "<!--selo:ini-->", "<!--selo:fim-->"


def corpo(html: str) -> str:
    """Extrai o corpo marcado; sem marcadores, usa a página inteira (e avisa)."""
    if INI in html and FIM in html:
        return html.split(INI, 1)[1].split(FIM, 1)[0]
    print("AVISO: marcadores do corpo ausentes; hash da página inteira (pode divergir).")
    return html


def main(alvo: str, arquivo: str | None) -> int:
    erros = conferir_cadeia()
    print("cadeia:", "íntegra" if not erros else "QUEBRADA " + "; ".join(erros))
    if arquivo:
        html = Path(arquivo).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(alvo, timeout=30) as r:
            html = r.read().decode("utf-8")
    h = hashes(corpo(html))
    versoes = buscar(alvo)
    if not versoes:
        print("NÃO REGISTRADO")
        return 2
    ultima = versoes[-1]
    if h["html_sha256"] == ultima["html_sha256"]:
        print(f"INALTERADO desde {ultima['registrado_em']} (versão {ultima['versao']})")
        rc = 0
    elif any(h["html_sha256"] == v["html_sha256"] for v in versoes):
        print("DESATUALIZADO: a página mostra uma versão anterior à última registrada")
        rc = 3
    else:
        print(f"ALTERADO (registrado {ultima['html_sha256'][:16]}…, página {h['html_sha256'][:16]}…)")
        rc = 1
    dia = ultima["registrado_em"][:10]
    ots_file = RAIZ / "carimbos" / f"{dia}.root.ots"
    if ots_file.exists():
        ots = [shutil.which("ots")] if shutil.which("ots") else ["uvx", "--from", "opentimestamps-client", "ots"]
        subprocess.run([*ots, "verify", str(ots_file)], check=False)
    else:
        print(f"carimbo do dia {dia}: ausente")
    return rc or (4 if erros else 0)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    arq = args[args.index("--html") + 1] if "--html" in args else None
    sys.exit(main(args[0], arq))
