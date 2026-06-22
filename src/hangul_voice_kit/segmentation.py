"""Subtitle segmentation and formatting utilities."""

from __future__ import annotations

import re
from collections.abc import Iterable

from .models import Caption, TranscriptSegment

_BOUNDARY_RE = re.compile(r"(?<=[.!?。！？])\s+|(?<=요)\s+(?=[가-힣A-Za-z0-9])")


def split_phrases(text: str, *, max_chars: int = 42) -> list[str]:
    """Split Korean text into readable phrase-sized chunks."""
    text = " ".join(text.split())
    if not text:
        return []
    pieces: list[str] = []
    for part in _BOUNDARY_RE.split(text):
        if len(part) <= max_chars:
            pieces.append(part)
            continue
        current = ""
        for word in part.split():
            candidate = f"{current} {word}".strip()
            if current and len(candidate) > max_chars:
                pieces.append(current)
                current = word
            else:
                current = candidate
        if current:
            pieces.append(current)
    return [piece.strip() for piece in pieces if piece.strip()]


def wrap_caption_text(text: str, *, line_chars: int = 24) -> str:
    """Wrap a cue into at most two compact lines when possible."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if current and len(candidate) > line_chars:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    if len(lines) <= 2:
        return "\n".join(lines)
    return "\n".join([" ".join(lines[:-1]), lines[-1]])


def captions_from_segments(
    segments: Iterable[TranscriptSegment], *, max_chars: int = 42, line_chars: int = 24
) -> list[Caption]:
    """Create caption cues from transcript segments."""
    captions: list[Caption] = []
    for segment in segments:
        phrases = split_phrases(segment.text, max_chars=max_chars) or [segment.text.strip()]
        if not phrases or segment.duration == 0:
            continue
        step = segment.duration / len(phrases)
        for offset, phrase in enumerate(phrases):
            start = segment.start + step * offset
            end = segment.start + step * (offset + 1)
            captions.append(
                Caption(
                    len(captions) + 1,
                    start,
                    end,
                    wrap_caption_text(phrase, line_chars=line_chars),
                )
            )
    return captions


def _format_ts(seconds: float, *, comma: bool) -> str:
    millis = round(seconds * 1000)
    hours, rem = divmod(millis, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    sep = "," if comma else "."
    return f"{hours:02}:{minutes:02}:{secs:02}{sep}{ms:03}"


def render_srt(captions: Iterable[Caption]) -> str:
    """Render captions as SRT."""
    blocks = []
    for caption in captions:
        start = _format_ts(caption.start, comma=True)
        end = _format_ts(caption.end, comma=True)
        blocks.append(f"{caption.index}\n{start} --> {end}\n{caption.text}")
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def render_vtt(captions: Iterable[Caption]) -> str:
    """Render captions as WebVTT."""
    blocks = ["WEBVTT"]
    for caption in captions:
        start = _format_ts(caption.start, comma=False)
        end = _format_ts(caption.end, comma=False)
        blocks.append(f"{start} --> {end}\n{caption.text}")
    return "\n\n".join(blocks) + "\n"
