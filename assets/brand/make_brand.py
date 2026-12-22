# SPDX-License-Identifier: MIT
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README by running the repository's own code (``selo.canonico``,
``selo.registro``) on a synthetic article and a synthetic three-line record; no number is typed by
hand. Claim map ("no picture without a claim"): banner and card 1, the neutral edits (line endings,
repeated spaces, script and style elements, tracking attributes, Unicode form) that leave both hashes
unchanged; card 2 and the chart, the content edits (one letter, one digit) that change the hash and
how many of its 64 hex digits differ, with one non-neutral formatting edit shown as a limit; card 3,
the single-line alterations of a three-line record that the chain check flags; card 4, the size of the
field allow-list of ``selo.registro``. The article is synthetic: the pictures say nothing about any
registered article.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` (and ``lab-lockup-dark.png``) for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only; Pillow, if present, also derives the dark laboratory mark).

Status
------
Presentation of what the repository's own code does on synthetic data; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/mundo-politico-selo
"""

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": {"rtl": False, "thousands": ",", "decimal": "."},
    "pt-BR": {"rtl": False, "thousands": ".", "decimal": ","},
    "es": {"rtl": False, "thousands": ".", "decimal": ","},
    "it": {"rtl": False, "thousands": ".", "decimal": ","},
    "he": {"rtl": True, "thousands": ",", "decimal": "."},
}
THEMES = {
    "dark": {
        "bg": "#0f1115",
        "panel": "#171a21",
        "line": "#343b47",
        "ink": "#e6e8ec",
        "mute": "#a3acb9",
        "acc": "#fb923c",
        "on_acc": "#2a1203",
        "neg": "#60a5fa",
        "flat": "#7b8696",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f3f5f8",
        "line": "#c6ccd6",
        "ink": "#1b1f27",
        "mute": "#4d5766",
        "acc": "#c2410c",
        "on_acc": "#ffffff",
        "neg": "#1d4ed8",
        "flat": "#8b95a5",
    },
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>'
        )
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts)
    )
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(
        f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>'
    )
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang))
            if "vars" in spec
            else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(
        f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True)
    )
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [
        (r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]
    ]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get(
            "zero_stub", True
        )  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(
                text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end")
            )
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(
                text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start")
            )
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(
        f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows
    )
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json
import sys
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

# A synthetic article body: blocks are separated by a blank line, as the canonical form keeps them.
BASE = (
    "<article>\n\n<h1>Texto de exemplo</h1>\n\n"
    "<p>Parágrafo sintético, com ação e coração: 12 de 40.</p></article>"
)
# (key, neutral?, edited body). Neutral = both hashes stay equal; the rest must change the hash.
EDITS = (
    ("endings", True, BASE.replace("\n\n", "\r\n\r\n\r\n\r\n")),
    ("spaces", True, BASE.replace("Parágrafo sintético", "Parágrafo \t  sintético")),
    (
        "scripts",
        True,
        BASE.replace("</h1>", "</h1><script>x()</script><style>p{}</style>"),
    ),
    (
        "attrs",
        True,
        BASE.replace("<p>", '<p id="a" class="b" style="c" data-x="d" onclick="e()">'),
    ),
    ("nfd", True, unicodedata.normalize("NFD", BASE)),
    ("newline", False, BASE.replace("</p></article>", "</p>\n</article>")),
    ("letter", False, BASE.replace("exemplo", "exemplu")),
    ("digit", False, BASE.replace("12 de 40", "13 de 40")),
)
CONTENT = ("letter", "digit")


def _differ(a: str, b: str) -> int:
    return sum(x != y for x, y in zip(a, b, strict=True))


def _tamper_flagged() -> tuple[int, int]:
    """Alter each line of a synthetic three-line record in turn and count how often the chain check flags it."""
    from selo.registro import adicionar, conferir_cadeia

    with tempfile.TemporaryDirectory() as tmp:
        rec = Path(tmp) / "record.jsonl"
        for i in range(3):
            adicionar(
                f"<p>{i}</p>",
                {"url": f"https://example.org/{i}"},
                rec,
                f"2026-01-0{i + 1}T{0:02d}:00:00Z",
            )
        lines = rec.read_text(encoding="utf-8").splitlines()
        flagged = 0
        for i in range(len(lines)):
            row = json.loads(lines[i])
            row["texto_sha256"] = "0" * 64
            bad = lines[:i] + [json.dumps(row)] + lines[i + 1 :]
            alt = Path(tmp) / "altered.jsonl"
            alt.write_text("\n".join(bad) + "\n", encoding="utf-8")
            flagged += bool(conferir_cadeia(alt))
        return flagged, len(lines)


def _stored_fields() -> int:
    """Count the fields of a stored line when every allow-listed field is given."""
    from selo.registro import CAMPOS, adicionar

    with tempfile.TemporaryDirectory() as tmp:
        line = adicionar(
            "<p>x</p>",
            {k: "x" for k in CAMPOS},
            Path(tmp) / "record.jsonl",
            "2026-01-01T00:00:00Z",
        )
    return len(line)


def measure() -> dict:
    """Run the repository's own code on the synthetic article and record, return what the pictures show.

    Returns
    -------
    dict
        Per-edit count of hex digits of the canonical-HTML hash that differ from the original
        (``rows``), how many neutral edits kept both hashes and how many content edits changed the
        hash, how many single-line alterations the chain check flagged, and the size of the field
        allow-list; also written to ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    sys.path.insert(0, str(ROOT))
    from selo.canonico import hashes
    from selo.registro import CAMPOS

    base = hashes(BASE)
    rows, rows_text, kept, changed = {}, {}, 0, 0
    neutral = [e for e in EDITS if e[1]]
    for key, is_neutral, body in EDITS:
        h = hashes(body)
        rows[key] = _differ(h["html_sha256"], base["html_sha256"])
        rows_text[key] = _differ(h["texto_sha256"], base["texto_sha256"])
        same = h == base
        assert same == is_neutral, key
        kept += same and is_neutral
        changed += key in CONTENT and not same
    flagged, lines = _tamper_flagged()
    return {
        "rows": rows,
        "rows_text": rows_text,
        "neutral_kept": kept,
        "neutral_total": len(neutral),
        "content_changed": changed,
        "content_total": len(CONTENT),
        "tamper_flagged": flagged,
        "tamper_total": lines,
        "allow_list": len(CAMPOS),
        "stored_fields": _stored_fields(),
        "hash_hex_digits": len(base["html_sha256"]),
        "hashes_per_version": len(base),
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "nk": f["neutral_kept"],
        "nn": f["neutral_total"],
        "ck": f["content_changed"],
        "cn": f["content_total"],
        "hx": f["hash_hex_digits"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


def mark_seal(x: int, y: int, c: dict) -> str:
    """Mark for a record chain: three linked blocks, the first one in the accent colour."""
    g = [
        (
            f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="2"/>'
        )
    ]
    for i in range(3):
        bx, by = x + 22 + i * 34, y + 40 + i * 24
        if i:
            g.append(
                f'<line x1="{bx - 12}" y1="{by - 6}" x2="{bx + 2}" y2="{by + 4}" '
                f'stroke="{c["line"]}" stroke-width="4" stroke-linecap="round"/>'
            )
        g.append(
            f'<rect x="{bx}" y="{by}" width="48" height="32" rx="8" '
            f'fill="{c["acc"] if i == 0 else c["flat"]}"/>'
        )
        g.append(
            f'<rect x="{bx + 10}" y="{by + 13}" width="{26 if i == 0 else 18}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


MARK_FUNCS["seal"] = mark_seal

SPEC = {
    "repo": "mundo-politico-selo",
    "mark": "seal",
    "vars": _vars,
    "text": {
        "en": {
            "title": "Verifiable seal for Mundo Político",
            "tag": "On a synthetic article, {nk}/{nn} neutral edits keep the hash and {ck}/{cn} content edits change it. It checks the text against the record, not its truth.",
            "chips": "append-only SHA-256 chain  ·  OpenTimestamps stamp  ·  one-command check",
            "cards": [
                "neutral edits (line endings, spaces, scripts, styling attributes, Unicode form) leave both hashes unchanged",
                "content edits (one letter, one digit) change the hash of the canonical HTML",
                "line edits without re-hashing the line, in a three-line synthetic record, flagged by the chain check",
                "metadata fields on the allow-list; adding a version with any other field is refused",
            ],
            "chart_title": "Synthetic article: how many of the {hx} hex digits of the hash change after each edit",
            "note": "Synthetic article, not a registered one: hex digits of the canonical-HTML SHA-256 that differ from the original; 0 means that hash is identical.",
        },
        "pt-BR": {
            "title": "Selo verificável do Mundo Político",
            "tag": "Em um artigo sintético, {nk}/{nn} edições neutras mantêm o hash e {ck}/{cn} edições de conteúdo o mudam. Confere o texto com o registro, não a sua verdade.",
            "chips": "cadeia SHA-256 só de acréscimo  ·  carimbo OpenTimestamps  ·  verificação em um comando",
            "cards": [
                "edições neutras (fim de linha, espaços, scripts, atributos de estilo, forma Unicode) mantêm os dois hashes",
                "edições de conteúdo (uma letra, um dígito) mudam o hash do HTML canônico",
                "edições de linha sem refazer o hash dela, em um registro sintético de três linhas, apontadas pela cadeia",
                "campos de metadados na lista branca; adicionar uma versão com outro campo é recusado",
            ],
            "chart_title": "Artigo sintético: quantos dos {hx} dígitos hexadecimais do hash mudam após cada edição",
            "note": "Artigo sintético, não registrado: dígitos hexadecimais do SHA-256 do HTML canônico que diferem do original; 0 significa hash idêntico.",
        },
        "es": {
            "title": "Sello verificable de Mundo Político",
            "tag": "En un artículo sintético, {nk}/{nn} ediciones neutras conservan el hash y {ck}/{cn} de contenido lo cambian. Compara el texto con el registro, no su veracidad.",
            "chips": "cadena SHA-256 solo de adición  ·  sello de tiempo OpenTimestamps  ·  verificación en un comando",
            "cards": [
                "ediciones neutras (líneas, espacios, scripts, estilos, forma Unicode) conservan ambos hashes",
                "ediciones de contenido (una letra, un dígito) cambian el hash del HTML canónico",
                "ediciones de línea sin rehacer su hash, en un registro sintético de tres líneas, señaladas por la cadena",
                "campos de metadatos en la lista blanca; añadir una versión con otro campo se rechaza",
            ],
            "chart_title": "Artículo sintético: cuántos de los {hx} dígitos hexadecimales del hash cambian tras cada edición",
            "note": "Artículo sintético, no registrado: dígitos hexadecimales del SHA-256 del HTML canónico que difieren del original; 0 significa hash idéntico.",
        },
        "it": {
            "title": "Sigillo verificabile di Mundo Político",
            "tag": "In un articolo sintetico, {nk}/{nn} modifiche neutre mantengono l'hash e {ck}/{cn} di contenuto lo cambiano. Confronta il testo con il registro, non la sua verità.",
            "chips": "catena SHA-256 solo in aggiunta  ·  marca temporale OpenTimestamps  ·  verifica con un comando",
            "cards": [
                "modifiche neutre (fine riga, spazi, script, attributi di stile, forma Unicode) mantengono entrambi gli hash",
                "modifiche di contenuto (una lettera, una cifra) cambiano l'hash dell'HTML canonico",
                "modifiche di riga senza rifare il suo hash, in un registro sintetico di tre righe, segnalate dalla catena",
                "campi di metadati consentiti; aggiungere una versione con un altro campo è rifiutato",
            ],
            "chart_title": "Articolo sintetico: quante delle {hx} cifre esadecimali dell'hash cambiano dopo ogni modifica",
            "note": "Articolo sintetico, non registrato: cifre esadecimali dello SHA-256 dell'HTML canonico che differiscono dall'originale; 0 significa hash identico.",
        },
        "he": {
            "title": "חותם בר-אימות של Mundo Político",
            "tag": "במאמר סינתטי, {nk}/{nn} עריכות ניטרליות משאירות את ה-hash, ו-{ck}/{cn} עריכות תוכן משנות אותו. הבדיקה משווה טקסט לרישום, לא בודקת אם הוא נכון.",
            "chips": "שרשרת SHA-256 להוספה בלבד  ·  חותמת זמן של OpenTimestamps  ·  בדיקה בפקודה אחת",
            "cards": [
                "עריכות ניטרליות (סוף שורה, רווחים, סקריפטים, תכונות עיצוב, צורת Unicode) משאירות את שני ה-hash",
                "עריכות תוכן (אות אחת, ספרה אחת) משנות את ה-hash של ה-HTML הקנוני",
                "עריכות שורה ללא חישוב מחדש של ה-hash שלה, ברישום סינתטי של שלוש שורות, שסומנו בבדיקת השרשרת",
                "שדות מטא-נתונים מותרים; הוספת גרסה עם שדה אחר נדחית",
            ],
            "chart_title": "מאמר סינתטי: כמה מ-{hx} ספרות ההקסדצימליות של ה-hash משתנות אחרי כל עריכה",
            "note": "מאמר סינתטי, לא רשום: ספרות הקסדצימליות של SHA-256 של ה-HTML הקנוני שנבדלות מהמקור; 0 פירושו hash זהה.",
        },
    },
    "cards": [
        {
            "value": lambda f, lang: f"{f['neutral_kept']}/{f['neutral_total']}",
            "tone": "neg",
        },
        {
            "value": lambda f, lang: f"{f['content_changed']}/{f['content_total']}",
            "tone": "acc",
        },
        {
            "value": lambda f, lang: f"{f['tamper_flagged']}/{f['tamper_total']}",
            "tone": "ink",
        },
        {"value": lambda f, lang: fmt(f["allow_list"], lang, 0), "tone": "ink"},
    ],
    "chart": {
        "decimals": 0,
        "zero_stub": False,
        "rows": [
            {
                "label": _row(
                    "Line endings and blank lines",
                    "Fins de linha e linhas em branco",
                    "Finales de línea y líneas en blanco",
                    "Fine riga e righe vuote",
                    "סוף שורה ושורות ריקות",
                ),
                "value": lambda f: f["rows"]["endings"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Repeated spaces",
                    "Espaços repetidos",
                    "Espacios repetidos",
                    "Spazi ripetuti",
                    "רווחים רצופים",
                ),
                "value": lambda f: f["rows"]["spaces"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Script and style elements",
                    "Elementos script e style",
                    "Elementos script y style",
                    "Elementi script e style",
                    "רכיבי script ו-style",
                ),
                "value": lambda f: f["rows"]["scripts"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "id, class, style, data-*, on* attributes",
                    "Atributos id, class, style, data-*, on*",
                    "Atributos id, class, style, data-*, on*",
                    "Attributi id, class, style, data-*, on*",
                    "תכונות מעקב ועיצוב",
                ),
                "value": lambda f: f["rows"]["attrs"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Unicode form (NFD instead of NFC)",
                    "Forma Unicode (NFD em vez de NFC)",
                    "Forma Unicode (NFD en vez de NFC)",
                    "Forma Unicode (NFD invece di NFC)",
                    "צורת Unicode (\u200fNFD במקום NFC)",
                ),
                "value": lambda f: f["rows"]["nfd"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Newline between two tags (not neutral)",
                    "Quebra de linha entre tags (não neutra)",
                    "Salto de línea entre etiquetas (no neutro)",
                    "A capo tra due tag (non neutro)",
                    "ירידת שורה בין תגים (לא ניטרלית)",
                ),
                "value": lambda f: f["rows"]["newline"],
                "tone": "neg",
            },
            {
                "label": _row(
                    "One letter changed",
                    "Uma letra trocada",
                    "Una letra cambiada",
                    "Una lettera cambiata",
                    "אות אחת הוחלפה",
                ),
                "value": lambda f: f["rows"]["letter"],
                "tone": "acc",
            },
            {
                "label": _row(
                    "One digit changed",
                    "Um dígito trocado",
                    "Un dígito cambiado",
                    "Una cifra cambiata",
                    "ספרה אחת הוחלפה",
                ),
                "value": lambda f: f["rows"]["digit"],
                "tone": "acc",
            },
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def spec_for(facts: dict) -> dict:
    """Return ``SPEC`` with the ``{name}`` fields of every chart title filled from ``facts``."""
    spec = {**SPEC, "text": {k: dict(v) for k, v in SPEC["text"].items()}}
    for lang, t in spec["text"].items():
        t["chart_title"] = t["chart_title"].format(**_vars(facts, lang))
    return spec


def dark_mark() -> None:
    """Derive ``lab-lockup-dark.png`` from the original light mark: black stroke -> theme ink."""
    from PIL import Image  # optional: only this derivation needs Pillow

    light = Image.open(OUT / "lab-lockup-light.png").convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2) + "\n", encoding="utf-8"
    )
    names = write_all(spec_for(facts), OUT, facts)
    try:
        dark_mark()
    except ImportError:
        print("Pillow missing: lab-lockup-dark.png left as committed")
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
