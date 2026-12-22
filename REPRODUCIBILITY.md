# Reprodutibilidade

O selo tem dois tipos de evidência (contrato "two-seals").

| Selo | O que é | Pode ser re-rodado? |
|---|---|---|
| Derivação | hashes, cadeia e raiz do dia calculados a partir de `registro/registro.jsonl` | **Sim**, por qualquer pessoa, offline: `python3 run_all.py` |
| Evidência congelada | o fato de que um texto existia numa data (carimbo OpenTimestamps em `carimbos/*.ots`, ancorado no Bitcoin) | **Não se re-roda**: verifica-se (`ots verify`); só vale se o carimbo foi confirmado |

## Track 1 (leve, offline)

```bash
python3 run_all.py
```

Roda os testes (fixtures sintéticas) e confere a cadeia do registro.

## Track 2 (completo)

```bash
python3 verificar.py <URL-do-artigo>
```

Baixa a página, canonicaliza, compara com o registro, recalcula a raiz do dia da última versão, a do dia da versão que a página mostra e a de todo dia com carimbo, e as compara com `carimbos/<dia>.root` (código de saída 4 se diferem ou se o arquivo falta) e roda `ots verify` no carimbo. Precisa de rede e do cliente `ots` (ou `uvx`).

## Guarda do registro (CI)

```bash
python3 anexo.py <commit-base>
```

Falha se uma linha antiga de `registro/registro.jsonl` mudou ou sumiu, ou se um `carimbos/*.root` existente foi alterado ou removido. O CI roda isso com o histórico inteiro (`fetch-depth: 0`) contra a base do pull request ou contra o commit anterior do envio. Os arquivos `.ots` podem mudar: `ots upgrade` os reescreve quando o Bitcoin confirma.

## O que NÃO pode ser re-rodado

- A data exata de um carimbo pendente (antes de `ots upgrade` confirmar no Bitcoin).
- O conteúdo das fontes citadas pelo artigo: o repo guarda só hash e link, não o conteúdo.
- O processo editorial do portal (prompt, modelo): o repo guarda só `prompt_id`/`prompt_sha256` declarados pelo portal; o selo não audita isso.
