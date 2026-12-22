<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" width="100%" alt="חותם בר-אימות של Mundo Político: במאמר סינתטי, 5/5 עריכות ניטרליות משאירות את ה-hash ללא שינוי ו-2/2 עריכות תוכן משנות אותו; הבדיקה משווה טקסט לרישום, לא בודקת אם הוא נכון">
</picture>

# חותם בר-אימות של Mundo Político

**מאפשר לכל אחד לבדוק שמאמר עדיין תואם את הטקסט שנרשם עבורו, ומשאיר כל תיקון בהיסטוריה.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

![גרסה](https://img.shields.io/badge/version-0.1.1--beta-orange) ![רישיון](https://img.shields.io/badge/license-MIT-blue) ![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational) ![תלויות](https://img.shields.io/badge/runtime-standard_library_only-success) ![רישום](https://img.shields.io/badge/record-append--only_SHA--256_chain-6f42c1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18567/badge)](https://www.bestpractices.dev/projects/18567)

</div>

> [!WARNING]
> **בטא (0.x), ללא תוקף רטרואקטיבי:** רק מאמרים שנרשמים מעכשיו ואילך מקבלים חותם. מאמר ללא שורה ברישום עונה `NÃO REGISTRADO` ("לא רשום"), אף פעם לא "שקרי". תמונת מצב של 2026-12-22: ב-`registro/` אין עדיין אף רשומה וב-`carimbos/` אין עדיין אף חותמת זמן, ולכן כל כתובת שהמאמת מצליח לקרוא עונה `NÃO REGISTRADO`.

> [!IMPORTANT]
> **ממצא:** במאמר סינתטי, 5/5 עריכות ניטרליות (סוף שורה, רווחים רצופים, רכיבי script ו-style, תכונות מעקב ועיצוב, צורת Unicode) משאירות את שני ערכי ה-hash, ו-2/2 עריכות תוכן (אות אחת, ספרה אחת) משנות את ה-hash. הבדיקה אומרת אם לטקסט המוצע היום יש ה-hash של ה-HTML הקנוני שנרשם לכתובתו, והרישום שומר **עקבות של השלבים המוצהרים** (גרסת ה-prompt לפי hash, מאמתים, מקורות). היא **אינה** מראה שהתוכן נכון, שהדף נשאר זהה בין שתי בדיקות, או שהיומן של הפורטל עצמו מהימן: הרישום הוא הצהרה עצמית, והחותם מראה עקביות ועקבות, לא ביקורת חיצונית.

<div dir="rtl">

**מאמר:** אין. זהו מאגר תוכנה ללא DOI; המפרט הוא קובץ README זה וקובץ [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (כתוב בפורטוגלית).

## מה המאגר תורם

1. **צורה קנונית אחת של גוף מאמר** (`selo/canonico.py`): Unicode NFC, סיומות שורה מסוג LF, הסרת רווחים בתחילת הטקסט ובסופו, בלי רכיבי script ו-style, בלי תכונות בשם `id`, `class`, `style`, `on*` או `data-*` (סינון לפי שם), ובלי תכונה ללא ערך (למשל `hidden`). שני ערכי hash לכל גרסה: של ה-HTML הקנוני ושל הטקסט הפשוט.
2. **רישום להוספה בלבד** (`registro/registro.jsonl`) שבו כל שורה נושאת את ה-hash של הקודמת; תיקון הוא גרסה חדשה של אותה כתובת עם נימוק שאינו ריק, והגרסה הקודמת עדיין מזוהה.
3. **בדיקה בפקודה אחת** (`verificar.py`) שמשווה את ה-HTML הקנוני של הדף המוצג היום לרישום ועונה: זהה לגרסה הרשומה האחרונה, זהה לגרסה קודמת, שונה או לא רשום. היא מדווחת גם על מצב השרשרת וחותמת הזמן של OpenTimestamps.

## במבט חטוף

| | |
|---|---|
| מה זה | קוד Python ורישום ציבורי של hash, לא מחקר; אין תוצאה אמפירית |
| hash לכל גרסה | 2 (HTML קנוני וטקסט פשוט), שניהם SHA-256 |
| שדות מטא-נתונים שמתקבלים בהוספת גרסה | 9 (רשימת השדות המותרים: `url`, `video_id`, `publicado_em`, `fontes`, `prompt_id`, `prompt_sha256`, `validadores`, `modelo`, `correcao`) |
| שדות בשורה שמורה | 16 כשכל 9 ניתנים: אותם 9 ועוד 7 שהקוד כותב |
| תשובות הבדיקה | `INALTERADO`, `ALTERADO`, `DESATUALIZADO`, `NÃO REGISTRADO` |
| עיגון יומי | שורש Merkle יומי, מוחתם ב-OpenTimestamps (Bitcoin) על ידי `carimbar.py` |
| הרצה | Python 3.11+, ספרייה סטנדרטית בלבד; `pytest` לבדיקות; `ots` או `uvx` לחותמות זמן |
| גרסה | 0.1.1, בטא, טרום-פרסום ללא DOI |

## התחלה מהירה

```bash
pip install pytest        # הקוד עצמו משתמש רק בספרייה הסטנדרטית
python3 run_all.py        # בדיקות, ואחר כך בדיקת שרשרת הרישום
```

הפלט הצפוי (המספר והזמן משתנים):

```text
..............................                                  [100%]
<N> passed in <t>s
cadeia: íntegra
```

בדקו דף ללא חיבור לרשת, באמצעות עותק שמור (הדוגמה סינתטית):

```bash
python3 verificar.py https://example.org/a --html assets/demo/sample.html
```

```text
cadeia: íntegra
NÃO REGISTRADO
```

בלי `--html`, אותה פקודה עם כתובת של מאמר שפורסם מורידה את הדף, ממירה לצורה קנונית את הקטע שבין הסימנים `<!--selo:ini-->` ו-`<!--selo:fim-->` ומשווה אותו לרישום. קוד יציאה: 0 `INALTERADO`, 1 `ALTERADO`, 2 `NÃO REGISTRADO`, 3 `DESATUALIZADO`, 4 שרשרת שבורה או שורש יום השונה מהמוחתם (מדווח כשלא אירע כשל אחר). אם קיים קובץ חותמת זמן של היום ואף אחד מהכלים `ots` ו-`uvx` אינו מותקן, הסקריפט נעצר בשגיאת Python אחרי הדפסת התשובה, ובמקרה זה קוד היציאה הוא 1.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
    <img src="assets/demo/verify-light.gif" width="760" alt="הקלטת מסוף: python3 run_all.py מסתיים ב-cadeia: íntegra, ואחר כך verificar.py על דף סינתטי עונה NÃO REGISTRADO">
  </picture>
</p>

## תוצאות

מה כל עריכה של מאמר סינתטי עושה ל-hash של ה-HTML הקנוני שלו. המאמר נבנה ב-[`assets/brand/make_brand.py`](assets/brand/make_brand.py), שמריץ את הקוד של המאגר עצמו וכותב את [`assets/brand/facts.json`](assets/brand/facts.json); בדיקה אוטומטית בודקת כל מספר שלהלן.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img src="assets/brand/cards-he-light.svg" width="100%" alt="5/5 עריכות ניטרליות משאירות את שני ערכי ה-hash; 2/2 עריכות תוכן משנות את ה-hash; 3/3 שינויים בשורות ללא חישוב מחדש של ה-hash, ברישום סינתטי של שלוש שורות, סומנו בבדיקת השרשרת; 9 שדות מטא-נתונים מותרים">
</picture>

<div dir="rtl">

| עריכה של המאמר הסינתטי | מספר הספרות ההקסדצימליות השונות מתוך 64 ב-hash של ה-HTML הקנוני | מספר הספרות ההקסדצימליות השונות מתוך 64 ב-hash של הטקסט הפשוט |
|---|---|---|
| סוף שורה ושורות ריקות | 0 | 0 |
| רווחים רצופים | 0 | 0 |
| רכיבי script ו-style | 0 | 0 |
| תכונות `id`, `class`, `style`, `data-*`, `on*` | 0 | 0 |
| צורת Unicode (‏NFD במקום NFC) | 0 | 0 |
| ירידת שורה בין שני תגים (לא ניטרלית) | 58 | 0 |
| אות אחת הוחלפה | 60 | 58 |
| ספרה אחת הוחלפה | 52 | 61 |

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img src="assets/brand/chart-he-light.svg" width="100%" alt="מספר הספרות ההקסדצימליות של ה-hash שמשתנות אחרי כל עריכה של מאמר סינתטי: 0 בחמש העריכות הניטרליות, 58 בירידת שורה בין שני תגים, 60 באות אחת, 52 בספרה אחת">
</picture>

<div dir="rtl">

המספרים 58, 60 ו-52 מתוך 64 הם תוצאת חישוב SHA-256 על המאמר הסינתטי הספציפי הזה; הם אינם מדד לגודל העריכה. ירידת השורה משנה את ה-hash של ה-HTML הקנוני ולא את זה של הטקסט הפשוט. בדיקת שיבוש על רישום סינתטי של 3 שורות עורכת כל שורה בתורה בלי לחשב מחדש את ה-hash של השורה עצמה: בדיקת השרשרת מסמנת 3 מתוך 3. שורה שנערכה ושה-hash שלה חושב מחדש עוברת אותה (ראו להלן).

## מה נטען ומה לא

| נטען | לא נטען |
|---|---|
| `INALTERADO` פירושו שה-hash של ה-HTML הקנוני של הטקסט שנבדק זהה ל-hash שנרשם לגרסה האחרונה של אותה כתובת; ה-hash של הטקסט הפשוט נשמר אך אינו מושווה | שתוכן המאמר נכון, מאוזן או שלם, או שהדף נשאר זהה בין שתי בדיקות; דבר כאן אינו קורא או שופט תוכן |
| תיקון הוא גרסה חדשה עם נימוק שאינו ריק וה-hash של הקודמת; גרסה קודמת מזוהה (`DESATUALIZADO`) | שחותמת הזמן המדווחת שייכת לאותה גרסה קודמת: המאמת מדווח על חותמת הזמן של יום הגרסה הרשומה האחרונה |
| שורה ששונתה ישירות בקובץ, בלי לחשב מחדש את ה-hash שלה, מסומנת בבדיקת השרשרת | שבדיקת השרשרת תזהה שינוי שה-hash של שורתה חושב מחדש: שכתוב של השורה האחרונה, של כל הקובץ, או הסרה של השורות האחרונות אינם גורמים לבדיקת השרשרת להיכשל, ורק שורש היום המוחתם שונה. ‏`verificar.py` כן מחשב מחדש את שורש היום ומשווה אותו ל-`carimbos/<YYYY-MM-DD>.root` (קוד יציאה 4 כשהם שונים או שהקובץ חסר), ואחר כך מריץ `ots verify` על חותמת הזמן; שכתוב שמחליף גם את קובץ ה-`.root` נתפס רק בשלב האחרון הזה, שתוצאתו אינה משנה את התשובה |
| `registrado_em` נקבע לפי השעון של המערכת שמבצעת את הרישום | שהוא מאומת, או שהפורטל רושם כל מאמר בעת הפרסום: רק חותמת זמן מאושרת של השורש היומי, לאחר השוואתו לשורש שחושב מחדש מהרישום, מאפשרת לקבוע מועד שעד אליו הרישום כבר היה קיים |
| עריכות ניטרליות (הטבלה למעלה) אינן משנות את ה-hash | שכל שינוי עיצוב ניטרלי: תווי רווח בין שני תגים וסדר התכונות יכולים לשנות אותו, הצורה הקנונית משמיטה את מה שהיא מסננת (כמו התכונה `hidden`) ואינה מבצעת escape מחדש לטקסט, ולכן `&lt;b&gt;` ו-`<b>` בגוף נותנים אותו HTML קנוני |
| רק שמות שדות המטא-נתונים נבדקים מול רשימת השדות המותרים | שתוכן השדות האלה מאומת (רשימת מקורות, hash, סיבת תיקון) |
| המאמת מדפיס את תוצאת `ots verify` לצד תשובתו | שחותמת הזמן הייתה תקפה: התשובה אינה תלויה בתוצאה הזאת |

כל עוד דפי הפורטל אינם נושאים את הסימנים `<!--selo:ini-->` ו-`<!--selo:fim-->`, ‏`verificar.py` מחשב hash של הדף כולו ומודיע על כך; ה-hash עשוי אז להיות שונה מהרשום (הפורטל עדיין אינו מוסיף אותם). האיורים והמספרים שלמעלה נובעים ממאמר סינתטי ואינם אומרים דבר על אף מאמר רשום.

## שלמות

אין hash שרשרת יחיד למאגר: החותם הוא הרישום עצמו. הקובץ [`CONTRIBUTING.he.md`](docs/community/CONTRIBUTING.he.md) מונה את `registro/registro.jsonl` ואת `carimbos/` כקבצים מוקפאים (תיקון הוא שורה חדשה או הודעת תיקון מתוארכת, אף פעם לא עריכה), ו-[ADR 0002](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md) מתעד שהחותם מכסה את `registro/registro.jsonl`. ‏`run_all.py` בודק את השרשרת; הוא אינו בודק את חותמות הזמן. כדי לבדוק את חותמות הזמן, הריצו:

```bash
python3 run_all.py                          # חייב להדפיס: cadeia: íntegra
ots verify carimbos/<YYYY-MM-DD>.root.ots   # רק כשקיימת חותמת זמן ובוצע לה שדרוג (ots upgrade)
```

את השרשרת ואת שורש היום כל אחד יכול לחשב מחדש בלי רשת מתוך `registro/registro.jsonl`; לעומת זאת, את ערכי ה-hash של המאמרים אי אפשר לחשב מחדש, כי הרישום שומר את ה-hash ולא את גוף המאמר. חותמת הזמן היא ראיה שנשמרת לצורך אימות, בלי לחזור על תהליך ההחתמה. האיורים של ה-README, הקובץ `assets/brand/facts.json` וחמשת קובצי ה-README אינם כלולים בחותם; ‏[`tests/test_brand_numbers.py`](tests/test_brand_numbers.py) בודק את המספרים והמבנה שלהם, ו-[ADR 0003](docs/adr/0003-readme-art-and-five-language-readme-checked-by-tests.md) מתעד מדוע.

## מבנה

```text
selo/canonico.py     צורה קנונית ושני ערכי ה-hash
selo/registro.py     הוספה, בדיקת שרשרת, שורש היום, רשימה מותרת
verificar.py         בדיקת מאמר בפקודה אחת
carimbar.py          כותב ומחתים את שורש היום (רק של יום UTC שהסתיים)
anexo.py            שומר ה-CI: הרישום רק גדל
run_all.py           בדיקות, ואחר כך בדיקת השרשרת
registro/            הרישום (נוצר על ידי הרשומה הראשונה)
carimbos/            שורשי יום והוכחות OpenTimestamps שלהם
tests/               בדיקות, כולל בדיקת המספרים של ה-README
assets/brand/        באנר, כרטיסים, תרשים (5 שפות, 2 ערכות נושא) ו-make_brand.py
assets/demo/         הקלטות מסוף והדוגמה הסינתטית
docs/adr/            החלטות; ב-docs/community/ התרגומים של קובצי הקהילה
```

## איך לתרום

קראו את [`CONTRIBUTING.he.md`](docs/community/CONTRIBUTING.he.md) (גם ב-[English](CONTRIBUTING.md), ‏[Português](docs/community/CONTRIBUTING.pt-BR.md), ‏[Español](docs/community/CONTRIBUTING.es.md) ו-[Italiano](docs/community/CONTRIBUTING.it.md)), את [קוד ההתנהגות](docs/community/CODE_OF_CONDUCT.he.md) ואת [מדיניות האבטחה](SECURITY.md) (באנגלית). מספר שאינו תואם מדווחים בטופס "result mismatch".

## מחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com/research/)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## ציטוט

גרסה 0.1.1 היא בטא ללא DOI: צטטו את המאגר ואת הגרסה. המטא-נתונים הקריאים למכונה נמצאים ב-[`CITATION.cff`](CITATION.cff), ‏[`codemeta.json`](codemeta.json) ו-[`.zenodo.json`](.zenodo.json).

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

## רישיון

קוד ותיעוד: [MIT](LICENSE). הסימן של Codex Hash Research Laboratory הוא סימן של Codex Hash Ltda.: שני קובצי התמונה שלו ברישיון MIT יחד עם המאגר, שאינו מעניק זכות להשתמש בסימן ביצירה אחרת. ראו את [`NOTICE`](NOTICE).

## מקורות יסוד

- National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4
- Rundgren, A., Jordan, B., & Erdtman, S. (2020). *JSON Canonicalization Scheme (JCS)* (RFC 8785). https://www.rfc-editor.org/rfc/rfc8785
- Unicode Consortium. *Unicode Normalization Forms* (UAX #15). https://unicode.org/reports/tr15/
- OpenTimestamps. *Timestamping with the Bitcoin blockchain*. https://opentimestamps.org/

</div>
