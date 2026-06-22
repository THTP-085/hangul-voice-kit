from hangul_voice_kit.io import read_transcript, write_transcript
from hangul_voice_kit.models import TranscriptDocument, TranscriptSegment


def test_read_write_transcript(tmp_path):
    path = tmp_path / "t.json"
    write_transcript(path, TranscriptDocument(segments=(TranscriptSegment(0, 1, "안녕"),)))
    assert read_transcript(path).text == "안녕"
