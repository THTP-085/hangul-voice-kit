import json

from hangul_voice_kit.cli import main


def test_cli_metrics(capsys):
    assert main(["metrics", "가나", "가"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["cer"] == 0.5


def test_cli_normalize(capsys):
    assert main(["normalize", "안녕 ?"]) == 0
    assert "안녕？" in capsys.readouterr().out


def test_cli_normalize_output_file(tmp_path):
    out = tmp_path / "out.txt"
    assert main(["normalize", "안녕 ?", "--output", str(out)]) == 0
    assert out.read_text(encoding="utf-8").strip() == "안녕？"


def test_cli_segment_file(tmp_path, capsys):
    path = tmp_path / "t.json"
    path.write_text(
        '{"language":"ko","segments":[{"start":0,"end":1,"text":"안녕"}]}',
        encoding="utf-8",
    )
    assert main(["segment", str(path)]) == 0
    assert "00:00:00,000" in capsys.readouterr().out
