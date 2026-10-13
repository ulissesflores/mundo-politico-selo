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

Baixa a página, canonicaliza, compara com o registro e roda `ots verify` na raiz do dia. Precisa de rede e do cliente `ots` (ou `uvx`).

## O que NÃO pode ser re-rodado

- A data exata de um carimbo pendente (antes de `ots upgrade` confirmar no Bitcoin).
- O conteúdo das fontes citadas pelo artigo: o repo guarda só hash e link, não o conteúdo.
- O processo editorial do portal (prompt, modelo): o repo guarda só `prompt_id`/`prompt_sha256` declarados pelo portal; o selo não audita isso.
