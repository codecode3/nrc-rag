# NRC regulation search

Ask a plain-English question about U.S. nuclear regulations and get an answer that cites the exact paragraph, or "not found" when the documents don't cover it.

It is a small retrieval-augmented generation (RAG) prototype over the public text of 10 CFR Parts 20 (radiation protection), 50 (reactor licensing) and 52 (combined licenses, early site permits and design certifications). Search runs locally. [Claude Code](https://claude.com/claude-code) reads the results and writes the answer.

**[Watch the short recorded demo](https://nrc-rag-demo.web.app)**

[![Question: What is the peak cladding temperature limit? Answer: 2200 °F, 10 CFR 50.46(b)(1)](demo/preview.png)](https://nrc-rag-demo.web.app)

## How it works

1. **Fetch:** downloads the current text from the eCFR API and records its date.
2. **Index:** splits 280 sections and appendices into passages. Each paragraph in a section keeps its full citation, such as `10 CFR 50.46(b)(1)`. Appendices are cited as a whole.
3. **Search:** compares the question with every passage using a small local embedding model (`bge-small-en-v1.5`). If the question names a section, such as 50.46, it uses BM25 keyword search instead, because embeddings can't tell section numbers apart.
4. **Answer:** `CLAUDE.md` tells Claude Code to rephrase the question in regulatory terms, run the search, answer only from the returned text, cite every claim, and say "not found" rather than guess.

## Results

### Search

How often the passage holding the answer is in the top 8 results:

| Questions | Keyword search (BM25) | Current search |
| --- | --- | --- |
| 26 used to choose the method | 10 | **20** |
| 15 held out, run once at the end | 5 | **9** |

- Merging the keyword and embedding rankings with equal weight (reciprocal rank fusion) found 16 of 26, less than embeddings alone, so the two are not merged.
- These numbers use each question exactly as written.

### Answers

All 45 test questions were then put to Claude Code (Claude Sonnet 5.6, low effort), each in a fresh session that could run only the search command. It rephrases each question in regulatory terms and can search again. 41 questions are answered in the indexed parts and 4 are not.

| Check | Result |
| --- | --- |
| Main answer correct | 45 of 45 |
| Expected passage retrieved | 41 of 41 |
| Right section cited | 41 of 41 |
| "Not found" for the 4 questions outside these parts | 4 of 4 |
| Nothing added from outside the retrieved text | 42 of 45 |

[answers.md](answers.md) has every answer, its searches and the three slips. How to read these numbers:

- Claude Opus 5.6 wrote the questions and scored the answers against the regulation text. No nuclear expert has reviewed them, and minor details in the longer answers were not all checked.
- Each question was run once. Three of them were also used to adjust the answer rules in `CLAUDE.md`.
- Sonnet probably knows these regulations from training, which helps it choose search terms. Another model may do worse.
- Each question has one clear answer. Vague questions, or ones that combine several sections, were not tested.

All results use the regulation text dated 2026-12-22.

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

## Ask from any folder (MCP server)

`server.py` offers the same search to Claude Code as a tool, `search_regulations`, and sends the answer rules from `CLAUDE.md` with it. Start it, then connect Claude Code once:

```bash
nohup .venv/bin/python server.py > data/server.log 2>&1 &
claude mcp add --transport http --scope user nrc http://127.0.0.1:8765/mcp
```

It is a local test version: it accepts connections only from the same computer, has no login, and has to be started again after a restart. To disconnect it, run `claude mcp remove nrc -s user`.

## Limits

- It covers only Parts 20, 50 and 52. Regulatory guides, NUREGs and other parts are not indexed.
- Without Claude's rephrasing, search misses 12 of the 41 test questions.
- The web demo is a recording of real search results with an illustrative interface, not a live search.

This is a personal project. It is not affiliated with the NRC, and its answers are not official guidance.
