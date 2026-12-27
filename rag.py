"""NRC regulations search: rag.py fetch | index | search "<question>" | eval"""
import gzip, json, re, sqlite3, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DATA = Path(__file__).parent / "data"
DB = DATA / "index.db"
PARTS = (20, 50, 52)
API = "https://www.ecfr.gov/api/versioner/v1"
MAX_CHARS = 2000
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


def index():
    DB.unlink(missing_ok=True)
    db = sqlite3.connect(DB)
    db.execute("CREATE VIRTUAL TABLE chunks USING fts5(cite, head, body, tokenize='porter unicode61')")
    for part in PARTS:
        for div in ET.parse(DATA / f"part{part}.xml").iter():
            if div.get("TYPE") not in ("SECTION", "APPENDIX"):
                continue
            head = " ".join("".join(div.find("HEAD").itertext()).split())
            section = div.get("TYPE") == "SECTION"
            cite = f"10 CFR {div.get('N')}" if section else f"10 CFR Part {part}, {div.get('N')}"
            texts = list(blocks(div))
            for body in chunks(label(cite, texts) if section else texts):
                db.execute("INSERT INTO chunks VALUES (?,?,?)", (cite, head, body))
    db.commit()
    print(db.execute("SELECT count(*), count(DISTINCT cite) FROM chunks").fetchone(), "(chunks, sections)")


def search(question, k=8):
    words = [w for w in re.findall(r"\w+(?:\.\w+)*", question.lower()) if w not in STOP]
    if not words:
        return []
    query = " OR ".join(f'"{w}"' for w in words)
    return sqlite3.connect(DB).execute(
        "SELECT cite, head, body FROM chunks WHERE chunks MATCH ? ORDER BY bm25(chunks, 2, 3, 1) LIMIT ?",
        (query, k)).fetchall()


def evaluate(k=8):
    """Score search on tests.json: found = a returned passage from the right section contains the answer."""
    tests = json.loads((Path(__file__).parent / "tests.json").read_text())
    rows = sqlite3.connect(DB).execute("SELECT cite, body FROM chunks").fetchall()
    answerable = [t for t in tests if t["cites"]]
    ranks = []
    for t in answerable:
        def right(cite, body):
            return cite in t["cites"] and t["evidence"] in body
        # The regulation text can change between fetches: stop if an expected answer is gone
        if not any(right(*r) for r in rows):
            sys.exit(f"Bad test, answer not in the index: {t['q']}")
        rank = next((n for n, (c, _, b) in enumerate(search(t["q"], k), 1) if right(c, b)), None)
        ranks.append(rank)
        print(f"{rank or 'MISS':>4}  {t['q']}  [{t['cites'][0]}]")
    for t in tests:
        if not t["cites"] and any(re.search(t["absent"], b, re.I) for _, b in rows):
            sys.exit(f"Bad test, the index may cover: {t['q']}")
    for top in (1, 3, k):
        print(f"Answer in top {top}: {sum(1 for r in ranks if r and r <= top)}/{len(ranks)}")
    print(f"Mean reciprocal rank: {sum(1 / r for r in ranks if r) / len(ranks):.2f}")
    print(f"Not scored: {len(tests) - len(ranks)} questions these parts don't cover (they test the answer, not the search)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        fetch()
    elif cmd == "index":
        index()
    elif cmd == "search" and len(sys.argv) > 2:
        print("Regulation text as of", (DATA / "date.txt").read_text())
        for n, (cite, head, body) in enumerate(search(" ".join(sys.argv[2:])), 1):
            print(f"\n--- {n}. {cite} | {head}\n{body}")
    elif cmd == "eval":
        evaluate()
    else:
        sys.exit(__doc__)
