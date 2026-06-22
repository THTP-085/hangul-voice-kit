from pathlib import Path

from hangul_voice_kit import consistency_score, parse_glossary_csv

entries = parse_glossary_csv(Path("examples/glossary.csv").read_text(encoding="utf-8"))
print(consistency_score("암바를 시도했다", "attempted an armbar", entries))
