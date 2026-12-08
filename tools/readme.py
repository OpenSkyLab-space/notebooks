"""Write README.md (English) and README.cs.md (Czech) with the notebooks grouped by lab.

One row per lab; the cell lists its versions (place or camera, advanced) with links to Colab, the
notebook file and its description. The notebooks themselves stay where they are: the Colab links and
the links from the website point to blob/main/<stem>_<lang>.ipynb.

Usage:
    python tools/readme.py
"""
from build import AI_NOTE, REPO, ROOT, SITE, units

COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main"

# Version label by the suffix after the lab stem (the empty suffix is the main version).
VERSION = {
    "": {"cs": "Praha", "en": "Prague"},
    "brno": {"cs": "Brno", "en": "Brno"},
    "hluboka": {"cs": "Hluboká", "en": "Hluboká"},
    "pro": {"cs": "pokročilá", "en": "advanced"},
}
# Labs whose versions differ by something other than the place.
VERSION_BY_LAB = {
    "multispectral_calibration": {
        "": {"cs": "RedEdge-MX", "en": "RedEdge-MX"},
        "altum": {"cs": "Altum", "en": "Altum"},
        "altum_pt": {"cs": "Altum-PT", "en": "Altum-PT"},
    },
}
SINGLE = {"cs": "jedna verze", "en": "single version"}
ORDER = ["", "brno", "hluboka", "altum", "altum_pt", "pro"]

T = {
    "en": {
        "file": "README.md",
        "title": "OpenSkyLab · notebooks for the labs",
        "other": "[Česky](README.cs.md)",
        "intro": f"""Google Colab notebooks for the [OpenSkyLab]({SITE}) interactive labs on remote sensing and drones.
Every notebook works with real open data, has 4 to 6 tasks and parameters for the student to change.
Each one can be done on its own, without the lab; settings from the lab can be pasted in but are optional.""",
        "versions": """Most labs have several versions with the same tasks: **Prague**, **Brno** and **Hluboká** use data from
the area around that place, so each group or student can work on a different area, and the **advanced** version
goes further for stronger students. Every notebook exists in English (`_en`) and Czech (`_cs`).""",
        "count": lambda n, l: f"{n} notebooks for {l} labs, each in two languages.",
        "head": "| Lab | Versions |",
        "open": "Open in Colab",
        "about": "about",
        "how_h": "How they are made",
        "how": """Both language versions and their descriptions are generated from one source in `src/<stem>.py`
(`python tools/build.py`, `python tools/docs.py`, this file with `python tools/readme.py`) and, before
publishing, run in full on real data (`python tools/run.py`), so the stored outputs come from a real run.""",
        "lic_h": "Licence",
        "lic": """Text and code: OpenSkyLab, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data are under the
licences of their providers, listed in each notebook.""",
    },
    "cs": {
        "file": "README.cs.md",
        "title": "OpenSkyLab · notebooky k laboratořím",
        "other": "[English](README.md)",
        "intro": f"""Notebooky pro Google Colab k interaktivním laboratořím [OpenSkyLab]({SITE}) o dálkovém průzkumu a dronech.
Každý notebook pracuje se skutečnými otevřenými daty, má 4 až 6 úkolů a parametry, které student mění.
Každý jde splnit samostatně, bez laboratoře; nastavení z laboratoře se do něj dá vložit, ale není nutné.""",
        "versions": """Většina laboratoří má několik verzí se stejnými úkoly: **Praha**, **Brno** a **Hluboká** pracují s daty
z okolí daného místa, takže každá skupina nebo student může mít jiné území, a **pokročilá** verze jde dál pro
zdatnější studenty. Každý notebook existuje česky (`_cs`) a anglicky (`_en`).""",
        "count": lambda n, l: f"{n} notebooků k {l} laboratořím, každý ve dvou jazycích.",
        "head": "| Laboratoř | Verze |",
        "open": "Otevřít v Colabu",
        "about": "popis",
        "how_h": "Jak vznikají",
        "how": """Obě jazykové verze i jejich popisy se generují z jednoho zdroje v `src/<kmen>.py`
(`python tools/build.py`, `python tools/docs.py`, tento soubor `python tools/readme.py`) a před zveřejněním
se celé spustí na skutečných datech (`python tools/run.py`), takže uložené výstupy jsou z opravdového běhu.""",
        "lic_h": "Licence",
        "lic": """Text a kód: OpenSkyLab, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data mají licence svých
poskytovatelů, uvedené v každém notebooku.""",
    },
}


def labs():
    """{lab stem: (visual names, [(suffix, notebook stem, meta), ...])} in source order."""
    out = {}
    for path in sorted((ROOT / "src").glob("*.py")):
        if path.stem.startswith("_"):
            continue
        for stem, meta, _ in units(path.stem):
            lab = meta["visual_stem"]
            suffix = stem[len(lab) + 1:] if stem != lab else ""
            out.setdefault(lab, (meta["visual"], []))[1].append((suffix, stem, meta))
    for _, items in out.values():
        items.sort(key=lambda it: ORDER.index(it[0]) if it[0] in ORDER else len(ORDER))
    return out


def label(lab, suffix, single, lang):
    if single:
        return SINGLE[lang]
    names = VERSION_BY_LAB.get(lab, {}).get(suffix) or VERSION.get(suffix)
    if names is None:
        raise SystemExit(f"tools/readme.py: no label for version '{suffix}' of {lab}; add it to VERSION or VERSION_BY_LAB")
    return names[lang]


def write(lang, data):
    t = T[lang]
    rows, total = [], 0
    for lab, (visual, items) in data.items():
        lines = []
        for suffix, stem, meta in items:
            total += 1
            name = label(lab, suffix, len(items) == 1, lang)
            nb = f"{stem}_{lang}.ipynb"
            lines.append(
                f"**{name}** · {meta['minutes']} min · [{t['open']}]({COLAB}/{nb}) · [`.ipynb`]({nb}) · "
                f"[{t['about']}](docs/{lang}/{stem}.md)")
        rows.append(f"| [{visual[lang]}]({SITE}/edu_viz_{lab}.html) | {'<br>'.join(lines)} |")
    text = f"""# {t['title']}

{t['other']}

{t['intro']}

{t['versions']}

{t['count'](total, len(data))}

{t['head']}
|---|---|
{chr(10).join(rows)}

## {t['how_h']}

{t['how']}

## {t['lic_h']}

{t['lic']}

{AI_NOTE[lang]}
"""
    (ROOT / t["file"]).write_text(text, encoding="utf-8")
    print(f"{t['file']}: {total} notebooks, {len(data)} labs")


def main():
    data = labs()
    for lang in ("en", "cs"):
        write(lang, data)


if __name__ == "__main__":
    main()
