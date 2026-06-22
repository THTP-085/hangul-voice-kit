# API reference

## Models

- `TranscriptSegment(start, end, text, speaker=None, confidence=None)`
- `TranscriptDocument(segments, language="ko")`
- `Caption(index, start, end, text)`
- `ManifestRecord(id, audio, text, duration, language="ko", speaker=None)`

## Main helpers

- `normalize_text(text)`
- `captions_from_segments(segments)`
- `render_srt(captions)` / `render_vtt(captions)`
- `character_error_rate(reference, hypothesis)`
- `word_error_rate(reference, hypothesis)`
- `parse_glossary_csv(text)`
- `load_jsonl_manifest(path)`
- `build_packet(media_id, segments, frames=None, metadata=None)`

## Stability

The dataclass fields are intentionally simple and JSON-friendly. New optional fields may be added as use cases settle.
