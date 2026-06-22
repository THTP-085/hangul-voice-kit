from hangul_voice_kit.adapters import from_generic_asr, from_whisper_segments


def test_from_whisper_segments():
    doc = from_whisper_segments([{"start": 0, "end": 1, "text": "안녕"}])
    assert doc.segments[0].end == 1


def test_from_generic_asr_text():
    doc = from_generic_asr({"text": "안녕", "duration": 2})
    assert doc.duration == 2


def test_adapter_string_timestamps():
    assert from_whisper_segments([{"start": "0", "end": "1", "text": "x"}]).duration == 1
