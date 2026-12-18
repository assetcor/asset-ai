"""Jeu de référence bilingue (fixtures). Pas un corpus de production (V-LB-10)."""

from __future__ import annotations

THEMES = frozenset({"macro", "secteur", "entreprise"})
CORPUS_SIZE = 30
QUESTION_COUNT = 30

# Jetons ASCII uniques (extracteur PDF latin-1 ; FTS exige 4 caractères).
# Thèmes = axes de la section 3.4, pas les thèmes du premier rapport (V-LB-11).
TOPICS = (
    ("macro", "tauxdirecteursfx", "policyratesfx"),
    ("macro", "inflationciblefx", "inflationtargetfx"),
    ("macro", "deficitpublicfx", "fiscaldeficitfx"),
    ("macro", "croissancereelfx", "realgrowthfx"),
    ("macro", "chomagefixturefx", "unemploymentfx"),
    ("secteur", "energieprixfx", "energypricesfx"),
    ("secteur", "logementcreditfx", "housingcreditfx"),
    ("secteur", "automobilefx", "autosectionfx"),
    ("secteur", "banquescreditfx", "banklendingfx"),
    ("secteur", "matieresfx", "commodityfx"),
    ("entreprise", "capexfixturefx", "capexenglishfx"),
    ("entreprise", "levierdettefx", "leveragefixfx"),
    ("entreprise", "dividendefx", "dividendengfx"),
    ("entreprise", "rachatactionsfx", "sharebuybackfx"),
    ("entreprise", "resultatexplfx", "earningstestfx"),
)


def corpus() -> dict:
    documents = []
    questions = []
    for index, (theme, token_fr, token_en) in enumerate(TOPICS, start=1):
        key_fr = f"d-{index:02d}-fr"
        key_en = f"d-{index:02d}-en"
        documents.append(_document(key_fr, "fr", theme, token_fr, index))
        documents.append(_document(key_en, "en", theme, token_en, index))
        questions.append(_question(f"q-{index:02d}-fr", "fr", theme, token_fr, key_fr))
        questions.append(_question(f"q-{index:02d}-en", "en", theme, token_en, key_en))
    return {"documents": documents, "questions": questions}


def _document(key: str, language: str, theme: str, token: str, index: int) -> dict:
    year = 2018 + ((index - 1) % 8)
    return {
        "key": key,
        "title": f"Fixture {key}",
        "language": language,
        "theme": theme,
        "body": f"1. Results\n{token}\n",
        "published_on": f"{year}-01-15",
        "token": token,
    }


def _question(question_id: str, language: str, theme: str, token: str, key: str) -> dict:
    return {
        "question_id": question_id,
        "language": language,
        "text": token,
        "expected_keys": [key],
        "theme": theme,
        "quote": token,
    }
