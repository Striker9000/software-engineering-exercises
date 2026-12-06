"""HydraAI pack search - REFACTORED.

Same ranking behavior as original.py, cleaned up for readability, testing,
and tuning. The changes are called out in the comments below.
"""

import json

# CHANGE: the magic numbers from the old code are now named, tunable config.
KEYWORD_WEIGHT = 0.6
LENGTH_WEIGHT = 0.4
IDEAL_CHUNK_WORDS = 60
LENGTH_TOLERANCE = 200
SCORE_THRESHOLD = 0.15
MAX_RESULTS = 3


def normalize(text):
    """Lowercase, trim, strip punctuation, and split into words.

    CHANGE: this cleanup used to be copy-pasted for both the query and each
    chunk. Now it lives in one place.
    """
    text = text.lower().strip()
    kept = "".join(ch for ch in text if ch.isalnum() or ch == " ")
    return kept.split()


def keyword_score(query_words, chunk_words):
    """Fraction of query words that show up in the chunk."""
    if not query_words:
        return 0.0
    matches = sum(1 for word in query_words if word in chunk_words)
    return matches / len(query_words)


def length_score(chunk_words):
    """Reward chunks close to the ideal length, never below zero."""
    distance = abs(len(chunk_words) - IDEAL_CHUNK_WORDS)
    return max(0.0, 1 - distance / LENGTH_TOLERANCE)


def score_chunk(query_words, chunk_text):
    """Combine the keyword and length scores into one ranking score."""
    chunk_words = normalize(chunk_text)
    return (keyword_score(query_words, chunk_words) * KEYWORD_WEIGHT
            + length_score(chunk_words) * LENGTH_WEIGHT)


def search(query, pack):
    """Return the top matching chunks, best first.

    CHANGE: takes the pack as an argument instead of hard-coding a file path,
    so it can be reused and tested without a file on disk.
    """
    query_words = normalize(query)
    ranked = []
    for chunk in pack:
        score = score_chunk(query_words, chunk["text"])
        if score > SCORE_THRESHOLD:
            ranked.append({"score": round(score, 3), "text": chunk["text"]})
    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:MAX_RESULTS]


def load_pack(path):
    """Load pack chunks from a JSON file (kept separate from search)."""
    with open(path) as f:
        return json.load(f)


if __name__ == "__main__":
    pack = load_pack("pack.json")
    for hit in search("how do I install the model", pack):
        print(hit)
