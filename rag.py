"""NRC regulations search: rag.py fetch | index | search "<question>" | eval [file]"""
import functools, gzip, json, re, sqlite3, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DATA = Path(__file__).parent / "data"
DB = DATA / "index.db"
PARTS = (20, 50, 52)
MODES = ("keyword", "auto")
API = "https://www.ecfr.gov/api/versioner/v1"
MAX_CHARS = 2000  # one search result
PASSAGE_CHARS = 800  # one embedding: about a paragraph (the model reads 512 tokens at most)
MODEL = "BAAI/bge-small-en-v1.5"
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "  # from the model's page
VECTORS = DATA / "vectors.npz"
STOP = set("a an and any are as at be by can do does for from how i if in is it its many much must "
           "of on or shall should that the there this to under was what when where which who why with".split())
ROMAN = "i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx".split()
LETTERS = list("abcdefghijklmnopqrstuvwxyz") + [c * 2 for c in "abcdefghijklmnopqrstuvwxyz"]
NUMBERS = [str(n) for n in range(1, 100)]
# CFR paragraph levels: (a)(1)(i)(A)(1)(i)
LEVELS = [LETTERS, NUMBERS, ROMAN, [c.upper() for c in LETTERS], NUMBERS, ROMAN]


def get(url):
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=120) as r:
        body = r.read()
        return gzip.decompress(body) if r.headers.get("Content-Encoding") == "gzip" else body


def fetch():
    DATA.mkdir(exist_ok=True)
    titles = json.loads(get(f"{API}/titles.json"))["titles"]
    date = next(t["up_to_date_as_of"] for t in titles if t["number"] == 10)
    for part in PARTS:
        xml = get(f"{API}/full/{date}/title-10.xml?part={part}")
        ET.fromstring(xml)  # fail here rather than save a broken file
        (DATA / f"part{part}.xml").write_bytes(xml)
        print(f"Part {part}: {len(xml):,} bytes")
    (DATA / "date.txt").write_text(date)
    print("Regulation text as of", date)


def blocks(el):
    """Yield the text of each paragraph, heading and table row in order."""
    for child in el:
        if child.tag in ("HEAD", "CITA"):
            continue
        if child.tag in ("DIV", "EXTRACT", "NOTE", "TABLE", "THEAD", "TBODY", "TFOOT", "FTNT"):
            yield from blocks(child)
        else:
            sep = " | " if child.tag == "TR" else ""
            text = sep.join("".join(c.itertext()) for c in child) if sep else "".join(child.itertext())
            text = " ".join(text.split())
            if text.strip(" |"):
                yield text


def markers(text):
    """Leading paragraph markers: '(b)(1) Peak...' -> ['b', '1']"""
    text = re.sub(r"^\((\w+)\)\s*[-\u2013\u2014]\s*\((\w+)\)(?= \[Reserved)", r"(\1-\2)", text)
    m = re.match(r"(?:\([\w-]{1,11}\)\s*)+", text)
    if not m:
        return []
    # A short heading can sit between markers: '(a) General requirements. 1 (1) Each...'
    more = re.match(r"[^().]{1,120}[.\u2014]\s*(?:\d+\s+)?((?:\(\w{1,5}\)\s*)+)", text[m.end():])
    return re.findall(r"\(([\w-]+)\)", m[0] + (more[1] if more else ""))


def step(path, mark, following):
    """Return the paragraph path after `mark`, or None if it doesn't fit the numbering."""
    options = []
    if len(path) < len(LEVELS) and LEVELS[len(path)][0] == mark:
        options.append(path + [mark])
    for i in range(len(path) - 1, -1, -1):
        seq = LEVELS[i]
        if path[i] in seq[:-1] and seq[seq.index(path[i]) + 1] == mark:
            options.append(path[:i] + [mark])
    if len(options) > 1 and mark == "i" and following != "ii":  # letter i, not roman one
        return options[-1]
    return options[0] if options else None


def label(cite, texts):
    """Prefix each paragraph of a section with its full citation."""
    path, out, unplaced = [], [], False
    marks = [markers(t) for t in texts]
    for n, text in enumerate(texts):
        for k, mark in enumerate(marks[n]):
            nxt = marks[n][k + 1:] or next((m for m in marks[n + 1:] if m), [])
            first, _, last = mark.partition("-")  # '(ii)-(iii) [Reserved]'
            new = step(path, first, nxt[0] if nxt else None)
            if new is None:
                unplaced = True
                break
            path = new[:-1] + [last or first]
            unplaced = False
        # If the numbering couldn't be followed, cite only the section
        where = "" if unplaced else "".join(f"({p})" for p in path)
        out.append(f"[{cite}{where}] {text}")
    return out


def chunks(lines):
    buf = []
    for line in lines:
        if buf and sum(map(len, buf)) + len(line) > MAX_CHARS:
            yield "\n".join(buf)
            buf = []
        buf.append(line)
    if buf:
        yield "\n".join(buf)


def passages(head, lines, block):
    """Split a block into paragraph-sized texts to embed, each with its section title and parent paragraph."""
    first = {}  # citation -> its opening paragraph
    for line in lines:
        cite, sep, text = line.partition("] ")
        if sep:
            first.setdefault(cite, text)

    def parent(line):
        cite = line.partition("] ")[0]
        while cite.endswith(")"):
            cite = cite[:cite.rindex("(")]
            if cite in first:
                return first[cite][:300]
        return ""

    buf, above = "", ""
    for line in block.split("\n"):
        text = re.sub(r"^\[10 CFR [^\]]+\] ", "", line)
        for part in re.split(r"(?<=[.;]) ", text):
            if buf and len(buf) + len(part) > PASSAGE_CHARS:
                yield f"{head}\n{above}\n{buf}"
                buf = ""
            if not buf:
                above = parent(line)
            buf = f"{buf} {part}".strip()
    yield f"{head}\n{above}\n{buf}"


def model(offline=True):
    from fastembed import TextEmbedding  # imported here so fetch and keyword search work without it
    return TextEmbedding(MODEL, cache_dir=str(DATA / "model"), threads=2,
                         providers=["CPUExecutionProvider"], local_files_only=offline)


def embed(texts, blocks_of):
    import numpy as np
    vecs = np.array(list(model(offline=False).embed(texts, batch_size=16)), dtype="float32")
    np.savez(VECTORS, vecs=vecs, blocks=np.array(blocks_of))
    print(vecs.shape, "(passages, numbers each)")


def index():
    DB.unlink(missing_ok=True)
    db = sqlite3.connect(DB)
    texts_to_embed, blocks_of = [], []
    db.execute("CREATE VIRTUAL TABLE chunks USING fts5(cite, head, body, tokenize='porter unicode61')")
    for part in PARTS:
        for div in ET.parse(DATA / f"part{part}.xml").iter():
            if div.get("TYPE") not in ("SECTION", "APPENDIX"):
                continue
            head = " ".join("".join(div.find("HEAD").itertext()).split())
            section = div.get("TYPE") == "SECTION"
            cite = f"10 CFR {div.get('N')}" if section else f"10 CFR Part {part}, {div.get('N')}"
            texts = list(blocks(div))
            lines = label(cite, texts) if section else texts
            for body in chunks(lines):
                rowid = db.execute("INSERT INTO chunks VALUES (?,?,?)", (cite, head, body)).lastrowid
                for passage in passages(head, lines, body):
                    texts_to_embed.append(passage)
                    blocks_of.append(rowid)
    db.commit()
    print(db.execute("SELECT count(*), count(DISTINCT cite) FROM chunks").fetchone(), "(chunks, sections)")
    embed(texts_to_embed, blocks_of)


def by_keyword(question, k):
    words = [w for w in re.findall(r"\w+(?:\.\w+)*", question.lower()) if w not in STOP]
    if not words:
        return []
    query = " OR ".join(f'"{w}"' for w in words)
    return [r[0] for r in sqlite3.connect(DB).execute(
        "SELECT rowid FROM chunks WHERE chunks MATCH ? ORDER BY bm25(chunks, 2, 3, 1) LIMIT ?", (query, k))]


@functools.cache
def loaded():
    import numpy as np
    data = np.load(VECTORS)
    return model(), data["vecs"], data["blocks"]


def by_meaning(question, k):
    embedder, vecs, blocks_of = loaded()
    scores = vecs @ next(iter(embedder.embed([QUERY_PREFIX + question])))
    # A block ranks by its best passage
    return list(dict.fromkeys(int(blocks_of[i]) for i in scores.argsort()[::-1]))[:k]


def search(question, k=8, mode="auto"):
    """mode: keyword, meaning, or auto. Auto uses keyword search when the question names a section
    (embeddings can't tell 50.46 from 50.47) and meaning otherwise. On tests.json, merging the two
    rankings scored lower than meaning alone."""
    if mode == "auto":
        mode = "keyword" if re.search(r"\b(?:20|50|52)\.\d+", question) else "meaning"
    rowids = (by_keyword if mode == "keyword" else by_meaning)(question, k)
    db = sqlite3.connect(DB)
    return [db.execute("SELECT cite, head, body FROM chunks WHERE rowid = ?", (r,)).fetchone() for r in rowids]


def report(question):
    """The search results as text, for the command line and the MCP server."""
    found = [f"--- {n}. {cite} | {head}\n{body}" for n, (cite, head, body) in enumerate(search(question), 1)]
    return "\n\n".join([f"Regulation text as of {(DATA / 'date.txt').read_text()}", *found])


def evaluate(file="tests.json", modes=MODES, k=8):
    """Score search on a question file: found = a returned passage from the right section contains the answer."""
    tests = json.loads((Path(__file__).parent / file).read_text())
    rows = sqlite3.connect(DB).execute("SELECT cite, body FROM chunks").fetchall()
    answerable = [t for t in tests if t["cites"]]
    ranks = {mode: [] for mode in modes}
    print("Rank of the answer:", *(f"{m:>8}" for m in modes))
    for t in answerable:
        def right(cite, body):
            return cite in t["cites"] and t["evidence"] in body
        # The regulation text can change between fetches: stop if an expected answer is gone
        if not any(right(*r) for r in rows):
            sys.exit(f"Bad test, answer not in the index: {t['q']}")
        for mode in modes:
            found = search(t["q"], k, mode)
            ranks[mode].append(next((n for n, (c, _, b) in enumerate(found, 1) if right(c, b)), None))
        print(" " * 19, *(f"{ranks[m][-1] or '-':>8}" for m in modes), "", t["q"])
    for t in tests:
        if not t["cites"] and any(re.search(t["absent"], b, re.I) for _, b in rows):
            sys.exit(f"Bad test, the index may cover: {t['q']}")
    for top in (1, 3, k):
        print(f"In top {top}, of {len(answerable):<8}", *(f"{sum(1 for r in ranks[m] if r and r <= top):>8}" for m in modes))
    print(f"{'Mean reciprocal rank':<19}", *(f"{sum(1 / r for r in ranks[m] if r) / len(answerable):>7.2f}" for m in modes))
    if len(tests) > len(answerable):
        print(f"Not scored: {len(tests) - len(answerable)} questions these parts don't cover "
              "(they test the answer, not the search)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        fetch()
    elif cmd == "index":
        index()
    elif cmd == "search" and len(sys.argv) > 2:
        print(report(" ".join(sys.argv[2:])))
    elif cmd == "eval":
        evaluate(*sys.argv[2:3])
    else:
        sys.exit(__doc__)
