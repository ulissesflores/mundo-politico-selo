<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por tu interés. Este es un repositorio de investigación cuyos números publicados están sellados, por lo que algunas reglas difieren de las de un proyecto común.

## Preparación

```bash
pip install pytest   # Python 3.11 or 3.12, standard library otherwise
pip install ruff   # only for the lint step of the gate
```

## Comprobaciones obligatorias

Cada cambio debe superar las siguientes comprobaciones (las mismas que ejecuta el CI):

```bash
python3 run_all.py && \
ruff check .
```

## Reglas

1. **Cada número publicado se verifica mediante una prueba.** Si un número cambia, cambia la prueba y explica el motivo en el pull request. Una funcionalidad nueva (un script, una verificación) llega con una prueba en `tests/`, añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Nunca edites un archivo congelado.** Congelados: `registro/registro.jsonl`, `carimbos/`. Publica cualquier corrección en una fe de erratas con fecha o en una nueva versión, sin modificar el original. El archivo `registro/registro.jsonl` nace con la primera entrada (hasta entonces la carpeta solo tiene `.gitkeep`).
3. **Comprueba el sello antes y después de tu cambio** con `python3 run_all.py` (it must print `cadeia: íntegra`). Los archivos listados como congelados están bajo el sello; `.github/` y los archivos de la comunidad quedan fuera de él; si un archivo sellado debe cambiar, dilo en el pull request, porque exige un sello nuevo y una versión nueva.
4. **Ningún dato privado.** Ninguna ruta personal, token ni correo electrónico privado; la única excepción son los metadatos públicos del autor.
5. **Las decisiones van en un ADR** (`docs/adr/`), numerado y fechado, nunca reescrito.

## Contribuciones bienvenidas

Un comando de la documentación que falla; una comprobación de integridad que falla en una copia sin modificar; un número publicado que no coincide con su salida; un problema de dependencias; un desacuerdo científico o editorial, como issue público.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de 50 caracteres como máximo. Los cambios llegan a `main` solo mediante un pull request que pase las comprobaciones del CI.

Al contribuir aceptas que tu contribución se licencia bajo MIT, como indica `LICENSE`.

## Seguridad

Informa las vulnerabilidades en privado; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
