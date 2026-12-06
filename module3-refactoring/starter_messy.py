# HydraAI chat handler - STARTER (messy version)
# It works, but everything is crammed into one function with unclear names.
# This is the "before" code for the Module 3 refactor.

import json, os, time

HIST = "history.json"


def handle(m, pk):
    if m == None or m == "":
        return "error"
    if len(m) > 2000:
        m = m[0:2000]
    x = m.strip().lower()
    b = None
    bs = 0
    for e in pk:
        s = 0
        for w in x.split(" "):
            if w in e["q"].lower():
                s = s + 1
        if s > bs:
            bs = s
            b = e
    if b != None and bs >= 2:
        r = b["a"]
    else:
        r = "I don't have that in my pack yet."
    h = []
    if os.path.exists(HIST):
        f = open(HIST)
        h = json.load(f)
        f.close()
    h.append({"t": int(time.time()), "u": m, "r": r})
    f = open(HIST, "w")
    json.dump(h, f)
    f.close()
    return r
