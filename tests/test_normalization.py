from hangul_voice_kit.models import TranscriptDocument, TranscriptSegment
from hangul_voice_kit.normalization import normalize_document, normalize_text


def test_normalize_text_collapses_spaces_and_punctuation():
    assert normalize_text(" 안녕   하세요 ? ") == "안녕 하세요？"


def test_ascii_marks_can_be_preserved():
    assert normalize_text("뭐 ?", korean_marks=False) == "뭐?"


def test_normalize_document_keeps_timestamps():
    doc = TranscriptDocument(segments=(TranscriptSegment(1.0, 2.0, "테스트 !"),))
    clean = normalize_document(doc)
    assert clean.segments[0].start == 1.0
    assert clean.segments[0].text == "테스트！"
