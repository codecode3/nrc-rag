"""Write demo/demo.json from real rag.py search output. Fails if a cited paragraph wasn't retrieved."""
import json
from pathlib import Path
import rag

SCENES = [
    {"question": "What is the peak cladding temperature limit for emergency core cooling?",
     "answer": "The calculated maximum fuel element cladding temperature must not exceed 2200 °F.",
     "cite": "10 CFR 50.46(b)(1)", "quote": "shall not exceed 2200 °F"},
    {"question": "Can we pour radioactive waste down the drain?",
     "answer": "Only if every condition is met. For example, the material must dissolve or disperse readily in water, "
               "and the amount must stay within monthly and yearly limits.",
     "cite": "10 CFR 20.2003(a)", "quote": "may discharge licensed material into sanitary sewerage"},
    {"question": "What is the maximum enrichment allowed for a spent fuel shipping cask?", "notfound": True,
     "answer": "Not found in 10 CFR Parts 20, 50 and 52. For a cask in the spent fuel pool, the closest rule "
               "points to Parts 71 and 72 and the cask's Certificate of Compliance, which aren't indexed.",
     "cite": "10 CFR 50.68(c)(2)", "quote": "requirements in Part 71 or 72"},
]

for s in SCENES:
    rows = rag.search(s["question"])
    s["results"] = [{"cite": c, "head": h} for c, h, _ in rows]
    # The cited paragraph must come from the search
    tag, quote = f"[{s['cite']}] ", s.pop("quote")
    s["hit"], body = next((i, b) for i, (_, _, b) in enumerate(rows)
                          if any(p.startswith(tag) and quote in p for p in b.split("\n")))
    s["source"] = [dict(zip(("cite", "text"), p[1:].split("] ", 1))) for p in body.split("\n")]

out = {"date": (rag.DATA / "date.txt").read_text().strip(), "scenes": SCENES}
(Path(__file__).parent / "demo" / "demo.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print("ok", [(s["cite"], s["hit"] + 1) for s in SCENES])
