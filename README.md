# hangul-voice-kit

`hangul-voice-kit` is a small Python toolkit for Korean speech transcript workflows. It does not run a speech model itself; instead it cleans and evaluates ASR output from tools such as Whisper, faster-whisper, or internal recognizers.

## Features

- Korean-friendly transcript normalization
- Subtitle cue segmentation with SRT and WebVTT renderers
- Character and word error rates, including optional Hangul jamo decomposition
- CSV glossary checks for translation consistency
- JSONL speech manifest validation and summaries
- Multimodal evidence packets linking transcript spans to frame references

## Quickstart

```bash
python -m pip install hangul-voice-kit
hangul-voice-kit normalize " 안녕하세요 ?  반갑습니다 !"
```

```python
from hangul_voice_kit import TranscriptDocument, TranscriptSegment, make_subtitles

doc = TranscriptDocument(segments=(TranscriptSegment(0, 2, "안녕하세요. 반갑습니다"),))
print(make_subtitles(doc))
```

## Why this exists

Korean speech applications often need the same small chores around model outputs: punctuation cleanup, caption splitting, term checks, and evaluation reports. Keeping these pieces model-agnostic makes them easy to test and easy to drop into larger multimodal systems.

## Status

The current release is `0.1.0`. APIs are small but may still change while caption heuristics and reporting formats settle.

## No model downloads

The package never downloads models or sends audio anywhere. It operates on text and JSON artifacts produced by other tools.
