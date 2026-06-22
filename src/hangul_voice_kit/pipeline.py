"""High-level helpers that combine the small modules."""

from __future__ import annotations

from .glossary import GlossaryEntry, consistency_score
from .manifest import summarize_manifest, validate_manifest
from .models import ManifestRecord, TranscriptDocument
from .normalization import normalize_document
from .segmentation import captions_from_segments, render_srt, render_vtt


def clean_transcript(document: TranscriptDocument) -> TranscriptDocument:
    return normalize_document(document)


def make_subtitles(document: TranscriptDocument, *, fmt: str = "srt") -> str:
    captions = captions_from_segments(document.segments)
    if fmt == "srt":
        return render_srt(captions)
    if fmt == "vtt":
        return render_vtt(captions)
    raise ValueError("fmt must be 'srt' or 'vtt'")


def manifest_report(records: list[ManifestRecord]) -> dict[str, object]:
    return {"summary": summarize_manifest(records), "errors": validate_manifest(records)}


def glossary_report(
    source: str, translated: str, entries: list[GlossaryEntry]
) -> dict[str, object]:
    return consistency_score(source, translated, entries)
