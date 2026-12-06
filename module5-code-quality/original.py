# HydraAI pack search - ORIGINAL (the code being reviewed)
# It ranks knowledge-pack chunks against a query. It works, but the quality
# is rough: bad names, magic numbers, duplicate logic, and one function doing
# far too much. This is the "before" file for the Module 5 review.

import json


def f(q):
    fp = "pack.json"
    a = open(fp)
    data = json.load(a)
    a.close()
    q2 = q.lower().strip()
    q2 = "".join(ch for ch in q2 if ch.isalnum() or ch == " ")
    qw = q2.split()
    res = []
    for d in data:
        t = d["text"].lower().strip()
        t = "".join(ch for ch in t if ch.isalnum() or ch == " ")
        tw = t.split()
        c = 0
        for w in qw:
            if w in tw:
                c = c + 1
        ks = c / (len(qw) + 0.001)
        ls = 1 - (abs(len(tw) - 60) / 200)
        if ls < 0:
            ls = 0
        score = ks * 0.6 + ls * 0.4
        if score > 0.15:
            res.append((score, d["text"]))
    res.sort(key=lambda x: x[0], reverse=True)
    out = []
    for r in res[0:3]:
        out.append({"score": round(r[0], 3), "text": r[1]})
    return out


if __name__ == "__main__":
    for hit in f("how do I install the model"):
        print(hit)
