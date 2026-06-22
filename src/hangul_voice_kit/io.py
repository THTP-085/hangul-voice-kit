"""JSON transcript IO helpers."""

from __future__ import annotations

import json
from pathlib import Path

from .models import TranscriptDocument


def read_transcript(path: str | Path) -> TranscriptDocument:
    return TranscriptDocument.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def write_transcript(path: str | Path, document: TranscriptDocument) -> None:
    payload = json.dumps(document.to_dict(), ensure_ascii=False, indent=2)
    Path(path).write_text(payload + "\n", encoding="utf-8")
