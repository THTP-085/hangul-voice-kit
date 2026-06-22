from hangul_voice_kit.metrics import alignment, character_error_rate, word_error_rate


def test_character_error_rate():
    assert character_error_rate("가나다", "가다") == 1 / 3


def test_word_error_rate():
    assert word_error_rate("안녕 세계", "안녕") == 0.5


def test_empty_inputs():
    assert character_error_rate("", "") == 0.0
    assert character_error_rate("", "x") == 1.0
    assert word_error_rate("", "") == 0.0


def test_alignment_reports_replace():
    ops = alignment("가", "나")
    assert ops[0].kind == "replace"
