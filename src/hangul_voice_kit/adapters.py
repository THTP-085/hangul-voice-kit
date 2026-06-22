"""Adapters for common ASR output shapes."""

from __future__ import annotations

from typing import Any

from .models import TranscriptDocument, TranscriptSegment


def from_whisper_segments(
    segments: list[dict[str, Any]], *, language: str = "ko"
) -> TranscriptDocument:
    return TranscriptDocument(
        language=language,
        segments=tuple(
            TranscriptSegment(
                start=float(item["start"]),
                end=float(item["end"]),
                text=str(item.get("text", "")),
                confidence=item.get("confidence"),
            )
            for item in segments
        ),
    )


def from_generic_asr(data: dict[str, Any]) -> TranscriptDocument:
    if "segments" in data:
        return from_whisper_segments(data["segments"], language=str(data.get("language", "ko")))
    segment = TranscriptSegment(
        0.0,
        float(data.get("duration", 0.0)),
        str(data.get("text", "")),
    )
    return TranscriptDocument(language=str(data.get("language", "ko")), segments=(segment,))
