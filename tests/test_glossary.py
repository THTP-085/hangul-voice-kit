import pytest

from hangul_voice_kit.glossary import consistency_score, glossary_hits, parse_glossary_csv


def test_parse_glossary_csv():
    entries = parse_glossary_csv("source,target,note\n암바,armbar,grappling\n")
    assert entries[0].target == "armbar"


def test_invalid_csv():
    with pytest.raises(ValueError):
        parse_glossary_csv("a,b\n1,2\n")


def test_hits_and_consistency():
    entries = parse_glossary_csv("source,target\n암바,armbar\n")
    assert glossary_hits("암바를 시도", entries)
    report = consistency_score("암바", "armbar", entries)
    assert report["score"] == 1.0


def test_blank_glossary_rows_are_skipped():
    assert parse_glossary_csv("source,target\n,\n용어,term\n")[0].source == "용어"
