"""HydraAI pack utilities.

Small, pure helper functions used to match a user message to the best answer
in a knowledge pack. They are kept simple and side-effect free so they are easy
to unit test. This is the module under test for the Module 4 workshop.
"""

MIN_KEYWORD_OVERLAP = 2
NO_ANSWER = "I don't have that in my pack yet."


def normalize(text):
    """Lowercase, trim, and split text into words.

    Returns an empty list for None, empty, or whitespace-only input.
    """
    if not text:
        return []
    return text.strip().lower().split()


def keyword_overlap(query, question):
    """Count how many words in `query` also appear in `question`.

    Case-insensitive and whitespace-tolerant. Used to score how well a pack
    entry matches what the user asked.
    """
    query_words = normalize(query)
    question_words = set(normalize(question))
    return sum(1 for word in query_words if word in question_words)


def best_answer(message, pack):
    """Return the answer whose question best overlaps the user's message.

    `pack` is a list of {"q": question, "a": answer} dicts. If nothing clears
    MIN_KEYWORD_OVERLAP, return the NO_ANSWER fallback instead of guessing.
    """
    best_entry = None
    best_score = 0
    for entry in pack:
        score = keyword_overlap(message, entry["q"])
        if score > best_score:
            best_score = score
            best_entry = entry
    if best_entry is not None and best_score >= MIN_KEYWORD_OVERLAP:
        return best_entry["a"]
    return NO_ANSWER
