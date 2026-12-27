"""Write demo/demo.json: three recorded runs from answers.md, with their searches run again for the source text.
Fails if a quoted answer isn't in answers.md or a cited paragraph wasn't retrieved."""
import json
import re
from pathlib import Path
import rag

HERE = Path(__file__).parent
# n: question number in answers.md; end: where the shown part of the answer stops;
# hits: for each search, the paragraph to point at and words it must contain
SCENES = [
    {"n": 10, "end": "[10 CFR 20.2003(a)(4)].", "cite": "10 CFR 20.2003(a)(1)",
     "hits": [("10 CFR 20.2003(a)(1)", "readily soluble")]},
    {"n": 9, "end": "(10 CFR 20.2106(a), (c), (f)).", "cite": "10 CFR 20.2106(f)",
     "hits": [("10 CFR 20.2106(a)", "shall maintain records of doses"),
              ("10 CFR 20.2106(f)", "until the Commission terminates")]},
    {"n": 28, "end": "(10 CFR 50.68(c), (c)(2)).", "cite": "10 CFR 50.68(c)(2)", "notfound": True,
     "hits": [("10 CFR 50.68(c)(2)", "requirements in Part 71")]},
]

answers = (HERE / "answers.md").read_text()
for s in SCENES:
    section = re.search(rf"^## {s['n']}\. (.*?)(?=^## |\Z)", answers, re.M | re.S)[1]
    s["question"] = section.split("\n")[0]
    queries = re.findall(r"`([^`]+)`", re.search(r"\*\*Searches:\*\* (.*)", section)[1])
    text = "\n".join(line[2:] for line in section.split("\n") if line.startswith("> ")).replace("**", "")
    end = s.pop("end")
    s["answer"] = text[:text.index(end) + len(end)]
    s["searches"] = []
    hits = s.pop("hits")
    assert len(queries) == len(hits), s["question"]
    for query, (cite, quote) in zip(queries, hits):
        rows = rag.search(query)
        hit, body = next((i, b) for i, (_, _, b) in enumerate(rows)
                         if any(p.startswith(f"[{cite}] ") and quote in p for p in b.split("\n")))
        s["searches"].append({
            "query": query, "hit": hit, "cite": cite,
            "results": [h if h.startswith("§") else f"{c.split(',')[0]}, {h}" for c, h, _ in rows],
            "source": [dict(zip(("cite", "text"), p[1:].split("] ", 1))) for p in body.split("\n")]})

# The records scene shows why Claude searched again: the first passage must lack the answer
assert not any(p["cite"].endswith("(f)") for p in SCENES[1]["searches"][0]["source"])

out = {"date": (rag.DATA / "date.txt").read_text().strip(), "scenes": SCENES}
(HERE / "demo" / "demo.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for s in SCENES:
    print(s["question"], [(x["query"], x["hit"] + 1, len(x["results"])) for x in s["searches"]], "\n ", s["answer"])
