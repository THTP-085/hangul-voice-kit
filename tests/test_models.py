import pytest

from hangul_voice_kit.models import TranscriptDocument, TranscriptSegment


def test_segment_duration():
    assert TranscriptSegment(1, 3, "안녕").duration == 2


def test_invalid_segment_range():
    with pytest.raises(ValueError):
        TranscriptSegment(3, 1, "bad")


def test_invalid_confidence():
    with pytest.raises(ValueError):
        TranscriptSegment(0, 1, "x", confidence=2)


def test_document_text():
    doc = TranscriptDocument(
        segments=(
            TranscriptSegment(0, 1, "안녕"),
            TranscriptSegment(1, 2, "세계"),
        )
    )
    assert doc.text == "안녕 세계"
