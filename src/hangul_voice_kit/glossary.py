"""Glossary parsing and consistency checks."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from io import StringIO


@dataclass(frozen=True)
class GlossaryEntry:
    source: str
    target: str
    note: str = ""


def parse_glossary_csv(text: str) -> list[GlossaryEntry]:
    reader = csv.DictReader(StringIO(text))
    required = {"source", "target"}
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        raise ValueError("glossary csv must include source and target columns")
    entries: list[GlossaryEntry] = []
    for row in reader:
        source = (row.get("source") or "").strip()
        target = (row.get("target") or "").strip()
        if not source or not target:
            continue
        entries.append(GlossaryEntry(source=source, target=target, note=(row.get("note") or "").strip()))
    return entries


def glossary_hits(text: str, entries: list[GlossaryEntry]) -> list[GlossaryEntry]:
    return [entry for entry in entries if entry.source in text or entry.target in text]


def consistency_score(source_text: str, translated_text: str, entries: list[GlossaryEntry]) -> dict[str, object]:
    relevant = [entry for entry in entries if entry.source in source_text]
    matched = [entry for entry in relevant if entry.target in translated_text]
    missing = [entry for entry in relevant if entry.target not in translated_text]
    score = 1.0 if not relevant else len(matched) / len(relevant)
    return {"score": score, "matched": matched, "missing": missing}

# TODO: consider case-folding rules for mixed English terms.
