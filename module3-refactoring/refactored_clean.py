"""HydraAI chat handler - REFACTORED (clean version).

Same behavior as starter_messy.py, just readable and maintainable.
The one giant function was split into small, single-responsibility pieces,
names now say what they mean, and the magic numbers are named constants.
"""

import json
import os
import time

HISTORY_FILE = "history.json"
MAX_MESSAGE_LENGTH = 2000
MIN_KEYWORD_OVERLAP = 2
NO_ANSWER_REPLY = "I don't have that in my pack yet."


def handle_message(message, pack):
    """Main flow: validate, look up an answer, log it, and reply."""
    if not message:
        return "error"
    message = message[:MAX_MESSAGE_LENGTH]
    reply = lookup_answer(message, pack)
    append_history(message, reply)
    return reply


def keyword_overlap(query, entry_question):
    """Count how many query words appear in a pack entry's question."""
    question = entry_question.lower()
    return sum(1 for word in query.split() if word in question)


def lookup_answer(message, pack):
    """Return the answer whose question best overlaps the message."""
    query = message.strip().lower()
    best_entry = None
    best_score = 0
    for entry in pack:
        score = keyword_overlap(query, entry["q"])
        if score > best_score:
            best_score = score
            best_entry = entry
    if best_entry is not None and best_score >= MIN_KEYWORD_OVERLAP:
        return best_entry["a"]
    return NO_ANSWER_REPLY


def load_history():
    """Read the history log, or return an empty list if there is none."""
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE) as f:
        return json.load(f)


def append_history(user_message, reply):
    """Append one exchange to the on-disk history log."""
    history = load_history()
    history.append({"t": int(time.time()), "u": user_message, "r": reply})
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f)
