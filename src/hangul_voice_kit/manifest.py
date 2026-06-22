"""Speech manifest loading and validation."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from .models import ManifestRecord


def load_jsonl_manifest(path: str | Path) -> list[ManifestRecord]:
    records: list[ManifestRecord] = []
    for line_no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            data = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid json on line {line_no}: {exc.msg}") from exc
        records.append(record_from_dict(data, line_no=line_no))
    return records


def record_from_dict(data: dict[str, Any], *, line_no: int | None = None) -> ManifestRecord:
    missing = {"id", "audio", "text", "duration"} - data.keys()
    if missing:
        where = f" on line {line_no}" if line_no else ""
        raise ValueError(f"missing required field(s){where}: {', '.join(sorted(missing))}")
    duration = float(data["duration"])
    if duration < 0:
        raise ValueError("duration must be non-negative")
    return ManifestRecord(
        id=str(data["id"]),
        audio=str(data["audio"]),
        text=str(data["text"]),
        duration=duration,
        language=str(data.get("language", "ko")),
        speaker=data.get("speaker"),
    )


def validate_manifest(records: Iterable[ManifestRecord]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for record in records:
        if record.id in seen:
            errors.append(f"duplicate id: {record.id}")
        seen.add(record.id)
        if not record.text.strip():
            errors.append(f"empty text: {record.id}")
        if record.duration <= 0:
            errors.append(f"non-positive duration: {record.id}")
    return errors


def summarize_manifest(records: Iterable[ManifestRecord]) -> dict[str, object]:
    records = list(records)
    languages = Counter(record.language for record in records)
    speakers = Counter(record.speaker or "unknown" for record in records)
    return {
        "count": len(records),
        "duration": sum(record.duration for record in records),
        "languages": dict(languages),
        "speakers": dict(speakers),
    }
