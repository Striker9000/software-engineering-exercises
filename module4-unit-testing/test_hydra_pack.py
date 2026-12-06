"""Unit tests for hydra_pack, written for pytest.

Run with:  python -m pytest -v
Each test focuses on one behavior and covers normal and edge-case input.
"""

from hydra_pack import normalize, keyword_overlap, best_answer, NO_ANSWER

# A small sample knowledge pack reused across the best_answer tests.
PACK = [
    {"q": "how do I install hydra", "a": "Run the installer from the USB drive."},
    {"q": "what model does hydra use", "a": "A local llama.cpp model, fully offline."},
    {"q": "how do I reset history", "a": "Close the app and delete history.json."},
]


def test_normalize_splits_into_lowercase_words():
    # Normal case: a plain sentence becomes clean lowercase words.
    assert normalize("Hello There World") == ["hello", "there", "world"]


def test_normalize_handles_empty_and_whitespace():
    # Edge case: empty, None, and whitespace-only input all return [].
    assert normalize("") == []
    assert normalize(None) == []
    assert normalize("    ") == []


def test_normalize_collapses_extra_spaces():
    # Edge case: multiple spaces should not create empty "words".
    assert normalize("  spaced    out  ") == ["spaced", "out"]


def test_keyword_overlap_counts_shared_words():
    # Normal case: two of the query words appear in the question.
    assert keyword_overlap("reset my history", "how do I reset history") == 2


def test_keyword_overlap_is_case_insensitive():
    # Edge case: matching should ignore capitalization.
    assert keyword_overlap("RESET HISTORY", "reset the history") == 2


def test_keyword_overlap_returns_zero_when_nothing_matches():
    # Edge case: no shared words means a score of zero.
    assert keyword_overlap("banana pizza", "install the model") == 0


def test_best_answer_returns_the_strongest_match():
    # Normal case: the message clearly matches one pack entry.
    assert best_answer("how do I install hydra", PACK) == \
        "Run the installer from the USB drive."


def test_best_answer_falls_back_below_threshold():
    # Edge case: only one word overlaps, which is under the threshold,
    # so it should return the safe fallback instead of a wrong answer.
    assert best_answer("hydra please", PACK) == NO_ANSWER


def test_best_answer_handles_empty_pack():
    # Edge case: an empty pack should never crash, just return the fallback.
    assert best_answer("anything at all", []) == NO_ANSWER
