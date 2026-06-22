"""Shared data models for transcripts, captions, manifests, and evidence packets."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class TranscriptSegment:
    """A single ASR transcript span."""

    start: float
    end: float
    text: str
    speaker: str | None = None
    confidence: float | None = None

    def __post_init__(self) -> None:
        if self.start < 0:
            raise ValueError("segment start must be non-negative")
        if self.end < self.start:
            raise ValueError("segment end must be greater than or equal to start")
        if self.confidence is not None and not 0 <= self.confidence <= 1:
            raise ValueError("confidence must be between 0 and 1")

    @property
    def duration(self) -> float:
        return self.end - self.start

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {"start": self.start, "end": self.end, "text": self.text}
        if self.speaker is not None:
            data["speaker"] = self.speaker
        if self.confidence is not None:
            data["confidence"] = self.confidence
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TranscriptSegment:
        return cls(
            start=float(data["start"]),
            end=float(data["end"]),
            text=str(data.get("text", "")),
            speaker=data.get("speaker"),
            confidence=data.get("confidence"),
        )


@dataclass(frozen=True)
class TranscriptDocument:
    """A transcript and optional language metadata."""

    segments: tuple[TranscriptSegment, ...] = field(default_factory=tuple)
    language: str = "ko"

    @property
    def duration(self) -> float:
        return max((segment.end for segment in self.segments), default=0.0)

    @property
    def text(self) -> str:
        return " ".join(segment.text for segment in self.segments if segment.text).strip()

    def to_dict(self) -> dict[str, Any]:
        return {"language": self.language, "segments": [s.to_dict() for s in self.segments]}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TranscriptDocument:
        return cls(
            language=str(data.get("language", "ko")),
            segments=tuple(TranscriptSegment.from_dict(item) for item in data.get("segments", [])),
        )


@dataclass(frozen=True)
class Caption:
    """A subtitle cue."""

    index: int
    start: float
    end: float
    text: str


@dataclass(frozen=True)
class ManifestRecord:
    """One row in a speech manifest."""

    id: str
    audio: str
    text: str
    duration: float
    language: str = "ko"
    speaker: str | None = None
