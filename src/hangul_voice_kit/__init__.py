"""Utilities for Korean speech transcripts."""

from __future__ import annotations

from .adapters import from_generic_asr, from_whisper_segments
from .evidence_packet import EvidencePacket, FrameEvidence, build_packet
from .glossary import GlossaryEntry, consistency_score, glossary_hits, parse_glossary_csv
from .manifest import load_jsonl_manifest, summarize_manifest, validate_manifest
from .metrics import alignment, character_error_rate, word_error_rate
from .models import Caption, ManifestRecord, TranscriptDocument, TranscriptSegment
from .normalization import normalize_document, normalize_segment, normalize_text
from .pipeline import clean_transcript, glossary_report, make_subtitles, manifest_report
from .segmentation import captions_from_segments, render_srt, render_vtt, split_phrases

__version__ = "0.1.0"

__all__ = [
    "Caption",
    "EvidencePacket",
    "FrameEvidence",
    "GlossaryEntry",
    "ManifestRecord",
    "TranscriptDocument",
    "TranscriptSegment",
    "alignment",
    "build_packet",
    "captions_from_segments",
    "character_error_rate",
    "clean_transcript",
    "consistency_score",
    "from_generic_asr",
    "from_whisper_segments",
    "glossary_hits",
    "glossary_report",
    "load_jsonl_manifest",
    "make_subtitles",
    "manifest_report",
    "normalize_document",
    "normalize_segment",
    "normalize_text",
    "parse_glossary_csv",
    "render_srt",
    "render_vtt",
    "split_phrases",
    "summarize_manifest",
    "validate_manifest",
    "word_error_rate",
]
