<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" width="100%" alt="Sello verificable de Mundo Político: en un artículo sintético, 5/5 ediciones neutras conservan el hash y 2/2 ediciones de contenido lo cambian; compara el texto con el registro, no su veracidad">
</picture>

# Sello verificable de Mundo Político

**Permite a cualquiera comprobar si un artículo sigue coincidiendo con el texto registrado para él, y deja cualquier corrección en el historial.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

![versión](https://img.shields.io/badge/version-0.1.1--beta-orange) ![licencia](https://img.shields.io/badge/license-MIT-blue) ![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational) ![dependencias](https://img.shields.io/badge/runtime-standard_library_only-success) ![registro](https://img.shields.io/badge/record-append--only_SHA--256_chain-6f42c1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18567/badge)](https://www.bestpractices.dev/projects/18567)

</div>

> [!WARNING]
> **Beta (0.x), sin efecto retroactivo:** solo los artículos registrados a partir de ahora tienen sello. Un artículo sin línea en el registro responde `NÃO REGISTRADO` ("no registrado"), nunca "falso". Estado a 2026-12-22: `registro/` no tiene ninguna entrada y `carimbos/` ningún sello de tiempo todavía, así que toda dirección que el verificador pueda leer responde `NÃO REGISTRADO`.

> [!IMPORTANT]
> **Hallazgo:** en un artículo sintético, 5/5 ediciones neutras (finales de línea, espacios repetidos, elementos script y style, atributos de rastreo y de estilo, forma Unicode) conservan los dos hashes, y 2/2 ediciones de contenido (una letra, un dígito) cambian el hash. La comprobación dice si el texto ofrecido hoy tiene el hash del HTML canónico registrado para su dirección, y el registro guarda un **rastro de los pasos declarados** (versión del prompt por hash, validadores, fuentes). **No** muestra que el contenido sea verdadero, que la página siguiera igual entre dos comprobaciones, ni que el registro propio del portal sea honesto: el registro es autodeclarado, y el sello muestra coherencia y rastro, no una auditoría externa.

**Artículo:** ninguno. Este es un repositorio de software, sin DOI; la especificación es este README y el [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (escrito en portugués).

## Qué aporta

1. **Una forma canónica del cuerpo de un artículo** (`selo/canonico.py`): Unicode NFC, finales de línea LF, espacios recortados, sin elementos script ni style, sin atributos llamados `id`, `class`, `style`, `on*` o `data-*` (un filtro por nombre) y sin atributo sin valor (por ejemplo `hidden`). Dos hashes por versión: el del HTML canónico y el del texto plano.
2. **Un registro solo de adición** (`registro/registro.jsonl`) en el que cada línea lleva el hash de la anterior; la corrección es una nueva versión de la misma dirección con un motivo no vacío, y la versión antigua sigue siendo reconocida.
3. **Una verificación con un comando** (`verificar.py`) que compara el HTML canónico de la página mostrada hoy con el registro y responde: igual a la última versión registrada, igual a una anterior, distinto o no registrado. También informa del estado de la cadena y del sello de tiempo de OpenTimestamps.

## De un vistazo

| | |
|---|---|
| Qué es | Código Python y un registro público de hashes, no un estudio; ningún resultado empírico |
| Hashes por versión | 2 (HTML canónico y texto plano), ambos SHA-256 |
| Campos de metadatos aceptados al añadir una versión | 9 (lista blanca: `url`, `video_id`, `publicado_em`, `fontes`, `prompt_id`, `prompt_sha256`, `validadores`, `modelo`, `correcao`) |
| Campos de una línea almacenada | 16 cuando se dan los 9: esos 9 más 7 escritos por el código |
| Respuestas de la verificación | `INALTERADO`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO` |
| Ancla del día | Raíz de Merkle del día, con sello de tiempo de OpenTimestamps (Bitcoin) puesto por `carimbar.py` |
| Ejecución | Python 3.11+, solo biblioteca estándar; `pytest` para las pruebas; `ots` o `uvx` para los sellos de tiempo |
| Versión | 0.1.1, beta, versión previa sin DOI |

## Inicio rápido

```bash
pip install pytest        # el código en sí usa solo la biblioteca estándar
python3 run_all.py        # pruebas, luego la comprobación de la cadena del registro
```

Salida esperada (el recuento y el tiempo varían):

```text
..............................                                  [100%]
<N> passed in <t>s
cadeia: íntegra
```

Compruebe una página sin red, desde una copia guardada (el ejemplo es sintético):

```bash
python3 verificar.py https://example.org/a --html assets/demo/sample.html
```

```text
cadeia: íntegra
NÃO REGISTRADO
```

Sin `--html`, el mismo comando con la dirección de un artículo publicado descarga la página, canonicaliza el tramo entre los marcadores `<!--selo:ini-->` y `<!--selo:fim-->` y lo compara con el registro. Código de salida: 0 `INALTERADO`, 1 `ALTERADO`, 2 `NÃO REGISTRADO`, 3 `DESATUALIZADO`, 4 cadena rota o raíz del día distinta de la sellada (se informa cuando nada más falló). Si existe un archivo de sello de tiempo del día y no está instalado ni `ots` ni `uvx`, el script se detiene con un error de Python después de imprimir la respuesta, y su código de salida pasa a ser 1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
    <img src="assets/demo/verify-light.gif" width="760" alt="Grabación de terminal: python3 run_all.py termina con cadeia: íntegra, luego verificar.py sobre una página sintética responde NÃO REGISTRADO">
  </picture>
</p>

## Resultados

Qué hace cada edición de un artículo sintético con el hash de su HTML canónico. El artículo se construye en [`assets/brand/make_brand.py`](assets/brand/make_brand.py), que ejecuta el código del propio repositorio y escribe [`assets/brand/facts.json`](assets/brand/facts.json); una prueba comprueba cada número de abajo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img src="assets/brand/cards-es-light.svg" width="100%" alt="5/5 ediciones neutras conservan los dos hashes; 2/2 ediciones de contenido cambian el hash; 3/3 ediciones de línea sin rehacer el hash, en un registro sintético de tres líneas, son señaladas por la comprobación de la cadena; 9 campos de metadatos en la lista blanca">
</picture>

| Edición del artículo sintético | Dígitos hexadecimales de 64 que difieren: hash del HTML canónico | Dígitos hexadecimales de 64 que difieren: hash del texto plano |
|---|---|---|
| Finales de línea y líneas en blanco | 0 | 0 |
| Espacios repetidos | 0 | 0 |
| Elementos script y style | 0 | 0 |
| Atributos `id`, `class`, `style`, `data-*`, `on*` | 0 | 0 |
| Forma Unicode (NFD en vez de NFC) | 0 | 0 |
| Salto de línea entre dos etiquetas (no neutro) | 58 | 0 |
| Una letra cambiada | 60 | 58 |
| Un dígito cambiado | 52 | 61 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img src="assets/brand/chart-es-light.svg" width="100%" alt="Dígitos hexadecimales del hash que cambian tras cada edición de un artículo sintético: 0 en las cinco ediciones neutras, 58 con un salto de línea entre dos etiquetas, 60 con una letra, 52 con un dígito">
</picture>

Los recuentos de 58, 60 y 52 dígitos de 64 son una propiedad de SHA-256 en este único artículo sintético, no una medida del tamaño de la edición. El salto de línea cambia el hash del HTML canónico y no el del texto plano. Una prueba de manipulación sobre un registro sintético de 3 líneas edita cada línea por turno sin recalcular el hash de la propia línea: la comprobación de la cadena señala 3 de 3. Una línea editada y con el hash rehecho la supera (véase abajo).

## Qué se afirma y qué no

| Se afirma | No se afirma |
|---|---|
| `INALTERADO` significa que el HTML canónico del texto comprobado tiene el hash registrado para la última versión de esa dirección; el hash del texto plano se guarda, pero no se compara | Que el artículo sea verdadero, equilibrado o completo, ni que la página siguiera igual entre dos comprobaciones; nada aquí lee ni juzga el contenido |
| Una corrección es una nueva versión con motivo no vacío y el hash de la anterior; una versión antigua se reconoce (`DESATUALIZADO`) | Que el sello de tiempo informado pertenezca a esa versión antigua: el verificador informa del sello de tiempo del día de la última versión registrada |
| Una línea editada in situ, sin recalcular su propio hash, la señala la comprobación de la cadena | Que la comprobación de la cadena detecte una edición cuyo hash de línea se recalculó: la reescritura de la última línea, de todo el archivo o la eliminación de las últimas líneas la superan, y solo difiere la raíz del día sellada. `verificar.py` sí recalcula la raíz del día y la compara con `carimbos/<día>.root` (código de salida 4 cuando difieren o falta el archivo), y después ejecuta `ots verify` sobre el sello de tiempo; una reescritura que también reemplace el archivo `.root` solo la detecta ese último paso, cuyo resultado no cambia la respuesta |
| `registrado_em` lo escribe el reloj de quien registra | Que se valide, ni que el portal registre todos los artículos en el momento de la publicación: solo un sello de tiempo confirmado de la raíz del día, comparado con la raíz recalculada a partir del registro, acota cuándo existía el registro |
| Las ediciones neutras (tabla de arriba) no cambian el hash | Que todo reformateo sea neutro: el espacio en blanco entre dos etiquetas y el orden de los atributos pueden cambiarlo, la forma canónica descarta lo que filtra (como el atributo `hidden`) y no reescapa el texto, así que `&lt;b&gt;` y `<b>` en un cuerpo dan el mismo HTML canónico |
| Solo los nombres de los campos de metadatos se comprueban con la lista blanca | Que el contenido de esos campos se valide (una lista de fuentes, un hash, un motivo de corrección) |
| El verificador imprime el resultado de `ots verify` junto a su respuesta | Que el sello de tiempo fuera válido: la respuesta no depende de ese resultado |

Mientras las páginas del portal no lleven los marcadores `<!--selo:ini-->` y `<!--selo:fim-->`, `verificar.py` calcula el hash de la página entera y lo avisa; entonces el hash puede diferir del registrado (el portal aún no los añade). Las figuras y los números de arriba salen de un artículo sintético y no dicen nada sobre ningún artículo registrado.

## Integridad

No hay un hash de cadena único para el repositorio: el sello es el propio registro. El [`CONTRIBUTING.es.md`](docs/community/CONTRIBUTING.es.md) enumera `registro/registro.jsonl` y `carimbos/` como archivos congelados (una corrección es una nueva línea o una fe de erratas fechada, nunca una edición), y la [ADR 0002](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md) registra que el sello cubre `registro/registro.jsonl`. `run_all.py` comprueba la cadena; no comprueba los sellos de tiempo. Compruébelos con:

```bash
python3 run_all.py                          # debe imprimir: cadeia: íntegra
ots verify carimbos/<AAAA-MM-DD>.root.ots   # solo cuando exista un sello actualizado
```

La cadena y la raíz del día pueden recalcularse sin conexión por cualquiera a partir de `registro/registro.jsonl`; los hashes de los artículos no, porque el registro guarda los hashes y no el cuerpo del artículo. El sello de tiempo es una prueba conservada que se verifica sin repetir el proceso de emisión. Los recursos gráficos del README, `assets/brand/facts.json` y los cinco archivos README quedan fuera del sello; [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py) comprueba sus números y su estructura, y la [ADR 0003](docs/adr/0003-readme-art-and-five-language-readme-checked-by-tests.md) registra el porqué.

## Estructura

```text
selo/canonico.py     forma canónica y los dos hashes
selo/registro.py     adición, comprobación de la cadena, raíz del día, lista blanca
verificar.py         verificación de un artículo con un comando
carimbar.py          escribe y sella la raíz del día (solo de un día UTC terminado)
anexo.py            guarda del CI: el registro solo crece
run_all.py           pruebas, luego la comprobación de la cadena
registro/            el registro (lo crea la primera entrada)
carimbos/            raíces del día y sus pruebas OpenTimestamps
tests/               pruebas, incluida la comprobación de los números del README
assets/brand/        banner, tarjetas, gráfico (5 idiomas, 2 temas) y make_brand.py
assets/demo/         grabaciones de terminal y el ejemplo sintético
docs/adr/            decisiones; docs/community/ guarda las traducciones de los archivos de la comunidad
```

## Cómo contribuir

Lea el [`CONTRIBUTING.es.md`](docs/community/CONTRIBUTING.es.md) (también en [English](CONTRIBUTING.md), [Português](docs/community/CONTRIBUTING.pt-BR.md), [Italiano](docs/community/CONTRIBUTING.it.md) y [עברית](docs/community/CONTRIBUTING.he.md)), el [código de conducta](docs/community/CODE_OF_CONDUCT.es.md) y la [política de seguridad](SECURITY.md) (en inglés). Un número que no coincide va en el formulario "result mismatch".

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com/research/)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Cómo citar

La versión 0.1.1 es una beta sin DOI: cite el repositorio y la versión. Los metadatos legibles por máquina están en [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json) y [`.zenodo.json`](.zenodo.json).

```bibtex
@software{flores_mundo_politico_selo,
  author  = {Flores, Carlos Ulisses},
  title   = {Selo verificável do Mundo Político},
  year    = {2026},
  version = {0.1.1},
  url     = {https://github.com/ulissesflores/mundo-politico-selo},
  license = {MIT}
}
```

## Licencia

Código y documentación: [MIT](LICENSE). La marca del Codex Hash Research Laboratory es una marca de Codex Hash Ltda.: sus dos archivos de imagen tienen la licencia MIT junto con el repositorio, que no concede derecho a usar la marca en otra obra. Véase el [`NOTICE`](NOTICE).

## Referencias ancla

- National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
- Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)* (RFC 8785). https://www.rfc-editor.org/rfc/rfc8785
- Unicode Consortium. *Unicode Normalization Forms* (UAX #15). https://unicode.org/reports/tr15/
- OpenTimestamps. *Timestamping with the Bitcoin blockchain*. https://opentimestamps.org/
