<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" width="100%" alt="Sigillo verificabile di Mundo Político: in un articolo sintetico, 5/5 modifiche neutre mantengono l'hash e 2/2 modifiche di contenuto lo cambiano; confronta il testo con il registro, non la sua verità">
</picture>

# Sigillo verificabile di Mundo Político

**Permette a chiunque di verificare che un articolo corrisponda ancora al testo registrato per esso, e lascia ogni correzione nella cronologia.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

![versione](https://img.shields.io/badge/version-0.1.1--beta-orange) ![licenza](https://img.shields.io/badge/license-MIT-blue) ![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational) ![dipendenze](https://img.shields.io/badge/runtime-standard_library_only-success) ![registro](https://img.shields.io/badge/record-append--only_SHA--256_chain-6f42c1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18567/badge)](https://www.bestpractices.dev/projects/18567)

</div>

> [!WARNING]
> **Beta (0.x), nulla di retroattivo:** hanno il sigillo solo gli articoli registrati da ora in poi. Un articolo senza riga nel registro risponde `NÃO REGISTRADO` ("non registrato"), mai "falso". Stato al 2026-12-22: `registro/` non contiene ancora nessuna voce e `carimbos/` nessuna marca temporale, quindi ogni indirizzo che il verificatore riesce a leggere risponde `NÃO REGISTRADO`.

> [!IMPORTANT]
> **Risultato:** in un articolo sintetico, 5/5 modifiche neutre (fine riga, spazi ripetuti, elementi script e style, attributi di tracciamento e di stile, forma Unicode) mantengono entrambi gli hash, e 2/2 modifiche di contenuto (una lettera, una cifra) cambiano l'hash. Il controllo dice se il testo offerto oggi ha l'hash dell'HTML canonico registrato per il suo indirizzo, e il registro conserva una **traccia dei passaggi dichiarati** (versione del prompt per hash, validatori, fonti). **Non** mostra che il contenuto sia vero, che la pagina sia rimasta uguale tra due controlli, né che il registro del portale sia onesto: il registro è autodichiarato, e il sigillo mostra coerenza e traccia, non un audit esterno.

**Articolo:** nessuno. Questo è un repository di software, senza DOI; la specifica è questo README e il [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (scritto in portoghese).

## Che cosa apporta

1. **Una forma canonica del corpo di un articolo** (`selo/canonico.py`): Unicode NFC, fine riga LF, spazi rifilati, niente elementi script né style, niente attributi chiamati `id`, `class`, `style`, `on*` o `data-*` (un filtro per nome) e niente attributi senza valore (per esempio `hidden`). Due hash per versione: quello dell'HTML canonico e quello del testo semplice.
2. **Un registro solo in aggiunta** (`registro/registro.jsonl`) in cui ogni riga porta l'hash della precedente; la correzione è una nuova versione dello stesso indirizzo con un motivo non vuoto, e la versione vecchia continua a essere riconosciuta.
3. **Una verifica con un solo comando** (`verificar.py`) che confronta l'HTML canonico della pagina mostrata oggi con il registro e risponde: uguale all'ultima versione registrata, uguale a una precedente, diversa o non registrata. Riferisce anche lo stato della catena e della marca temporale OpenTimestamps.

## In sintesi

| | |
|---|---|
| Che cos'è | Codice Python e un registro pubblico di hash, non uno studio; nessun risultato empirico |
| Hash per versione | 2 (HTML canonico e testo semplice), entrambi SHA-256 |
| Campi di metadati accettati quando si aggiunge una versione | 9 (elenco dei campi consentiti: `url`, `video_id`, `publicado_em`, `fontes`, `prompt_id`, `prompt_sha256`, `validadores`, `modelo`, `correcao`) |
| Campi di una riga memorizzata | 16 quando si danno tutti i 9: quei 9 più 7 scritti dal codice |
| Risposte della verifica | `INALTERADO`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO` |
| Àncora del giorno | Radice di Merkle del giorno, con marca temporale OpenTimestamps (Bitcoin) apposta da `carimbar.py` |
| Esecuzione | Python 3.11+, solo libreria standard; `pytest` per i test; `ots` o `uvx` per le marche temporali |
| Versione | 0.1.1, beta, pre-rilascio senza DOI |

## Avvio rapido

```bash
pip install pytest        # il codice in sé usa solo la libreria standard
python3 run_all.py        # test, poi il controllo della catena del registro
```

Output atteso (il conteggio e il tempo variano):

```text
..............................                                  [100%]
<N> passed in <t>s
cadeia: íntegra
```

Controlli una pagina senza rete, da una copia salvata (l'esempio è sintetico):

```bash
python3 verificar.py https://example.org/a --html assets/demo/sample.html
```

```text
cadeia: íntegra
NÃO REGISTRADO
```

Senza `--html`, lo stesso comando con l'indirizzo di un articolo pubblicato scarica la pagina, canonicalizza il tratto tra i marcatori `<!--selo:ini-->` e `<!--selo:fim-->` e lo confronta con il registro. Codice di uscita: 0 `INALTERADO`, 1 `ALTERADO`, 2 `NÃO REGISTRADO`, 3 `DESATUALIZADO`, 4 catena rotta o radice del giorno diversa da quella con marca temporale (riportato quando nient'altro è fallito). Se esiste un file di marca temporale del giorno e non sono installati né `ots` né `uvx`, lo script si ferma con un errore di Python dopo aver stampato la risposta, e il suo codice di uscita è allora 1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
    <img src="assets/demo/verify-light.gif" width="760" alt="Registrazione del terminale: python3 run_all.py termina con cadeia: íntegra, poi verificar.py su una pagina sintetica risponde NÃO REGISTRADO">
  </picture>
</p>

## Risultati

Che cosa fa ogni modifica di un articolo sintetico all'hash del suo HTML canonico. L'articolo è costruito in [`assets/brand/make_brand.py`](assets/brand/make_brand.py), che esegue il codice del repository stesso e scrive [`assets/brand/facts.json`](assets/brand/facts.json); un test verifica ogni numero qui sotto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img src="assets/brand/cards-it-light.svg" width="100%" alt="5/5 modifiche neutre mantengono entrambi gli hash; 2/2 modifiche di contenuto cambiano l'hash; 3/3 modifiche di riga senza rifare l'hash, in un registro sintetico di tre righe, sono segnalate dal controllo della catena; 9 campi di metadati nell'elenco dei campi consentiti">
</picture>

| Modifica dell'articolo sintetico | Cifre esadecimali su 64 che differiscono: hash dell'HTML canonico | Cifre esadecimali su 64 che differiscono: hash del testo semplice |
|---|---|---|
| Fine riga e righe vuote | 0 | 0 |
| Spazi ripetuti | 0 | 0 |
| Elementi script e style | 0 | 0 |
| Attributi `id`, `class`, `style`, `data-*`, `on*` | 0 | 0 |
| Forma Unicode (NFD invece di NFC) | 0 | 0 |
| A capo tra due tag (non neutro) | 58 | 0 |
| Una lettera cambiata | 60 | 58 |
| Una cifra cambiata | 52 | 61 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img src="assets/brand/chart-it-light.svg" width="100%" alt="Cifre esadecimali dell'hash che cambiano dopo ogni modifica di un articolo sintetico: 0 nelle cinque modifiche neutre, 58 con un a capo tra due tag, 60 con una lettera, 52 con una cifra">
</picture>

I conteggi di 58, 60 e 52 cifre su 64 sono una proprietà di SHA-256 su questo solo articolo sintetico, non una misura della dimensione della modifica. L'a capo cambia l'hash dell'HTML canonico e non quello del testo semplice. Un test di manomissione su un registro sintetico di 3 righe modifica ogni riga a turno senza ricalcolare l'hash della riga stessa: il controllo della catena ne segnala 3 su 3. Una riga modificata e con l'hash rifatto lo supera (si veda sotto).

## Che cosa si afferma e che cosa no

| Affermato | Non affermato |
|---|---|
| `INALTERADO` significa che l'HTML canonico del testo controllato ha l'hash registrato per l'ultima versione di quell'indirizzo; l'hash del testo semplice è conservato, ma non confrontato | Che l'articolo sia vero, equilibrato o completo, né che la pagina sia rimasta uguale tra due controlli; qui nulla legge né giudica il contenuto |
| Una correzione è una nuova versione con motivo non vuoto e l'hash della precedente; una versione vecchia è riconosciuta (`DESATUALIZADO`) | Che la marca temporale riportata appartenga a quella versione vecchia: il verificatore riporta la marca temporale del giorno dell'ultima versione registrata |
| Una riga modificata sul posto, senza ricalcolare il proprio hash, è segnalata dal controllo della catena | Che il controllo della catena individui una modifica il cui hash di riga è stato ricalcolato: la riscrittura dell'ultima riga, dell'intero file o la rimozione delle ultime righe lo superano, e differisce solo la radice del giorno con marca temporale. `verificar.py` ricalcola la radice del giorno e la confronta con `carimbos/<giorno>.root` (codice di uscita 4 quando differiscono o il file manca), poi esegue `ots verify` sulla marca temporale; una riscrittura che sostituisca anche il file `.root` è individuata solo da quest'ultimo passo, il cui esito non cambia la risposta |
| `registrado_em` è scritto dall'orologio di chi registra | Che sia validato, né che il portale registri ogni articolo al momento della pubblicazione: solo una marca temporale confermata della radice del giorno, confrontato con la radice ricalcolata dal registro, limita quando il registro esisteva |
| Le modifiche neutre (tabella sopra) non cambiano l'hash | Che ogni riformattazione sia neutra: lo spazio bianco tra due tag e l'ordine degli attributi possono cambiarlo, la forma canonica scarta ciò che filtra (come l'attributo `hidden`) e non ri-esegue l'escape del testo, quindi `&lt;b&gt;` e `<b>` in un corpo danno lo stesso HTML canonico |
| Solo i nomi dei campi di metadati sono controllati con l'elenco dei campi consentiti | Che il contenuto di quei campi sia validato (un elenco di fonti, un hash, un motivo di correzione) |
| Il verificatore stampa l'esito di `ots verify` accanto alla sua risposta | Che la marca temporale fosse valida: la risposta non dipende da quell'esito |

Finché le pagine del portale non portano i marcatori `<!--selo:ini-->` e `<!--selo:fim-->`, `verificar.py` calcola l'hash dell'intera pagina e lo segnala; l'hash può allora differire da quello registrato (il portale non li aggiunge ancora). Le figure e i numeri qui sopra vengono da un articolo sintetico e non dicono nulla su nessun articolo registrato.

## Integrità

Non esiste un hash di catena unico per il repository: il sigillo è il registro stesso. Il [`CONTRIBUTING.it.md`](docs/community/CONTRIBUTING.it.md) elenca `registro/registro.jsonl` e `carimbos/` come file congelati (una correzione è una nuova riga o un'errata corrige datata, mai una modifica), e l'[ADR 0002](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md) registra che il sigillo copre `registro/registro.jsonl`. `run_all.py` controlla la catena; non controlla le marche temporali. Le controlli con:

```bash
python3 run_all.py                          # deve stampare: cadeia: íntegra
ots verify carimbos/<AAAA-MM-GG>.root.ots   # solo quando esiste un timbro aggiornato
```

La catena e la radice del giorno possono essere ricalcolate offline da chiunque a partire da `registro/registro.jsonl`; gli hash degli articoli no, perché il registro conserva gli hash e non il corpo dell'articolo. La marca temporale è una prova conservata che si verifica senza ripetere il processo di emissione. Gli elementi grafici del README, `assets/brand/facts.json` e i cinque file README sono fuori dal sigillo; [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py) ne controlla i numeri e la struttura, e l'[ADR 0003](docs/adr/0003-readme-art-and-five-language-readme-checked-by-tests.md) ne registra il perché.

## Struttura

```text
selo/canonico.py     forma canonica e i due hash
selo/registro.py     aggiunta, controllo della catena, radice del giorno, elenco dei campi consentiti
verificar.py         verifica di un articolo con un comando
carimbar.py          scrive la radice del giorno e ne ottiene la marca (solo di un giorno UTC concluso)
anexo.py            guardia della CI: il registro può solo crescere
run_all.py           test, poi il controllo della catena
registro/            il registro (creato dalla prima voce)
carimbos/            radici del giorno e le loro prove OpenTimestamps
tests/               test, inclusa la verifica dei numeri del README
assets/brand/        banner, schede, grafico (5 lingue, 2 temi) e make_brand.py
assets/demo/         registrazioni del terminale e l'esempio sintetico
docs/adr/            decisioni; docs/community/ contiene le traduzioni dei file della comunità
```

## Come contribuire

Legga il [`CONTRIBUTING.it.md`](docs/community/CONTRIBUTING.it.md) (anche in [English](CONTRIBUTING.md), [Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md) e [עברית](docs/community/CONTRIBUTING.he.md)), il [codice di condotta](docs/community/CODE_OF_CONDUCT.it.md) e la [politica di sicurezza](SECURITY.md) (in inglese). Un numero che non corrisponde va nel modulo "result mismatch".

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com/research/)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Come citare

La versione 0.1.1 è una beta senza DOI: citi il repository e la versione. I metadati leggibili da macchina sono in [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json).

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

## Licenza

Codice e documentazione: [MIT](LICENSE). Il marchio del Codex Hash Research Laboratory è un marchio di Codex Hash Ltda.: i suoi due file immagine hanno la licenza MIT insieme al repository, che non concede il diritto di usare il marchio per un'altra opera. Si veda il [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

- National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
- Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)* (RFC 8785). https://www.rfc-editor.org/rfc/rfc8785
- Unicode Consortium. *Unicode Normalization Forms* (UAX #15). https://unicode.org/reports/tr15/
- OpenTimestamps. *Timestamping with the Bitcoin blockchain*. https://opentimestamps.org/
