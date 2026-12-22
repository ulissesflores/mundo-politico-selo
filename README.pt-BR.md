<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" width="100%" alt="Selo verificável do Mundo Político: em um artigo sintético, 5/5 edições neutras mantêm o hash e 2/2 edições de conteúdo o mudam; confere o texto com o registro, não a sua verdade">
</picture>

# Selo verificável do Mundo Político

**Permite a qualquer pessoa conferir se um artigo ainda bate com o texto registrado para ele, e deixa qualquer correção no histórico.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![versão](https://img.shields.io/badge/version-0.1.1--beta-orange) ![licença](https://img.shields.io/badge/license-MIT-blue) ![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational) ![dependências](https://img.shields.io/badge/runtime-standard_library_only-success) ![registro](https://img.shields.io/badge/record-append--only_SHA--256_chain-6f42c1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18567/badge)](https://www.bestpractices.dev/projects/18567)

</div>

> [!WARNING]
> **Beta (0.x), sem efeito retroativo:** só artigos registrados daqui para a frente têm selo. Para um artigo sem linha no registro, a resposta é `NÃO REGISTRADO`, nunca "falso". Retrato de 2026-12-22: `registro/` não tem nenhuma entrada e `carimbos/` nenhum carimbo ainda, então todo endereço que o verificador consegue ler responde `NÃO REGISTRADO`.

> [!IMPORTANT]
> **Achado:** em um artigo sintético, 5/5 edições neutras (fins de linha, espaços repetidos, elementos script e style, atributos de rastreio e de estilo, forma Unicode) mantêm os dois hashes, e 2/2 edições de conteúdo (uma letra, um dígito) mudam o hash. A checagem diz se o texto oferecido hoje tem o hash do HTML canônico registrado para o seu endereço, e o registro guarda um **rastro das etapas declaradas** (versão do prompt por hash, validadores, fontes). Ela **não** mostra que o conteúdo é verdadeiro, que a página ficou igual entre duas checagens, nem que o log do próprio portal é honesto: o registro é autodeclarado, e o selo mostra consistência e rastro, não auditoria externa.

**Artigo:** nenhum. Este é um repositório de software, sem DOI; a especificação é este README e o [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## O que isto contribui

1. **Uma forma canônica do corpo de um artigo** (`selo/canonico.py`): Unicode NFC, fins de linha LF, espaços aparados, sem elementos script nem style, sem atributos chamados `id`, `class`, `style`, `on*` ou `data-*` (um filtro por nome) e sem atributo sem valor (por exemplo `hidden`). Dois hashes por versão: o do HTML canônico e o do texto puro.
2. **Um registro só de acréscimo** (`registro/registro.jsonl`) em que cada linha carrega o hash da anterior; a correção é uma nova versão do mesmo endereço com um motivo não vazio, e a versão antiga continua sendo reconhecida.
3. **Uma verificação em um comando** (`verificar.py`) que compara o HTML canônico da página mostrada hoje com o registro e responde: igual à última versão registrada, igual a uma anterior, diferente ou não registrada. Ela também relata o estado da cadeia e do carimbo OpenTimestamps.

## Em resumo

| | |
|---|---|
| O que é | Código Python e um registro público de hashes, não um estudo; nenhum resultado empírico |
| Hashes por versão | 2 (HTML canônico e texto puro), ambos SHA-256 |
| Campos de metadados aceitos ao acrescentar uma versão | 9 (lista branca: `url`, `video_id`, `publicado_em`, `fontes`, `prompt_id`, `prompt_sha256`, `validadores`, `modelo`, `correcao`) |
| Campos de uma linha gravada | 16 quando os 9 são informados: esses 9 mais 7 escritos pelo código |
| Respostas da verificação | `INALTERADO`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO` |
| Âncora do dia | Raiz de Merkle do dia, carimbada com OpenTimestamps (Bitcoin) por `carimbar.py` |
| Execução | Python 3.11+, só biblioteca padrão; `pytest` para os testes; `ots` ou `uvx` para os carimbos |
| Versão | 0.1.1, beta, pré-lançamento sem DOI |

## Início rápido

```bash
pip install pytest        # o código em si usa só a biblioteca padrão
python3 run_all.py        # testes, depois a checagem da cadeia do registro
```

Saída esperada (a contagem e o tempo variam):

```text
..............................                                  [100%]
<N> passed in <t>s
cadeia: íntegra
```

Confira uma página sem rede, a partir de uma cópia salva (o exemplo é sintético):

```bash
python3 verificar.py https://example.org/a --html assets/demo/sample.html
```

```text
cadeia: íntegra
NÃO REGISTRADO
```

Sem `--html`, o mesmo comando com o endereço de um artigo publicado baixa a página, canonicaliza o trecho entre os marcadores `<!--selo:ini-->` e `<!--selo:fim-->` e o compara com o registro. Código de saída: 0 `INALTERADO`, 1 `ALTERADO`, 2 `NÃO REGISTRADO`, 3 `DESATUALIZADO`, 4 cadeia quebrada ou raiz do dia diferente da carimbada (informado quando nada mais falhou). Se existir um arquivo de carimbo do dia e nem `ots` nem `uvx` estiverem instalados, o script para com um erro do Python depois de imprimir a resposta, e o código de saída passa a ser 1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
    <img src="assets/demo/verify-light.gif" width="760" alt="Gravação de terminal: python3 run_all.py termina com cadeia: íntegra, depois verificar.py em uma página sintética responde NÃO REGISTRADO">
  </picture>
</p>

## Resultados

O que cada edição de um artigo sintético faz com o hash do seu HTML canônico. O artigo é montado em [`assets/brand/make_brand.py`](assets/brand/make_brand.py), que roda o código do próprio repositório e grava [`assets/brand/facts.json`](assets/brand/facts.json); um teste confere cada número abaixo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img src="assets/brand/cards-pt-BR-light.svg" width="100%" alt="5/5 edições neutras mantêm os dois hashes; 2/2 edições de conteúdo mudam o hash; 3/3 edições de linha sem refazer o hash, em um registro sintético de três linhas, são apontadas pela checagem da cadeia; 9 campos de metadados na lista branca">
</picture>

| Edição do artigo sintético | Dígitos hexadecimais de 64 que diferem: hash do HTML canônico | Dígitos hexadecimais de 64 que diferem: hash do texto puro |
|---|---|---|
| Fins de linha e linhas em branco | 0 | 0 |
| Espaços repetidos | 0 | 0 |
| Elementos script e style | 0 | 0 |
| Atributos `id`, `class`, `style`, `data-*`, `on*` | 0 | 0 |
| Forma Unicode (NFD em vez de NFC) | 0 | 0 |
| Quebra de linha entre duas tags (não neutra) | 58 | 0 |
| Uma letra trocada | 60 | 58 |
| Um dígito trocado | 52 | 61 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img src="assets/brand/chart-pt-BR-light.svg" width="100%" alt="Dígitos hexadecimais do hash que mudam após cada edição de um artigo sintético: 0 nas cinco edições neutras, 58 para uma quebra de linha entre duas tags, 60 para uma letra, 52 para um dígito">
</picture>

As contagens de 58, 60 e 52 dígitos em 64 são uma propriedade do SHA-256 neste único artigo sintético, não uma medida do tamanho da edição. A quebra de linha muda o hash do HTML canônico e não o do texto puro. Um teste de adulteração em um registro sintético de 3 linhas edita cada linha por vez sem recalcular o hash da própria linha: a checagem da cadeia aponta 3 de 3. Uma linha editada e com o hash refeito passa por ela (veja abaixo).

## O que é e o que não é afirmado

| Afirmado | Não afirmado |
|---|---|
| `INALTERADO` significa que o HTML canônico do texto conferido tem o hash registrado para a última versão daquele endereço; o hash do texto puro é guardado, mas não comparado | Que o artigo seja verdadeiro, equilibrado ou completo, nem que a página ficou igual entre duas checagens; nada aqui lê nem julga conteúdo |
| Uma correção é uma nova versão com motivo não vazio e o hash da anterior; uma versão antiga é reconhecida (`DESATUALIZADO`) | Que o carimbo relatado pertença a essa versão antiga: o verificador relata o carimbo do dia da última versão registrada |
| Uma linha editada no lugar, sem recalcular o próprio hash, é apontada pela checagem da cadeia | Que a checagem da cadeia pegue uma edição cujo hash de linha foi recalculado: a reescrita da última linha, do arquivo inteiro ou a remoção das últimas linhas passam por ela, e só a raiz do dia carimbada difere. O `verificar.py` recalcula a raiz do dia e a compara com `carimbos/<dia>.root` (código de saída 4 quando diferem ou o arquivo falta), e depois roda `ots verify` no carimbo; uma reescrita que também troque o arquivo `.root` só é pega por esse último passo, cujo resultado não muda a resposta |
| `registrado_em` é escrito pelo relógio de quem registra | Que ele seja validado, nem que o portal registre todo artigo na hora da publicação: só um carimbo confirmado da raiz do dia, comparado com a raiz recalculada a partir do registro, limita quando o registro existia |
| Edições neutras (tabela acima) não mudam o hash | Que toda reformatação seja neutra: espaço em branco entre duas tags e a ordem dos atributos podem mudá-lo, a forma canônica descarta o que filtra (como o atributo `hidden`) e não reescapa o texto, então `&lt;b&gt;` e `<b>` em um corpo dão o mesmo HTML canônico |
| Só os nomes dos campos de metadados são conferidos com a lista branca | Que o conteúdo desses campos seja validado (uma lista de fontes, um hash, um motivo de correção) |
| O verificador imprime o resultado de `ots verify` ao lado da sua resposta | Que o carimbo fosse válido: a resposta não depende desse resultado |

Enquanto as páginas do portal não trouxerem os marcadores `<!--selo:ini-->` e `<!--selo:fim-->`, o `verificar.py` calcula o hash da página inteira e avisa; o hash pode então diferir do registrado (o portal ainda não os coloca). As figuras e os números acima vêm de um artigo sintético e não dizem nada sobre nenhum artigo registrado.

## Integridade

Não há um hash de cadeia único para o repositório: o selo é o próprio registro. O [`CONTRIBUTING.pt-BR.md`](docs/community/CONTRIBUTING.pt-BR.md) lista `registro/registro.jsonl` e `carimbos/` como arquivos congelados (correção é uma nova linha ou uma errata datada, nunca uma edição), e a [ADR 0002](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md) registra que o selo cobre `registro/registro.jsonl`. O `run_all.py` confere a cadeia; não confere os carimbos. Confira com:

```bash
python3 run_all.py                          # deve imprimir: cadeia: íntegra
ots verify carimbos/<AAAA-MM-DD>.root.ots   # só depois que existir um carimbo atualizado
```

A cadeia e a raiz do dia podem ser recalculadas offline por qualquer pessoa a partir de `registro/registro.jsonl`; os hashes dos artigos não, porque o registro guarda os hashes e não o corpo do artigo. O carimbo é evidência congelada que se verifica, não se re-roda. Os recursos gráficos do README, o `assets/brand/facts.json` e os cinco arquivos README ficam fora do selo; o [`tests/test_brand_numbers.py`](tests/test_brand_numbers.py) confere os números e a estrutura deles, e a [ADR 0003](docs/adr/0003-readme-art-and-five-language-readme-checked-by-tests.md) registra o porquê.

## Estrutura

```text
selo/canonico.py     forma canônica e os dois hashes
selo/registro.py     acréscimo, checagem da cadeia, raiz do dia, lista branca
verificar.py         verificação de um artigo em um comando
carimbar.py          grava e carimba a raiz do dia (só de dia UTC encerrado)
anexo.py            guarda do CI: o registro só cresce
run_all.py           testes, depois a checagem da cadeia
registro/            o registro (criado pela primeira entrada)
carimbos/            raízes do dia e suas provas OpenTimestamps
tests/               testes, incluindo a verificação dos números do README
assets/brand/        banner, cartões, gráfico (5 idiomas, 2 temas) e make_brand.py
assets/demo/         gravações de terminal e o exemplo sintético
docs/adr/            decisões; docs/community/ guarda as traduções dos arquivos da comunidade
```

## Como contribuir

Leia o [`CONTRIBUTING.pt-BR.md`](docs/community/CONTRIBUTING.pt-BR.md) (também em [English](CONTRIBUTING.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md) e [עברית](docs/community/CONTRIBUTING.he.md)), o [código de conduta](docs/community/CODE_OF_CONDUCT.pt-BR.md) e a [política de segurança](SECURITY.md) (em inglês). Um número que não confere vai no formulário "result mismatch".

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com/research/)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Como citar

A versão 0.1.1 é um beta sem DOI: cite o repositório e a versão. Os metadados legíveis por máquina estão em [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json).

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

## Licença

Código e documentação: [MIT](LICENSE). A marca do Codex Hash Research Laboratory é uma marca da Codex Hash Ltda.: seus dois arquivos de imagem têm a licença MIT junto com o repositório, que não concede direito de usar a marca em outra obra. Veja o [`NOTICE`](NOTICE).

## Referências-âncora

- National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
- Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)* (RFC 8785). https://www.rfc-editor.org/rfc/rfc8785
- Unicode Consortium. *Unicode Normalization Forms* (UAX #15). https://unicode.org/reports/tr15/
- OpenTimestamps. *Timestamping with the Bitcoin blockchain*. https://opentimestamps.org/
