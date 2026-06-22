# Usage

## Normalize text

```bash
hangul-voice-kit normalize " 안녕 ? "
```

## Render subtitles

Save a transcript JSON file with `language` and `segments`, then run:

```bash
hangul-voice-kit segment transcript.json --format srt --output captions.srt
```

## Check metrics

```bash
hangul-voice-kit metrics "안녕하세요" "안녕 하세요"
```

## Validate a manifest

```bash
hangul-voice-kit manifest-check data.jsonl
```
