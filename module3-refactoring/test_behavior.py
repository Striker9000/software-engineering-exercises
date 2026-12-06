"""Proof the refactor did not change behavior.

Runs the same inputs through the old handle() and the new handle_message()
and checks they return identical replies. Run it with:  python test_behavior.py
"""

from starter_messy import handle
from refactored_clean import handle_message

PACK = [
    {"q": "how do I install hydra", "a": "Run the installer from the USB drive."},
    {"q": "what model does hydra use", "a": "A local llama.cpp model, fully offline."},
    {"q": "how do I reset history", "a": "Close the app and delete history.json."},
]

CASES = [
    "how do I install hydra",
    "what model",
    "",
    "  RESET the HISTORY  ",
    "some random question it has never seen",
]


def test_same_behavior():
    for case in CASES:
        old = handle(case, PACK)
        new = handle_message(case, PACK)
        assert old == new, f"Mismatch on {case!r}: {old!r} vs {new!r}"


if __name__ == "__main__":
    test_same_behavior()
    print("All cases match. Same behavior, cleaner code.")
