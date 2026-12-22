<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img src="assets/brand/banner-en-light.svg" width="100%" alt="Verifiable seal for Mundo Político: on a synthetic article, 5/5 neutral edits keep the hash and 2/2 content edits change it; it checks the text against the record, not its truth">
</picture>

# Verifiable seal for Mundo Político

**Lets anyone check that an article still matches the text registered for it, and keeps every correction in the history.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![version](https://img.shields.io/badge/version-0.1.1--beta-orange) ![license](https://img.shields.io/badge/license-MIT-blue) ![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational) ![dependencies](https://img.shields.io/badge/runtime-standard_library_only-success) ![record](https://img.shields.io/badge/record-append--only_SHA--256_chain-6f42c1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18567/badge)](https://www.bestpractices.dev/projects/18567)

</div>

> [!WARNING]
> **Beta (0.x), nothing retroactive:** only articles registered from now on get a seal. An article with no line in the record answers `NÃO REGISTRADO` ("not registered"), never "false". Snapshot of 2026-12-22: `registro/` holds no entry and `carimbos/` no stamp yet, so every address the verifier can read answers `NÃO REGISTRADO`.

> [!IMPORTANT]
> **Finding:** on a synthetic article, 5/5 neutral edits (line endings, repeated spaces, script and style elements, tracking and styling attributes, Unicode form) leave both hashes unchanged, and 2/2 content edits (one letter, one digit) change the hash. The check tells whether the text offered today has the canonical-HTML hash registered for its address, and the record keeps a **trail of the declared steps** (prompt version by hash, validators, sources). It does **not** show that the content is true, that the page stayed the same between two checks, or that the portal's own log is honest: the record is self-declared, and the seal shows consistency and trail, not an external audit.

**Article:** none. This is a software repository without a DOI; the specification is this README and [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (written in Portuguese).

## What this contributes

1. **One canonical form of an article body** (`selo/canonico.py`): Unicode NFC, LF line endings, trimmed spaces, no script or style elements, no attributes named `id`, `class`, `style`, `on*` or `data-*` (a filter by name), and no attribute without a value (for example `hidden`). Two hashes per version: the canonical HTML and the plain text.
2. **An append-only record** (`registro/registro.jsonl`) in which each line carries the hash of the previous one; a correction is a new version of the same address with a non-empty reason, and the older version is still recognized.
3. **A check in one command** (`verificar.py`) that compares the canonical HTML of the page shown today with the record and answers: same as the last registered version, same as an older one, different, or not registered. It also reports the state of the chain and of the OpenTimestamps stamp.

## At a glance

| | |
|---|---|
| What it is | Python code and a public record of hashes, not a study; no empirical result |
| Hashes per version | 2 (canonical HTML and plain text), both SHA-256 |
| Metadata fields accepted when a version is added | 9 (allow-list: `url`, `video_id`, `publicado_em`, `fontes`, `prompt_id`, `prompt_sha256`, `validadores`, `modelo`, `correcao`) |
| Fields in a stored line | 16 when all 9 are given: those 9 plus 7 written by the code |
| Answers of the check | `INALTERADO`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO` |
| Day anchor | Merkle root of the day, stamped with OpenTimestamps (Bitcoin) by `carimbar.py` |
| Runtime | Python 3.11+, standard library only; `pytest` for the tests; `ots` or `uvx` for the stamps |
| Version | 0.1.1, beta, pre-release without a DOI |

## Quick start

```bash
pip install pytest        # the code itself uses only the standard library
python3 run_all.py        # tests, then the check of the record chain
```

Expected output (the count and the time vary):

```text
..............................                                  [100%]
<N> passed in <t>s
cadeia: íntegra
```

Check a page without the network, from a saved copy (the sample is synthetic):

```bash
python3 verificar.py https://example.org/a --html assets/demo/sample.html
```

```text
cadeia: íntegra
NÃO REGISTRADO
```

Without `--html`, the same command with the address of a published article downloads the page, canonicalizes the part between the markers `<!--selo:ini-->` and `<!--selo:fim-->` and compares it with the record. Exit code: 0 `INALTERADO`, 1 `ALTERADO`, 2 `NÃO REGISTRADO`, 3 `DESATUALIZADO`, 4 broken chain or a day root that differs from the stamped one (reported when nothing else failed). If a stamp file exists for the day and neither `ots` nor `uvx` is installed, the script stops with a Python error after printing the answer, and its exit code is then 1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
    <img src="assets/demo/verify-light.gif" width="760" alt="Terminal recording: python3 run_all.py ends with cadeia: íntegra, then verificar.py on a synthetic page answers NÃO REGISTRADO">
  </picture>
</p>

## Results

What each edit of a synthetic article does to the hash of its canonical HTML. The article is built in [`assets/brand/make_brand.py`](assets/brand/make_brand.py), which runs the repository's own code and writes [`assets/brand/facts.json`](assets/brand/facts.json); a test checks every number below.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img src="assets/brand/cards-en-light.svg" width="100%" alt="5/5 neutral edits keep both hashes; 2/2 content edits change the hash; 3/3 line edits without re-hashing, in a three-line synthetic record, are flagged by the chain check; 9 metadata fields on the allow-list">
</picture>

| Edit of the synthetic article | Hex digits of 64 that differ: canonical-HTML hash | Hex digits of 64 that differ: plain-text hash |
|---|---|---|
| Line endings and blank lines | 0 | 0 |
| Repeated spaces | 0 | 0 |
| Script and style elements | 0 | 0 |
| `id`, `class`, `style`, `data-*`, `on*` attributes | 0 | 0 |
| Unicode form (NFD instead of NFC) | 0 | 0 |
| Newline between two tags (not neutral) | 58 | 0 |
| One letter changed | 60 | 58 |
| One digit changed | 52 | 61 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img src="assets/brand/chart-en-light.svg" width="100%" alt="Hex digits of the hash that change after each edit of a synthetic article: 0 for the five neutral edits, 58 for a newline between two tags, 60 for one letter, 52 for one digit">
</picture>

The counts of 58, 60 and 52 digits out of 64 are a property of SHA-256 on this one synthetic article, not a measure of an edit's size. The newline edit changes the hash of the canonical HTML and not that of the plain text. A tampering test on a synthetic record of 3 lines edits each line in turn without recomputing the line's own hash: the chain check flags 3 of 3. A line edited and re-hashed passes it (see below).

## What is and is not claimed

| Claimed | Not claimed |
|---|---|
| `INALTERADO` means the canonical HTML of the checked text has the hash registered for the last version of that address; the plain-text hash is stored but not compared | That the article is true, balanced or complete, or that the page stayed the same between two checks; nothing here reads or judges content |
| A correction is a new version with a non-empty reason and the hash of the previous one; an older version is recognized (`DESATUALIZADO`) | That the stamp reported belongs to that older version: the verifier reports the stamp of the day of the last registered version |
| A line edited in place without recomputing its own hash is flagged by the chain check | That the chain check catches an edit whose line hash is recomputed: a rewrite of the last line, of the whole file, or the removal of the last lines all pass it, and only the stamped day root differs. `verificar.py` does recompute the day root and compare it with `carimbos/<day>.root` (exit code 4 when they differ or the file is missing), and then runs `ots verify` on the stamp; a rewrite that also replaces the `.root` file is caught only by that last step, whose result does not change the answer |
| `registrado_em` is written by the registrar's clock | That it is validated, or that the portal registers every article at publication time: only a confirmed stamp of the day's root, compared with the root recomputed from the record, bounds when the record existed |
| Neutral edits (table above) do not change the hash | That every reformatting is neutral: whitespace between two tags and attribute order can change it, the canonical form drops what it filters (such as the attribute `hidden`) and does not re-escape text, so `&lt;b&gt;` and `<b>` in a body give the same canonical HTML |
| Only the names of the metadata fields are checked against the allow-list | That the content of those fields is validated (a list of sources, a hash, a correction reason) |
| The verifier prints the result of `ots verify` beside its answer | That the stamp was valid: the answer does not depend on that result |

Until the portal's pages carry the markers `<!--selo:ini-->` and `<!--selo:fim-->`, `verificar.py` hashes the whole page and says so; the hash may then differ from the registered one (the portal does not add them yet). The pictures and numbers above come from a synthetic article and say nothing about any registered article.

## Integrity

There is no single chain hash for the repository: the seal is the record itself. [`CONTRIBUTING.md`](CONTRIBUTING.md) lists `registro/registro.jsonl` and `carimbos/` as frozen files (a correction is a new line or a dated erratum, never an edit), and [ADR 0002](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md) records that the seal covers `registro/registro.jsonl`. `run_all.py` checks the chain; it does not check the stamps. Check them with:

```bash
python3 run_all.py                          # must print: cadeia: íntegra
ots verify carimbos/<YYYY-MM-DD>.root.ots   # only once a stamp exists and was upgraded
```

The chain and the day root can be recomputed offline by anyone from `registro/registro.jsonl`; the article hashes cannot, because the record keeps the hashes and not the article body. The stamp is frozen evidence that is verified, not re-run. The README art, `assets/brand/facts.json` and the five README files are outside the seal; [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py) checks their numbers and structure, and [ADR 0003](docs/adr/0003-readme-art-and-five-language-readme-checked-by-tests.md) records why.

## Layout

```text
selo/canonico.py     canonical form and the two hashes
selo/registro.py     append, chain check, day root, allow-list
verificar.py         one-command check of an article
carimbar.py          writes and stamps the day root (only a finished UTC day)
anexo.py            CI guard: the record only grows
run_all.py           tests, then the chain check
registro/            the record (created by the first entry)
carimbos/            day roots and their OpenTimestamps proofs
tests/               tests, including the check of the README numbers
assets/brand/        banner, cards, chart (5 languages, 2 themes) and make_brand.py
assets/demo/         terminal recordings and the synthetic sample
docs/adr/            decisions; docs/community/ holds the translations of the community files
```

## How to contribute

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) (also in [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) and [עברית](docs/community/CONTRIBUTING.he.md)), the [code of conduct](CODE_OF_CONDUCT.md) and the [security policy](SECURITY.md). A number that does not match goes in the "result mismatch" issue form.

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com/research/)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Citation

Version 0.1.1 is a beta without a DOI: cite the repository and the version. Machine-readable metadata is in [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json) and [`.zenodo.json`](.zenodo.json).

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

## License

Code and documentation: [MIT](LICENSE). The Codex Hash Research Laboratory mark is a mark of Codex Hash Ltda.: its two image files are MIT-licensed with the repository, which grants no right to use the mark for another work. See [`NOTICE`](NOTICE).

## Anchor references

- National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
- Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)* (RFC 8785). https://www.rfc-editor.org/rfc/rfc8785
- Unicode Consortium. *Unicode Normalization Forms* (UAX #15). https://unicode.org/reports/tr15/
- OpenTimestamps. *Timestamping with the Bitcoin blockchain*. https://opentimestamps.org/
