# Maintenance.guide: a free study guide to software maintenance and re-engineering

**Open the site: https://omaraburub-byte.github.io/maintenance-guide/**

One page per topic, with worked examples, common mistakes, practice problems with answers, a glossary, formulas and flashcards.

Based on the course **1302485 Software Maintenance & Re-engineering** taught by **Dr. Suhair Alhaj Hassan** at Applied Science Private University (ASU), Amman. Prepared by Ahmed Abu Alrob.

## What is inside

| Part | Topics |
|---|---|
| 1 · Maintenance fundamentals | What maintenance is · Why it is hard and costly · Lehman's laws · The seven-step process |
| 2 · Impact analysis | Impact sets (SIS, CIS, DIS, AIS, FPIS) · Recall, precision and related metrics · Traceability and distance · Call graphs and traces |
| 3 · Program static analysis | Graphs and CFGs · Cyclomatic complexity and basic paths |
| 4 · Program slicing | What slicing is · Static slicing and the PDG · Dynamic slicing |
| 5 · Regression testing | Test-all and test selection · The SelectTests method |
| 6 · Code refactoring | Refactoring and code smells · Types of refactoring |
| 7 · Cost, legacy systems and re-engineering | COCOMO II and SMI · Legacy systems · Re-engineering |

**Lecture-slide rail.** Every topic page shows the lecture slides it covers in the right-hand column. A slide turns grey and gets a tick once you scroll past its section (or tick it yourself). Click a slide to enlarge it. Progress is saved in your browser. On narrow screens the rail is a drawer behind the **Slides** button. The slides are used with the lecturer's permission.

Shared pages: Home, Glossary, Formulas, Practice (all worked problems and a random quiz), Flashcards, About.

Pages for Parts 1 to 6 follow the lecture slides (Chapters 1 to 6). Part 7 follows the syllabus and standard textbooks, because no slides were available.

## Publish on GitHub Pages

Settings → Pages → *Source: Deploy from a branch* → branch `main`, folder `/ (root)` → Save. The site appears at the link above after a minute or two. Keep `.nojekyll`.

## Change or add content

The HTML in this folder is generated. Edit `source/`, then rebuild:

```bash
python3 source/build.py      # writes the HTML pages into this folder
```

- `source/config.py`: site name, credit line, parts and topic order.
- `source/content/en/<topic>.html`: one file per topic (JSON header, then `<section data-title="…">` blocks).
- `source/content/en/_*.html`: shared pages. `_practice.html` collects every worked problem from the topic pages automatically.
- `source/data/en/slides.json`: the lecture slides, each mapped to a page and section (the build fails if a section name is wrong). The slide images are in `source/assets/slides/`. Delete `slides.json` to build without the rail.
- `source/data/en/glossary.json` and `cards.json`: glossary entries (auto-linked on first use per page) and flashcards.
- `source/assets/`: stylesheet, script, icons and the link-preview image.

## Reusing this for another course

This folder started as a copy of [software-metrics-guide](https://github.com/AhmadRob/software-metrics-guide). Copy `source/`, change `SITE` and `PARTS` in `config.py`, replace the content and data files, and rebuild. The `SITE` block holds everything course-specific (name, URL, credit, social image text). Set `book_file` and `sheet_file` to PDF names to show download links.
