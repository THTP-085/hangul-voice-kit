"""Transcript quality metrics."""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass


@dataclass(frozen=True)
class EditOperation:
    """A Levenshtein edit operation."""

    kind: str
    reference: str
    hypothesis: str


def decompose_jamo(text: str) -> str:
    """Return compatibility decomposition useful for Hangul typo analysis."""
    return unicodedata.normalize("NFD", text)


def _align(reference: list[str], hypothesis: list[str]) -> tuple[int, list[EditOperation]]:
    rows, cols = len(reference) + 1, len(hypothesis) + 1
    dp = [[0] * cols for _ in range(rows)]
    back: list[list[str]] = [[""] * cols for _ in range(rows)]
    for i in range(1, rows):
        dp[i][0] = i
        back[i][0] = "delete"
    for j in range(1, cols):
        dp[0][j] = j
        back[0][j] = "insert"
    for i in range(1, rows):
        for j in range(1, cols):
            if reference[i - 1] == hypothesis[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
                back[i][j] = "equal"
            else:
                choices = [
                    (dp[i - 1][j] + 1, "delete"),
                    (dp[i][j - 1] + 1, "insert"),
                    (dp[i - 1][j - 1] + 1, "replace"),
                ]
                dp[i][j], back[i][j] = min(choices, key=lambda item: item[0])
    ops: list[EditOperation] = []
    i, j = len(reference), len(hypothesis)
    while i or j:
        kind = back[i][j]
        if kind == "equal":
            ops.append(EditOperation("equal", reference[i - 1], hypothesis[j - 1]))
            i -= 1
            j -= 1
        elif kind == "replace":
            ops.append(EditOperation("replace", reference[i - 1], hypothesis[j - 1]))
            i -= 1
            j -= 1
        elif kind == "delete":
            ops.append(EditOperation("delete", reference[i - 1], ""))
            i -= 1
        else:
            ops.append(EditOperation("insert", "", hypothesis[j - 1]))
            j -= 1
    ops.reverse()
    return dp[-1][-1], ops


def alignment(reference: str, hypothesis: str, *, unit: str = "char", jamo: bool = False) -> list[EditOperation]:
    ref = decompose_jamo(reference) if jamo else reference
    hyp = decompose_jamo(hypothesis) if jamo else hypothesis
    ref_units = ref.split() if unit == "word" else list(ref)
    hyp_units = hyp.split() if unit == "word" else list(hyp)
    return _align(ref_units, hyp_units)[1]


def character_error_rate(reference: str, hypothesis: str, *, jamo: bool = False) -> float:
    ref = decompose_jamo(reference) if jamo else reference
    hyp = decompose_jamo(hypothesis) if jamo else hypothesis
    if not ref:
        return 0.0 if not hyp else 1.0
    distance, _ = _align(list(ref), list(hyp))
    return distance / len(ref)


def word_error_rate(reference: str, hypothesis: str) -> float:
    ref = reference.split()
    hyp = hypothesis.split()
    if not ref:
        return 0.0 if not hyp else 1.0
    distance, _ = _align(ref, hyp)
    return distance / len(ref)

# CER/WER stay dependency-free for CI portability.
