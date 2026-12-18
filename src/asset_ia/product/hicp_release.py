"""Communiqué Eurostat. La phrase de rupture est lue, pas appliquée."""

from __future__ import annotations

import re
from datetime import date

from asset_ia.errors import INPUT_INVALID, INSUFFICIENT_DATA, AssetError

_PUBLISHED = re.compile(
    r"property=['\"]article:published_time['\"] content=['\"](\d{4}-\d{2}-\d{2})T"
)
_TITLE = re.compile(r"property=['\"]og:title['\"] content=['\"]([^'\"]+)['\"]")
_LANG = re.compile(r"<html[^>]*\blang=['\"]([A-Za-z-]+)['\"]")
_URL = re.compile(
    r"rel=['\"]canonical['\"][^>]*href=['\"](https://[^'\"]+)['\"]"
    r"|href=['\"](https://[^'\"]+)['\"][^>]*rel=['\"]canonical['\"]"
)
_TAG = re.compile(r"<[^>]+>")

SECTION = "Pre-announcement: upcoming changes to the HICP"
EFFECTED_SECTION = "Announcement: changes to the HICP"
EFFECTED_SENTENCE = (
    "As of 4 February 2026, several methodological changes have taken effect in the HICP. "
    "The index is compiled according to the new European Classification of Individual "
    "Consumption According to Purpose version 2 , aligned with the UN COICOP 2018 classification. "
    "Games of chance are included in the HICP as part of Recreation services under the "
    "division of Recreation, sport and culture. The index reference period is also updated "
    "to 2025=100."
)
SENTENCE = (
    "As of 4 February 2026, several methodological changes will take effect in the HICP. "
    "The index will be compiled according to the new European Classification of Individual "
    "Consumption According to Purpose version 2 , aligned with the UN COICOP 2018 classification. "
    "Games of chance will be included in the HICP as part of Recreation services under the "
    "division of Recreation, sport and culture. The index reference period will also be updated "
    "to 2025=100."
)


def published_on(html: str) -> date:
    found = _PUBLISHED.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "article:published_time absent")
    return date.fromisoformat(found.group(1))


def register_classification_release(library, html: str) -> dict:
    return _register(library, html, SENTENCE, SECTION, "annonce de classification absente du communiqué")


EXCLUDING_ENERGY_LABEL = "All-items excluding: energy"
EXCLUDING_ENERGY_SECTION = "Euro area inflation rate (%), selected aggregates"


COMPOSITION_SENTENCE = (
    "The aggregate data series published in this Euro indicator release refer to the "
    "evolving composition of the euro area and the European Union. Thus, Euro indicator "
    "data for months up to December 2025 represent EA20 series, while Euro indicator data "
    "for January 2026 onwards represent EA21 series. Changes in the composition of the "
    "euro area are incorporated using a chain index formula."
)
COMPOSITION_SECTION = "Geographical information"
EA21_SENTENCE = "From 1 January 2026, the euro area also includes Bulgaria (EA21)"


def register_composition_note(library, html: str) -> dict:
    folded = " ".join(_TAG.sub(" ", html or "").split())
    if EA21_SENTENCE not in folded:
        raise AssetError(INSUFFICIENT_DATA, "définition EA21 absente du communiqué")
    stored = _register(
        library,
        html,
        COMPOSITION_SENTENCE,
        COMPOSITION_SECTION,
        "composition EA20/EA21 absente du communiqué",
    )
    if "%" in stored["passage"]["text"]:
        raise AssetError(INPUT_INVALID, "un taux a été copié avec la composition")
    stored["series_unchanged"] = True
    return stored


REVISION_SENTENCE = (
    "Germany revised their data for ‘Natural gas through networks’ for September 2026."
)
REVISION_SECTION = "Revisions and timetable"


def register_energy_revision_note(library, html: str) -> dict:
    stored = _register(
        library,
        html,
        REVISION_SENTENCE,
        REVISION_SECTION,
        "annonce de révision absente du communiqué",
    )
    if "%" in stored["passage"]["text"]:
        raise AssetError(INPUT_INVALID, "un taux a été copié avec la révision")
    if "1.71" in stored["passage"]["text"] or "1.72" in stored["passage"]["text"]:
        raise AssetError(INPUT_INVALID, "une contribution a été copiée avec la révision")
    if "October 2026" in stored["passage"]["text"]:
        raise AssetError(INPUT_INVALID, "octobre 2026 a été copié avec la révision")
    stored["october_2026"] = "exclu"
    stored["series_unchanged"] = True
    return stored


ADDITIVITY_SENTENCE = (
    "A contribution shows how much of the annual inflation rate comes from a particular "
    "component of the HICP. The contributions are calculated according to a method which "
    "ensures their additivity (allowing for rounding)."
)
ADDITIVITY_SECTION = "Methods and definitions"


def register_additivity_note(library, html: str) -> dict:
    stored = _register(
        library,
        html,
        ADDITIVITY_SENTENCE,
        ADDITIVITY_SECTION,
        "définition d'additivité absente du communiqué",
    )
    if "%" in stored["passage"]["text"] or any(
        character.isdigit() for character in stored["passage"]["text"]
    ):
        raise AssetError(INPUT_INVALID, "un taux a été copié avec l'additivité")
    stored["series_unchanged"] = True
    return stored


FLASH_SCHEDULE_SENTENCE = (
    "The next flash estimate of euro area inflation with data for October 2026 "
    "is scheduled for 4 November 2026 ."
)
FLASH_SCHEDULE_SECTION = "Revisions and timetable"


def register_october_flash_schedule(library, html: str) -> dict:
    stored = _register(
        library,
        html,
        FLASH_SCHEDULE_SENTENCE,
        FLASH_SCHEDULE_SECTION,
        "annonce de l'estimation rapide d'octobre absente",
    )
    if "%" in stored["passage"]["text"]:
        raise AssetError(INPUT_INVALID, "un taux a été copié avec l'annonce")
    stored["october_2026"] = "exclu"
    stored["series_unchanged"] = True
    return stored


def register_excluding_energy_label(library, html: str) -> dict:
    if any(character.isdigit() for character in EXCLUDING_ENERGY_LABEL):
        raise AssetError(INPUT_INVALID, "le libellé ne doit pas porter un taux")
    stored = _register(
        library,
        html,
        EXCLUDING_ENERGY_LABEL,
        EXCLUDING_ENERGY_SECTION,
        "libellé hors énergie absent du communiqué",
    )
    if any(character.isdigit() for character in stored["passage"]["text"]):
        raise AssetError(INPUT_INVALID, "un taux du tableau a été copié")
    stored["october_2026"] = "exclu"
    return stored


def register_effected_release(library, html: str) -> dict:
    return _register(
        library,
        html,
        EFFECTED_SENTENCE,
        EFFECTED_SECTION,
        "annonce de base absente du communiqué",
    )


def register_release_excerpts(library, html: str, excerpts, also_required=()) -> dict:
    """Un document, plusieurs extraits. Aucun extrait ne porte un taux."""
    if not excerpts:
        raise AssetError(INPUT_INVALID, "aucun extrait")
    folded = " ".join(_TAG.sub(" ", html or "").split())
    if "Euro indicators" not in folded:
        raise AssetError(INSUFFICIENT_DATA, "page euro-indicateur illisible")
    for required in also_required:
        if required not in folded:
            raise AssetError(INSUFFICIENT_DATA, "phrase exigée absente du communiqué")
    for text, section in excerpts:
        if text not in folded or section not in folded:
            raise AssetError(INSUFFICIENT_DATA, "extrait absent du communiqué")
        if "%" in text:
            raise AssetError(INPUT_INVALID, "un taux a été copié dans un extrait")
    day = published_on(html)
    stored = library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title=_required(_TITLE, html, "og:title absent"),
        language=_required(_LANG, html, "langue de la page absente"),
        published_on=day,
        version_published_on=day,
        license_class="libre",
        doc_type="statistique",
        external_ids={"url": _url(html)},
    )
    passages = []
    for position, (text, section) in enumerate(excerpts, start=1):
        passages.append(
            library.add_passage(
                stored["current_version_id"],
                actor="source_adapter",
                text=text,
                section_path=section,
                position=position,
                is_excerpt=True,
            )
        )
    return {"document": stored, "passages": passages, "series_unchanged": True}


def _register(library, html: str, sentence: str, section: str, missing: str) -> dict:
    folded = " ".join(_TAG.sub(" ", html or "").split())
    if sentence not in folded or section not in folded or "Euro indicators" not in folded:
        raise AssetError(INSUFFICIENT_DATA, missing)
    day = published_on(html)
    stored = library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title=_required(_TITLE, html, "og:title absent"),
        language=_required(_LANG, html, "langue de la page absente"),
        published_on=day,
        version_published_on=day,
        license_class="libre",
        doc_type="statistique",
        external_ids={"url": _url(html)},
    )
    passage = library.add_passage(
        stored["current_version_id"],
        actor="source_adapter",
        text=sentence,
        section_path=section,
        position=1,
        is_excerpt=True,
    )
    return {"document": stored, "passage": passage, "series_unchanged": True}


def _url(html: str) -> str:
    found = _URL.search(html or "")
    if found is None:
        raise AssetError(INSUFFICIENT_DATA, "url canonique absente")
    return (found.group(1) or found.group(2)).strip()


def _required(pattern: re.Pattern, html: str, message: str) -> str:
    found = pattern.search(html or "")
    if found is None or not found.group(1).strip():
        raise AssetError(INSUFFICIENT_DATA, message)
    return found.group(1).strip()
