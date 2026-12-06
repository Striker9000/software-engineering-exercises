# Module 5 - Code Quality Review & Refactor (1-Page Summary)

**Code reviewed:** the search function from my HydraAI project. It ranks
knowledge-pack text chunks against a user query so the assistant can answer
questions. Original in `original.py`, refactored in `refactored.py`.

## Step 1 - Quality issues I found

**1. Poor naming.** The function is named `f`, and the variables are `q2`, `qw`,
`d`, `t`, `tw`, `c`, `ks`, `ls`, and `res`. Nothing tells you what it is. A
reader has to trace the whole function line by line just to understand it, which
slows down every future change and invites mistakes.

**2. Magic numbers everywhere.** The weights `0.6` and `0.4`, the ideal length
`60`, the `200` spread, the `0.15` cutoff, and the top `3` are all raw numbers
buried in the logic. If I want to tune how search behaves, I have to hunt them
down and guess what each one controls.

**3. Duplicate logic.** The text cleanup (lowercase, trim, strip punctuation) is
written once for the query and copy-pasted for each chunk. Two copies of the
same code means a fix or a bug in one can easily be missed in the other.

**4. Low cohesion (one function doing too much).** A single function opens a
file, loads data, normalizes text, scores, filters, sorts, and formats output.
That is a lot of separate jobs in one block, which makes it hard to read and
hard to test any one part on its own.

**5. Tight coupling to a file.** The file path `pack.json` is hard-coded inside
the function, so search cannot run or be tested without that exact file sitting
on disk.

## Step 2 - What I changed

- Renamed everything to meaningful names (`search`, `query_words`, `chunk`).
- Pulled the duplicate text cleanup into one `normalize` function used in both
  places.
- Split scoring into `keyword_score`, `length_score`, and `score_chunk`, each
  doing one clear thing.
- Moved every magic number into a named constant at the top so the weights and
  thresholds are easy to find and tune.
- Decoupled file loading. `search` now takes the pack as an argument, and a
  separate `load_pack` reads from disk, so search is reusable and testable.

The ranking results stay the same. I only changed the structure, not the output.

## Step 3 - Reflection

The biggest win is that a future developer or a QA reviewer can actually read
this now. The names say what they mean, so you understand it at a glance instead
of decoding it. The tuning values live in one place, so adjusting search is a
one-line change instead of a scavenger hunt. And because each function does a
single job and `search` no longer depends on a file, someone can test each piece
in isolation with a small fake pack. Same behavior, but now it is code a team
can maintain without fighting it.
