<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. The verifier compares the day root with the stamped one; the append-only guard reads the history

- Status: accepted
- Date: 2026-12-22

## Context

Two controls promised more than they did. The CI step meant to keep `registro/registro.jsonl` append-only ran on a
shallow checkout, so `HEAD~1` did not exist and the check was skipped without a message; it also ignored pull
requests. And `verificar.py` ran `ots verify` on the stamp but never recomputed the day root and compared it with
`carimbos/<day>.root`, which is the only thing that exposes a record whose last line was rewritten and re-hashed
(the chain check cannot see it). The README stated the second limit; the first was silent.

## Decision

1. `verificar.py` recomputes the root of the day of the last registered version, of the day of the version the page shows, and of every day that has a stamped root, and compares each with `carimbos/<day>.root`. A root that differs, or a missing file, ends with exit code 4 when nothing else failed; a stamped root with no line in the record is a difference, which is what exposes a deleted correction. `carimbar.py` refuses a UTC day that has not ended, because a later registration would change the root and the guard refuses a rewritten root. The `ots verify` result is still printed beside the answer and still does not change it.
2. `anexo.py <base>` compares the record with a base commit: an old line that changed or vanished, or a stamped
   `.root` that changed, fails. CI checks out the full history and passes the pull request base, or the commit
   before the push; a branch with no known base is compared with `origin/main`. `.ots` files may change.
3. The version is written in `selo/__init__.py` and a test requires CITATION, codemeta, Zenodo metadata and the five
   READMEs to agree with it.
4. `NOTICE` states the laboratory mark as a trademark of Codex Hash Ltda. rather than as a file under reserved
   copyright: the two image files are distributed under the MIT License with the repository, and the License gives
   no right to use the mark to identify another work.

## Alternatives considered

- A shell one-liner in the workflow: rejected, it is how the first guard went silent; a Python script has tests.
- Failing the verifier when `ots verify` fails: rejected for now, a pending stamp is normal for hours after a day
  is stamped and the README documents that the answer does not depend on it.

## Consequences

- The record is still empty and no stamp exists; both controls are exercised by tests on synthetic records only.
- A rewrite that also replaces the `.root` file is caught only by `ots verify` against the Bitcoin-anchored proof
  and by the CI guard, which refuses a changed `.root`.
