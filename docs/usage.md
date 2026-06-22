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

## Transcript JSON shape

A transcript file is a JSON object with a `language` string and a `segments` array. Each segment has `start`, `end`, and `text` fields.

## Glossary CSV

Glossaries use `source,target,note` columns. Empty rows are ignored.

## Manifest records

Manifest records require `id`, `audio`, `text`, and `duration`. Optional fields include `language` and `speaker`.
