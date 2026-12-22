# Security policy

This repository is an append-only, hash-chained public record, a set of command-line scripts. It runs no service and holds no secrets. `verificar.py` fetches only the page address you give it, and `carimbar.py` sends only a hash (the day's root) to the public OpenTimestamps calendars; the repository stores no personal data of its own.

## What counts as a security issue here

- A way to make the integrity check (`python run_all.py` (chain check)) pass on altered content, or fail on unaltered content.
- Code in `selo/`, `verificar.py`, `carimbar.py`, `anexo.py` and `run_all.py` that executes untrusted input, writes outside the paths it documents, or overwrites a frozen file.
- A tool the code calls that is vulnerable in a way that matters here: the code uses only the Python standard library, `pytest` and `ruff` run only the tests and the lint, and `ots` (the OpenTimestamps client) runs only in `carimbar.py` and `verificar.py`.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/mundo-politico-selo/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (the append-only record under `registro/`) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the current main branch is maintained, and only for the issues above.
