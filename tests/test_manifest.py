import pytest

from hangul_voice_kit.manifest import load_jsonl_manifest, summarize_manifest, validate_manifest
from hangul_voice_kit.models import ManifestRecord


def test_load_and_summarize_manifest(tmp_path):
    path = tmp_path / "m.jsonl"
    path.write_text(
        '{"id":"a","audio":"a.wav","text":"안녕","duration":1.5}\n',
        encoding="utf-8",
    )
    records = load_jsonl_manifest(path)
    assert summarize_manifest(records)["duration"] == 1.5


def test_manifest_json_error(tmp_path):
    path = tmp_path / "m.jsonl"
    path.write_text("{bad}\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_jsonl_manifest(path)


def test_duplicate_ids():
    errors = validate_manifest(
        [
            ManifestRecord("a", "a.wav", "x", 1),
            ManifestRecord("a", "b.wav", "y", 1),
        ]
    )
    assert "duplicate id: a" in errors


def test_manifest_validation_empty_text():
    assert validate_manifest([ManifestRecord("a", "a.wav", "", 1)])
