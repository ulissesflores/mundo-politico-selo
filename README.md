# Selo verificável do Mundo Político

**Prova que um artigo não mudou desde que foi registrado, e deixa qualquer correção no histórico.**

![versão](https://img.shields.io/badge/versão-0.1.0--beta-orange) ![licença](https://img.shields.io/badge/licença-MIT-blue)

> [!WARNING]
> **Beta (0.x), sem retroativo:** só artigos registrados daqui para a frente têm selo. Artigo sem linha no registro dá `NÃO REGISTRADO`, não "falso".

> [!IMPORTANT]
> O selo garante **texto inalterado desde a data registrada** e **rastro das etapas declaradas** (versão do prompt por hash, validadores, fontes). Ele **não garante que o conteúdo é verdadeiro**, nem que o log do portal é honesto: o registro é autodeclarado; o selo mostra consistência e rastro, não auditoria externa.

## Como verificar (1 comando)

```bash
python3 verificar.py https://mundopolitico.com.br/<URL-do-artigo>
```

Saídas: `INALTERADO desde <data>`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO`; mais o estado da cadeia e do carimbo OpenTimestamps (usa `ots` ou `uvx`).

## O que está aqui

| Arquivo | Função |
|---|---|
| `registro/registro.jsonl` | uma linha por versão de artigo, só acrescenta; cada linha carrega o hash da anterior |
| `carimbos/AAAA-MM-DD.root(.ots)` | raiz Merkle do dia e prova OpenTimestamps (Bitcoin) |
| `selo/canonico.py` | canonicalização única: NFC, LF, espaços aparados, sem script/estilo/atributos de rastreio; hashes do HTML canônico e do texto puro |
| `selo/registro.py` | `adicionar`, cadeia, raiz do dia; lista branca de campos |
| `carimbar.py`, `verificar.py` | carimbar a raiz do dia; verificar um artigo |

## Correções

Nunca se edita uma linha. Correção = nova versão da mesma URL, com `correcao` (motivo) e o hash da versão anterior. A versão antiga continua verificável.

## O que NÃO entra neste repo

Texto de prompt, chaves, conteúdo de fontes protegidas, dado de leitor. Só hashes, URLs e metadados da lista branca.

## Testes

```bash
python3 run_all.py
```

Ver [REPRODUCIBILITY.md](REPRODUCIBILITY.md) para o que se re-roda e o que é evidência congelada.

## Autor e licença

Carlos Ulisses Flores ([ORCID](https://orcid.org/0000-0002-6034-7765)). Licença [MIT](LICENSE). Metadados de citação em [CITATION.cff](CITATION.cff).
