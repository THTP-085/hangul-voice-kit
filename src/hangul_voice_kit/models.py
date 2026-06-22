"""Shared data models."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class TranscriptSegment:
    """A single ASR transcript span."""

    start: float
    end: float
    text: str
    speaker: str | None = None
    confidence: float | None = None


@dataclass(frozen=True)
class TranscriptDocument:
    """A transcript and optional language metadata."""

    segments: tuple[TranscriptSegment, ...] = field(default_factory=tuple)
    language: str = "ko"
