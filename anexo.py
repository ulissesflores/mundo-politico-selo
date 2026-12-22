"""Confere que o registro só cresceu em relação a um commit base: python3 anexo.py <ref-base>.

Falha (código 1) se uma linha antiga de ``registro/registro.jsonl`` mudou ou sumiu, ou se um
``carimbos/*.root`` já existente na base foi alterado ou removido. Os ``.ots`` podem mudar
(``ots upgrade`` reescreve o carimbo quando o Bitcoin o confirma).
"""
import subprocess
import sys

from selo.registro import so_cresceu


def _git(*args: str) -> subprocess.CompletedProcess:
    """Roda git e devolve bytes: o registro é comparado byte a byte (LF x CRLF conta)."""
    return subprocess.run(["git", *args], capture_output=True, check=False)


def main(base: str) -> int:
    if _git("rev-parse", "--verify", f"{base}^{{commit}}").returncode:
        print(f"anexo: commit base {base} não encontrado (o checkout precisa de histórico completo)")
        return 2
    antigo = _git("show", f"{base}:registro/registro.jsonl")
    novo = _git("show", "HEAD:registro/registro.jsonl")
    problemas = []
    if antigo.returncode == 0 and (novo.returncode or not so_cresceu(antigo.stdout, novo.stdout)):
        problemas.append("registro/registro.jsonl: uma linha antiga mudou ou sumiu")
    mudados = _git("diff", "--name-only", "--diff-filter=MDRT", base, "HEAD", "--", "carimbos/*.root")
    problemas += [f"{x}: raiz carimbada alterada ou removida" for x in mudados.stdout.decode().split()]
    for p in problemas:
        print("anexo:", p)
    print("anexo:", "FALHOU" if problemas else f"só cresceu desde {base[:12]}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__))
