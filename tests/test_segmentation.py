from hangul_voice_kit.models import TranscriptSegment
from hangul_voice_kit.segmentation import (
    captions_from_segments,
    render_srt,
    render_vtt,
    split_phrases,
    wrap_caption_text,
)


def test_split_phrases():
    assert split_phrases("안녕하세요. 반갑습니다") == ["안녕하세요.", "반갑습니다"]


def test_long_phrase_splits_by_words():
    assert len(split_phrases("하나 둘 셋 넷 다섯 여섯", max_chars=5)) > 1


def test_captions_and_srt():
    caps = captions_from_segments([TranscriptSegment(0, 2, "안녕하세요. 반갑습니다")])
    assert len(caps) == 2
    assert "00:00:00,000 -->" in render_srt(caps)


def test_vtt_header():
    assert render_vtt([]).startswith("WEBVTT")


def test_wrap_caption_text():
    assert "\n" in wrap_caption_text("하나 둘 셋 넷 다섯", line_chars=6)
