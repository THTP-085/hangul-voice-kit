"""Korean transcript normalization helpers."""

from __future__ import annotations

import re

from .models import TranscriptDocument, TranscriptSegment

_ASCII_TO_KO = str.maketrans({",": "，", "?": "？", "!": "！"})
_SPACE_RE = re.compile(r"\s+")
_SPACE_BEFORE_PUNCT = re.compile(r"\s+([,.!?，。！？])")
_SPACE_AFTER_OPEN = re.compile(r"([([{])\s+")


def collapse_whitespace(text: str) -> str:
    """Normalize repeated whitespace while preserving word boundaries."""
    return _SPACE_RE.sub(" ", text).strip()


def normalize_punctuation(text: str, *, korean_marks: bool = True) -> str:
    """Clean common ASR punctuation spacing artifacts."""
    text = collapse_whitespace(text)
    text = _SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = _SPACE_AFTER_OPEN.sub(r"\1", text)
    if korean_marks:
        text = text.translate(_ASCII_TO_KO)
    return text


def normalize_text(text: str, *, korean_marks: bool = True) -> str:
    """Normalize a transcript line without changing its meaning."""
    return normalize_punctuation(text, korean_marks=korean_marks)


def normalize_segment(segment: TranscriptSegment) -> TranscriptSegment:
    """Return a segment with cleaned text and the same timestamps."""
    return TranscriptSegment(
        start=segment.start,
        end=segment.end,
        text=normalize_text(segment.text),
        speaker=segment.speaker,
        confidence=segment.confidence,
    )


def normalize_document(document: TranscriptDocument) -> TranscriptDocument:
    """Normalize all segment text in a transcript document."""
    return TranscriptDocument(
        language=document.language,
        segments=tuple(normalize_segment(segment) for segment in document.segments),
    )
