"""Command line interface."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .glossary import parse_glossary_csv
from .io import read_transcript
from .manifest import load_jsonl_manifest
from .metrics import character_error_rate, word_error_rate
from .normalization import normalize_text
from .pipeline import glossary_report, make_subtitles, manifest_report


def _cmd_normalize(args: argparse.Namespace) -> int:
    text = Path(args.input).read_text(encoding="utf-8") if args.input else args.text
    output = normalize_text(text or "")
    if args.output:
        Path(args.output).write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0


def _cmd_segment(args: argparse.Namespace) -> int:
    document = read_transcript(args.input)
    rendered = make_subtitles(document, fmt=args.format)
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


def _cmd_metrics(args: argparse.Namespace) -> int:
    result = {
        "cer": character_error_rate(args.reference, args.hypothesis),
        "wer": word_error_rate(args.reference, args.hypothesis),
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0


def _cmd_manifest(args: argparse.Namespace) -> int:
    report = manifest_report(load_jsonl_manifest(args.path))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def _cmd_glossary(args: argparse.Namespace) -> int:
    entries = parse_glossary_csv(Path(args.glossary).read_text(encoding="utf-8"))
    report = glossary_report(args.source, args.translated, entries)
    print(json.dumps(report, ensure_ascii=False, default=lambda obj: obj.__dict__))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="hangul-voice-kit")
    sub = parser.add_subparsers(dest="command", required=True)

    normalize = sub.add_parser("normalize")
    normalize.add_argument("text", nargs="?")
    normalize.add_argument("--input")
    normalize.add_argument("--output")
    normalize.set_defaults(func=_cmd_normalize)

    segment = sub.add_parser("segment")
    segment.add_argument("input")
    segment.add_argument("--format", choices=["srt", "vtt"], default="srt")
    segment.add_argument("--output")
    segment.set_defaults(func=_cmd_segment)

    metrics = sub.add_parser("metrics")
    metrics.add_argument("reference")
    metrics.add_argument("hypothesis")
    metrics.set_defaults(func=_cmd_metrics)

    manifest = sub.add_parser("manifest-check")
    manifest.add_argument("path")
    manifest.set_defaults(func=_cmd_manifest)

    glossary = sub.add_parser("glossary-check")
    glossary.add_argument("glossary")
    glossary.add_argument("source")
    glossary.add_argument("translated")
    glossary.set_defaults(func=_cmd_glossary)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
