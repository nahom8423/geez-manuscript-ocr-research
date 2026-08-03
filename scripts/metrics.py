"""OCR evaluation metrics with no third-party dependencies."""

from __future__ import annotations


def edit_distance(a, b) -> int:
    """Return the Levenshtein edit distance between two sequences."""
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)

    previous = list(range(len(b) + 1))
    for i, item_a in enumerate(a, start=1):
        current = [i]
        for j, item_b in enumerate(b, start=1):
            insert_cost = current[j - 1] + 1
            delete_cost = previous[j] + 1
            replace_cost = previous[j - 1] + (item_a != item_b)
            current.append(min(insert_cost, delete_cost, replace_cost))
        previous = current
    return previous[-1]


def character_error_rate(predicted: str, truth: str) -> float | None:
    """Return character edit distance divided by reference length."""
    if not truth:
        return None
    return edit_distance(predicted, truth) / len(truth)


def word_error_rate(predicted: str, truth: str) -> float | None:
    """Return word edit distance divided by reference word count."""
    truth_words = truth.split()
    if not truth_words:
        return None
    return edit_distance(predicted.split(), truth_words) / len(truth_words)
