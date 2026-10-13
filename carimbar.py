"""Escreve a raiz do dia em carimbos/<dia>.root e a carimba com OpenTimestamps (`ots`), se disponível.

Uso: python3 carimbar.py [AAAA-MM-DD]   (padrão: hoje UTC)
Só o hash da raiz sai da máquina (para os calendários públicos do OpenTimestamps).
"""
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

from selo.registro import RAIZ, raiz_do_dia

dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(UTC).strftime("%Y-%m-%d")
raiz = raiz_do_dia(dia)
if raiz is None:
    sys.exit(f"nenhuma linha em {dia}")
arq = Path(RAIZ / "carimbos" / f"{dia}.root")
arq.parent.mkdir(exist_ok=True)
arq.write_text(raiz + "\n", encoding="utf-8")
print(f"raiz {dia}: {raiz}")
ots = [shutil.which("ots")] if shutil.which("ots") else ["uvx", "--from", "opentimestamps-client", "ots"]
subprocess.run([*ots, "stamp", str(arq)], check=True)
print(f"carimbo pendente: {arq}.ots (rode `ots upgrade` em algumas horas)")
