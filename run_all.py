"""Entry-point único: testes + integridade da cadeia do registro."""
import subprocess
import sys

from selo.registro import conferir_cadeia

rc = subprocess.run([sys.executable, "-m", "pytest", "-q"], check=False).returncode
erros = conferir_cadeia()
print("cadeia:", "íntegra" if not erros else "QUEBRADA: " + "; ".join(erros))
sys.exit(rc or (1 if erros else 0))
