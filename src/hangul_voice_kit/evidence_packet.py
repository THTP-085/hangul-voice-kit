"""Multimodal evidence packet serialization."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from typing import Any

from .models import TranscriptSegment


@dataclass(frozen=True)
class FrameEvidence:
    timestamp: float
    path: str
    label: str = "frame"

    def __post_init__(self) -> None:
        if self.timestamp < 0:
            raise ValueError("frame timestamp must be non-negative")


@dataclass(frozen=True)
class EvidencePacket:
    media_id: str
    segments: tuple[TranscriptSegment, ...]
    frames: tuple[FrameEvidence, ...] = field(default_factory=tuple)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "media_id": self.media_id,
            "segments": [segment.to_dict() for segment in self.segments],
            "frames": [asdict(frame) for frame in self.frames],
            "metadata": self.metadata,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)


def build_packet(
    media_id: str,
    segments: list[TranscriptSegment],
    frames: list[FrameEvidence] | None = None,
    metadata: dict[str, Any] | None = None,
) -> EvidencePacket:
    return EvidencePacket(
        media_id=media_id,
        segments=tuple(segments),
        frames=tuple(frames or []),
        metadata=metadata or {},
    )
