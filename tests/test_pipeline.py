from hangul_voice_kit.models import ManifestRecord, TranscriptDocument, TranscriptSegment
from hangul_voice_kit.pipeline import clean_transcript, make_subtitles, manifest_report


def test_clean_transcript():
    doc = TranscriptDocument(segments=(TranscriptSegment(0, 1, "안녕 ?"),))
    assert clean_transcript(doc).segments[0].text == "안녕？"


def test_make_subtitles():
    doc = TranscriptDocument(segments=(TranscriptSegment(0, 1, "안녕"),))
    assert "안녕" in make_subtitles(doc)


def test_make_vtt():
    doc = TranscriptDocument(segments=(TranscriptSegment(0, 1, "안녕"),))
    assert make_subtitles(doc, fmt="vtt").startswith("WEBVTT")


def test_manifest_report():
    report = manifest_report([ManifestRecord("a", "a.wav", "안녕", 1)])
    assert report["summary"]["count"] == 1
