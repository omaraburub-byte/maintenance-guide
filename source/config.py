"""Site configuration. To make a guide for another course, copy this folder,
change SITE and PARTS, and write new topic files in content/<lang>/."""

SITE = {
    "brand": "Maintenance<em>.</em>guide",
    "brand_text": "Maintenance.guide",
    "tagline": "software maintenance, simply",
    "title": "Software Maintenance & Re-engineering: a study guide",
    "site_url": "https://omaraburub-byte.github.io/maintenance-guide/",
    "og_alt": "Maintenance.guide: Software maintenance, simply. A free study guide for Software Maintenance & Re-engineering at ASU.",
    "blurb": ("A free study guide to software maintenance and re-engineering with one page per topic: impact analysis, "
              "control flow graphs, program slicing, regression testing, refactoring, maintenance cost and legacy systems, "
              "with worked examples, common mistakes, practice and a glossary. Minimal off-white design, like a modern textbook."),
    "glossary_desc": "Every software maintenance term and abbreviation explained in plain words.",
    "book_file": None,                      # set to a PDF name to publish a book (see book.py in the metrics guide)
    "sheet_file": None,                     # set to a PDF name to publish a cheat sheet
    "author": "Ahmed Abu Alrob",
    "course": "1302485 Software Maintenance & Re-engineering",
    "instructor": "Dr. Suhair Alhaj Hassan",
    "university": "Applied Science Private University (ASU), Amman",
    "year": "2026",
}

# Languages: add "ar" here (and content/ar/, data/ar/) to publish an Arabic edition under /ar/.
LANGS = {
    "en": {"dir": "ltr", "prefix": "", "name": "English"},
}

STRINGS = {
    "en": {
        "search": "Search topics and terms…",
        "searchLabel": "Search the guide",
        "theme": "Switch light or dark",
        "menu": "Open topics",
        "home": "Home", "glossary": "Glossary", "formulas": "Formulas", "practice": "Practice",
        "flashcards": "Flashcards", "book": "Book (PDF)", "sheet": "Cheat sheet (PDF)", "about": "About",
        "part": "Part", "prev": "Previous", "next": "Next",
        "quick": "Quick revision", "full": "Full guide", "depth": "Reading depth",
        "read": "min read", "difficulty": "difficulty", "onPage": "On this page",
        "credit": "Based on the course <b>{course}</b> taught by <b>{instructor}</b> at {university}. Prepared by {author}.",
        "free": "A free guide to software maintenance",
        "more": "More", "right": "Correct.", "wrong": "Not quite.",
        "noHits": "No match for “%s”.",
        "k_topic": "TOPIC", "k_section": "SECTION", "k_term": "TERM", "k_page": "PAGE",
        "showAll": "Show all answers", "hideAll": "Hide all answers",
    },
}

PARTS = [
    ("1", "Maintenance fundamentals", "What maintenance is, why it is hard and costly, and the process that keeps it under control.", "M", [
        ("maintenance-basics", "What maintenance is"),
        ("maintenance-problems", "Why maintenance is hard and costly"),
        ("lehmans-laws", "Lehman's laws"),
        ("maintenance-process", "The seven-step process"),
    ]),
    ("2", "Impact analysis", "Before you change anything: what will the change touch, and how good was your guess?", "ΔS", [
        ("impact-analysis", "Impact analysis and its sets"),
        ("impact-metrics", "Impact analysis metrics"),
        ("traceability-graph", "Traceability and distance"),
        ("call-graph-impact", "Call graphs and execution traces"),
    ]),
    ("3", "Program static analysis", "Draw the program as a graph, then count its independent paths.", "V(G)", [
        ("graphs-and-cfg", "Graphs and control flow graphs"),
        ("cyclomatic-paths", "Cyclomatic complexity and paths"),
    ]),
    ("4", "Program slicing", "Cut a program down to only the statements that matter for one variable at one place.", "S", [
        ("slicing-basics", "What slicing is"),
        ("static-slicing", "Static slicing and the PDG"),
        ("dynamic-slicing", "Dynamic slicing"),
    ]),
    ("5", "Regression testing", "Re-run the right tests after a change, without re-running all of them.", "T′", [
        ("regression-basics", "Regression testing and test selection"),
        ("select-tests", "The SelectTests method"),
    ]),
    ("6", "Code refactoring", "Improve the structure of code without changing what it does.", "R", [
        ("refactoring-basics", "Refactoring and code smells"),
        ("refactoring-catalogue", "Types of refactoring"),
    ]),
    ("7", "Cost, legacy systems and re-engineering", "What maintenance costs, what to do with an old system, and how to rebuild it.", "$", [
        ("maintenance-cost", "Maintenance cost: COCOMO II and SMI"),
        ("legacy-systems", "Legacy systems"),
        ("reengineering", "Re-engineering"),
    ]),
]

PAGES = [  # shared pages: (slug, title key)
    ("index", "home"), ("glossary", "glossary"), ("formulas", "formulas"),
    ("practice", "practice"), ("flashcards", "flashcards"), ("about", "about"),
]
