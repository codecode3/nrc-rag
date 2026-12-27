# NRC regulation search

Ask a plain-English question about U.S. nuclear regulations and get an answer that cites the exact paragraph, or "not found" when the documents don't cover it.

It is a small retrieval-augmented generation (RAG) prototype over the public text of 10 CFR Parts 20 (radiation protection), 50 (reactor licensing) and 52 (combined licenses, early site permits and design certifications). Search runs locally. [Claude Code](https://claude.com/claude-code) reads the results and writes the answer.

**[Watch the 60-second recorded demo](https://nrc-rag-demo.web.app)**

[![Question: What is the peak cladding temperature limit? Answer: 2200 °F, 10 CFR 50.46(b)(1)](demo/preview.png)](https://nrc-rag-demo.web.app)

## How it works

1. **Fetch:** downloads the current text from the eCFR API and records its date.
2. **Index:** splits 280 sections and appendices into passages. Each paragraph in a section keeps its full citation, such as `10 CFR 50.46(b)(1)`. Appendices are cited as a whole.
3. **Search:** compares the question with every passage using a small local embedding model (`bge-small-en-v1.5`). If the question names a section, such as 50.46, it uses BM25 keyword search instead, because embeddings can't tell section numbers apart.
4. **Answer:** `CLAUDE.md` tells Claude Code to run the search, answer only from the returned text, cite every claim, and say "not found" rather than guess.

## Results

How often the passage holding the answer is in the top 8 results:

| Questions | Keyword search (BM25) | Current search |
| --- | --- | --- |
| 26 used to choose the method | 10 | **20** |
| 15 held out, run once at the end | 5 | **9** |

- Merging the keyword and embedding rankings with equal weight (reciprocal rank fusion) found 16 of 26, less than embeddings alone, so the two are not merged.
- These numbers measure search only. The accuracy of the final answers hasn't been measured yet.
- Measured on the regulation text dated 2026-12-22.

## Run it

You need [uv](https://docs.astral.sh/uv/) and about 100 MB of disk space for the text, model and index, plus the Python packages. Indexing took about a minute and a half on a Mac mini.

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python rag.py fetch
.venv/bin/python rag.py index
.venv/bin/python rag.py search "Can we pour radioactive waste down the drain?"
```

For full answers, open Claude Code in this folder and ask a question. To rerun the tests:

```bash
.venv/bin/python rag.py eval                # the 26 questions
.venv/bin/python rag.py eval holdout.json   # the 15 held-out questions
```

`eval` stops with a message if a newer regulation text no longer contains an expected answer.

## Limits

- It covers only Parts 20, 50 and 52. Regulatory guides, NUREGs and other parts are not indexed.
- Search still misses 12 of the 41 test questions. Claude can reword and search again, which these results don't count.
- The web demo is a recording of real search results with an illustrative interface, not a live search.

This is a personal project. It is not affiliated with the NRC, and its answers are not official guidance.
