import argparse
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from . import collectors as C
from .db import connect
from .fmt import d as fdate, recency
from .score import Matrix

CFG = Path(__file__).resolve().parents[2] / "config"


def load():
    return (yaml.safe_load((CFG / "sources.yaml").read_text()),
            yaml.safe_load((CFG / "keywords.yaml").read_text()))


def store(con, matrix, items, collector):
    now = datetime.now(timezone.utc).isoformat()
    inserted = truly_new = 0
    for it in items:
        h = hashlib.sha1(it["url"].encode()).hexdigest()[:12]
        if not con.execute("SELECT 1 FROM seen WHERE h=?", (h,)).fetchone():
            con.execute("INSERT INTO seen(h) VALUES(?)", (h,))
            truly_new += 1
        score, matched, relevant = matrix.score(it["title"], it["summary"])
        if it["source"].startswith("GN") and score > 0:
            relevant = True  # Google News results are already topic-filtered by the search query; titles are short
        cur = con.execute(
            "INSERT OR IGNORE INTO articles(url,title,source,source_type,reliability,lang,published,fetched_at,summary,score,matched,relevant)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
            (it["url"], it["title"], it["source"], it["type"], it["reliability"], it["lang"],
             it["published"], now, it["summary"], score, matched, int(relevant)))
        inserted += cur.rowcount
    con.execute("INSERT INTO runs(started_at,collector,fetched,inserted) VALUES(?,?,?,?)", (now, collector, len(items), truly_new))
    con.commit()
    return truly_new


def cmd_collect(args):
    sources, kw = load()
    matrix = Matrix.from_config(kw)
    con = connect()
    q = kw["api_queries"]
    since = datetime.now(timezone.utc) - timedelta(days=args.days)
    jobs = [(m["name"], lambda m=m: C.rss(m)) for m in sources["rss"]]
    a = sources["apis"]
    jobs += [("nvd", lambda: C.nvd(a["nvd"], q["nvd"], since)),
             ("arxiv", lambda: C.arxiv(a["arxiv"], q["arxiv"])),
             ("gnews", lambda: C.gnews(a["gnews"], q["gnews"])),
             ("hn", lambda: C.hn(a["hn"], q["hn"], since)),
             ("ghsa", lambda: C.ghsa(a["ghsa"], q["ghsa_filter"]))]
    if args.only:
        jobs = [j for j in jobs if j[0] in args.only]
    for name, fn in jobs:
        try:
            items = fn()
            n = store(con, matrix, items, name)
            print(f"[ok]   {name:<22} fetched={len(items):<4} new={n}")
        except Exception as e:  # one broken source must not stop the run
            con.execute("INSERT INTO runs(started_at,collector,error) VALUES(?,?,?)",
                        (datetime.now(timezone.utc).isoformat(), name, str(e)[:300]))
            con.commit()
            print(f"[FAIL] {name:<22} {e}", file=sys.stderr)


def cmd_rescore(_):
    """Re-apply the keyword matrix to everything stored (after editing keywords.yaml)."""
    _, kw = load()
    matrix = Matrix.from_config(kw)
    con = connect()
    for r in con.execute("SELECT id,title,summary,source FROM articles WHERE matched NOT LIKE 'manual%' OR matched IS NULL").fetchall():
        s, m, rel = matrix.score(r["title"], r["summary"])
        if r["source"].startswith("GN") and s > 0:
            rel = True
        con.execute("UPDATE articles SET score=?, matched=?, relevant=? WHERE id=?", (s, m, int(rel), r["id"]))
    con.commit()
    print("rescored")


def cmd_stats(_):
    con = connect()
    t = con.execute("SELECT COUNT(*) n, SUM(relevant) r, MIN(published) a, MAX(published) b FROM articles").fetchone()
    print(f"articles={t['n']} relevant={t['r']} range={t['a']} -> {t['b']}")
    print("\nrelevant by source:")
    for r in con.execute("SELECT source, source_type, COUNT(*) n FROM articles WHERE relevant=1 GROUP BY source ORDER BY n DESC"):
        print(f"  {r['source']:<22} {r['source_type']:<10} {r['n']}")
    print("\nlast errors:")
    for r in con.execute("SELECT started_at, collector, error FROM runs WHERE error IS NOT NULL ORDER BY id DESC LIMIT 5"):
        print(f"  {r['started_at'][:16]} {r['collector']}: {r['error'][:80]}")


def cmd_top(args):
    con = connect()
    for r in con.execute("SELECT * FROM articles WHERE relevant=1 ORDER BY score DESC, published DESC LIMIT ?", (args.n,)):
        print(f"[{r['score']:>2}] {fdate(r['published'], '?'):<10} {r['source']:<18} {r['title'][:90]}\n     {r['url']}")


JSONL = Path(__file__).resolve().parents[2] / "data" / "relevant.jsonl"
COLS = ["url", "title", "source", "source_type", "reliability", "lang", "published", "fetched_at",
        "summary", "score", "matched", "relevant", "status"]


def cmd_export(_):
    """Write relevant articles to a deterministic JSONL file (small, diff-friendly, safe to commit)."""
    con = connect()
    rows = con.execute(f"SELECT {','.join(COLS)} FROM articles WHERE relevant=1 OR url IN (SELECT url FROM sheets) ORDER BY url").fetchall()
    JSONL.parent.mkdir(parents=True, exist_ok=True)
    JSONL.write_text("".join(json.dumps(dict(r), ensure_ascii=False, sort_keys=True) + "\n" for r in rows))
    print(f"exported {len(rows)} articles -> {JSONL.name}")
    seen = sorted(r[0] for r in con.execute("SELECT h FROM seen"))
    if seen:
        (JSONL.parent / "seen.txt").write_text("\n".join(seen) + "\n")
        print(f"exported {len(seen)} seen-url hashes -> seen.txt")
    for name, query in (("sheets", "SELECT * FROM sheets ORDER BY url"), ("prompt_log", "SELECT * FROM prompt_log ORDER BY id"),
                        ("runs", "SELECT * FROM runs WHERE started_at >= date('now','-30 day') ORDER BY id"),
                        ("translations", "SELECT * FROM translations ORDER BY url, src_hash")):
        rs = [dict(r) for r in con.execute(query)]
        if rs:
            (JSONL.parent / f"{name}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rs))
            print(f"exported {len(rs)} rows -> {name}.jsonl")


def cmd_import(_):
    """Load the JSONL back into the database (used by CI to rebuild state before collecting)."""
    if not JSONL.exists():
        print("nothing to import")
        return
    con = connect()
    n = 0
    for line in JSONL.read_text().splitlines():
        d = json.loads(line)
        cur = con.execute(f"INSERT OR IGNORE INTO articles({','.join(COLS)}) VALUES({','.join('?' * len(COLS))})",
                          [d.get(c) for c in COLS])
        n += cur.rowcount
    sf = JSONL.parent / "seen.txt"
    if sf.exists():
        con.executemany("INSERT OR IGNORE INTO seen(h) VALUES(?)", [(h,) for h in sf.read_text().split()])
    for name in ("sheets", "prompt_log", "runs", "translations"):
        f = JSONL.parent / f"{name}.jsonl"
        if f.exists():
            for line in f.read_text().splitlines():
                d = json.loads(line)
                d.pop("id", None)
                if name == "prompt_log" and con.execute(
                        "SELECT 1 FROM prompt_log WHERE ts=? AND phase=? AND prompt_ref=?",
                        (d["ts"], d["phase"], d["prompt_ref"])).fetchone():
                    continue  # idempotent import: the log has no natural key, so match on (ts, phase, prompt_ref)
                if name == "runs" and con.execute("SELECT 1 FROM runs WHERE started_at=? AND collector=?",
                                                  (d["started_at"], d["collector"])).fetchone():
                    continue  # idempotent import of the collection history
                con.execute(f"INSERT OR IGNORE INTO {name}({','.join(d)}) VALUES({','.join('?' * len(d))})", list(d.values()))
    con.commit()
    print(f"imported {n} articles")


def cmd_sheet(args):
    """Draft source sheets for the best unreviewed articles (costs API credits; capped by --max-usd)."""
    import anthropic
    from . import sheets as S
    S.load_env()
    client, con = anthropic.Anthropic(), connect()
    if args.url:
        rows = con.execute("SELECT * FROM articles WHERE url IN (%s)" % ",".join("?" * len(args.url)), args.url).fetchall()
    else:
        rows = con.execute(
            "SELECT * FROM articles a WHERE relevant=1 AND source NOT LIKE 'GN%' AND source != 'Hacker News'"
            " AND NOT EXISTS (SELECT 1 FROM sheets s WHERE s.url=a.url)"
            " AND published IS NOT NULL AND published >= ?"
            " ORDER BY published DESC, reliability DESC, score DESC LIMIT 500",
            ((datetime.now(timezone.utc) - timedelta(days=args.max_age_days)).isoformat(),)).fetchall()
        picked, per = [], {}
        for r in rows:  # diversity: cap the number of sheets per source
            if per.get(r["source"], 0) < args.per_source:
                picked.append(r)
                per[r["source"]] = per.get(r["source"], 0) + 1
            if len(picked) >= args.top:
                break
        rows = picked
    spent = 0.0
    for a in rows:
        if spent >= args.max_usd:
            print(f"budget cap reached (${spent:.3f} >= ${args.max_usd})")
            break
        try:
            r = S.make_sheet(con, client, a)
        except Exception as e:
            print(f"[FAIL] {a['source']}: {a['title'][:60]} -> {e}", file=sys.stderr)
            continue
        spent += r.get("cost", 0)
        print(f"[{r['status']:<7}] {r.get('quotes', '-'):>5} quotes  ${r.get('cost', 0):.4f}  {a['source'][:18]:<18} {a['title'][:60]}")
    print(f"total spent this run: ${spent:.4f}")
    from . import render as R
    print(R.render_all(con, use_api=False))   # both views re-rendered; French translation is done in a Claude Code session (see `pending`)


def cmd_evidence(args):
    """Snapshot + hash + quote re-check for sheets (all, or only approved); --archive also asks the Internet Archive to save the page."""
    from . import sheets as S
    con = connect()
    q = "SELECT * FROM sheets" + (" WHERE review='approved'" if args.approved else "")
    for r in con.execute(q).fetchall():
        if '"evidence"' in r["sheet"] and not args.all:
            continue  # already preserved; use --all to take a new snapshot of everything
        res = S.preserve(con, r, args.archive)
        print(f"[{res['status']}] {res.get('quotes', '-'):>5} {res.get('sha', '-')}  {res.get('archive') or ''}  {r['url'][:70]}")


def cmd_digest(args):
    from . import digest as D
    path = D.write(connect(), args.days)
    print(f"bulletin -> {path} (+ archive in data/digests/)")


def cmd_autosheet(args):
    """Unattended drafting of sheets for fresh, important items (meant for the scheduled pipeline). Always drafts, never approves.
    Selection: (A) alerts (primary advisory touching a company asset, see config/watchlist.yaml) of the last 7 days, then (B) French
    direct-source items of the last 14 days (to keep French coverage). Kept narrow on purpose: every draft must be reviewed by the author. Hard spending caps use the persisted prompt log, so they hold across pipeline runs."""
    from . import digest as D, render as R, sheets as S
    con = connect()
    spent_total = con.execute("SELECT COALESCE(SUM(cost_usd),0) FROM prompt_log").fetchone()[0]
    spent_today = con.execute("SELECT COALESCE(SUM(cost_usd),0) FROM prompt_log WHERE ts >= date('now')").fetchone()[0]
    print(f"spent so far: ${spent_total:.2f} (today ${spent_today:.2f}); caps: total ${args.total_cap:.2f}, daily ${args.daily_cap:.2f}")
    if spent_total >= args.total_cap or spent_today >= args.daily_cap:
        print("cap reached: nothing drafted")
        return
    now = datetime.now(timezone.utc)
    rows = con.execute("SELECT * FROM articles a WHERE relevant=1 AND published IS NOT NULL AND source NOT LIKE 'GN%' AND source != 'Hacker News'"
                       " AND NOT EXISTS (SELECT 1 FROM sheets s WHERE s.url=a.url) ORDER BY published DESC").fetchall()
    def age(r):
        t = datetime.fromisoformat(r["published"].replace("Z", "+00:00"))
        return (now - (t if t.tzinfo else t.replace(tzinfo=timezone.utc))).days
    a = [r for r in rows if age(r) <= 7 and D.is_alert(r)]
    b = [r for r in rows if age(r) <= 14 and r["lang"] == "fr" and r["score"] >= 4 and r not in a]
    picked = (a + b)[:args.max]
    print(f"candidates: {len(a)} priority + {len(b)} French; drafting {len(picked)}")
    if args.dry_run or not picked:
        for r in picked:
            print("  would draft:", fdate(r["published"]), r["source"], "|", r["title"][:80])
        return
    import anthropic
    S.load_env()
    client, spent = anthropic.Anthropic(), 0.0
    for r in picked:
        if spent_today + spent >= args.daily_cap:
            print("daily cap reached during the run")
            break
        try:
            res = S.make_sheet(con, client, r)
            if res["status"] == "ok":
                S.preserve(con, con.execute("SELECT * FROM sheets WHERE url=?", (r["url"],)).fetchone())
        except Exception as e:
            print(f"[FAIL] {r['source']}: {r['title'][:60]} -> {e}", file=sys.stderr)
            continue
        spent += res.get("cost", 0)
        print(f"[{res['status']:<7}] {res.get('quotes', '-'):>5} quotes  ${res.get('cost', 0):.4f}  {r['source'][:18]:<18} {r['title'][:60]}")
    print(R.render_all(con))


def cmd_pending(args):
    """List sheets whose French translation is missing and write them to data/pending_translation.json (to translate in a session)."""
    from . import render as R
    con = connect()
    items = []
    for r in R._rows(con):
        if r["review"] == "rejected":
            continue
        d = json.loads(r["sheet"])
        h = R.src_hash(d)
        if not con.execute("SELECT 1 FROM translations WHERE url=? AND src_hash=?", (r["url"], h)).fetchone():
            items.append({"url": r["url"], "src_hash": h, "source": R.source_fields(d)})
    path = JSONL.parent / "pending_translation.json"
    path.write_text(json.dumps({"instructions": "Translate every string under 'source' into French (sober technical French), keep product names, "
                                "CVE/GHSA ids, code identifiers, versions and URLs; same structure, arrays of the same length and order. "
                                "Write the result to pending_translation.fr.json as {\"items\": [{\"url\", \"src_hash\", \"fr\": {...}}]}.",
                                "items": items}, ensure_ascii=False, indent=1))
    print(f"{len(items)} sheet(s) awaiting translation" + (f" -> {path}" if items else ""))


def cmd_import_translations(args):
    """Store translations produced outside the API (in a Claude Code session) into the cache, after structural checks."""
    from . import render as R
    con = connect()
    data = json.loads(Path(args.file).read_text())
    ok = bad = 0
    for it in data["items"]:
        r = con.execute("SELECT sheet FROM sheets WHERE url=?", (it["url"],)).fetchone()
        fr = it["fr"]
        if not r:
            print("skip (unknown sheet):", it["url"][:70]); bad += 1; continue
        d = json.loads(r["sheet"]); src = R.source_fields(d)
        if R.src_hash(d) != it["src_hash"]:
            print("skip (sheet changed since export):", it["url"][:70]); bad += 1; continue
        shape = (len(fr["summary_lines"]) == len(src["summary_lines"]) and len(fr["claims"]) == len(src["claims"])
                 and set(fr) == set(src) and set(fr["taxonomy"]) == set(src["taxonomy"]))
        if not shape:
            print("skip (structure mismatch):", it["url"][:70]); bad += 1; continue
        now = datetime.now(timezone.utc).isoformat()
        con.execute("INSERT OR REPLACE INTO translations(url,src_hash,fr,model,created_at) VALUES(?,?,?,?,?)",
                    (it["url"], it["src_hash"], json.dumps(fr, ensure_ascii=False), "claude-code-session", now))
        con.execute("INSERT INTO prompt_log(ts,phase,objective,model,prompt_ref,input_tokens,output_tokens,cost_usd,outcome,human_validation)"
                    " VALUES(?,?,?,?,?,?,?,?,?,?)", (now, "reading aid", "Translate sheet content to French (Claude Code session, no API call)",
                    "Claude Code session", f"translate-session | {it['url']}", None, None, 0.0, "ok",
                    "reading aid only, not used in the report"))
        ok += 1
    con.commit()
    print(f"{ok} translation(s) stored, {bad} skipped")
    print(R.render_all(con, use_api=False))


def cmd_checkpoint(args):
    """Mark everything found so far as seen: from now on only newer relevant articles appear in data/sheets/a_relire.*"""
    from . import render as R
    R.CHECKPOINT.write_text(datetime.now(timezone.utc).isoformat() + "\n")
    print("checkpoint set:", R.CHECKPOINT.read_text().strip())
    print(R.render_all(connect(), use_api=False))


def cmd_render(args):
    """Render data/sheets/ (to review / approved / rejected, French and English; translation cached per sheet)."""
    from . import render as R
    print(R.render_all(connect(), use_api=args.api))


def cmd_review(args):
    con = connect()
    n = con.execute("UPDATE sheets SET review=? WHERE url LIKE ?", (args.status, args.url + "%")).rowcount
    if args.status == "approved":  # give each approved sheet a stable citation key, never reused
        for r in con.execute("SELECT url FROM sheets WHERE review='approved' AND ref IS NULL AND url LIKE ? ORDER BY created_at",
                             (args.url + "%",)).fetchall():
            nxt = (con.execute("SELECT COUNT(ref) FROM sheets").fetchone()[0]) + 1
            con.execute("UPDATE sheets SET ref=? WHERE url=?", (f"S{nxt:02d}", r["url"]))
    con.execute("UPDATE prompt_log SET human_validation=? WHERE prompt_ref LIKE ?",
                (f"human review: {args.status}", f"%{args.url}%"))
    con.commit()
    print(f"{n} sheet(s) set to {args.status}")
    from . import render as R
    print(R.render_all(con, use_api=False))   # review status changes are reflected in both views at no cost


def _approved(con):
    return con.execute("SELECT s.*, a.title, a.source, a.source_type, a.lang, a.published, a.reliability FROM sheets s "
                       "JOIN articles a USING(url) WHERE s.review='approved' ORDER BY s.ref").fetchall()


def cmd_bib(_):
    """Bibliography of APPROVED sheets only: author/organisation, title, date, link, consultation date."""
    con = connect()
    lines = ["# References\n"]
    for r in _approved(con):
        d = json.loads(r["sheet"])
        author = d.get("author", "not stated")
        has_author = author.lower() != "not stated" and author.lower() != d["publisher"].lower()
        who = f"{author}. " if has_author else ""
        lines.append(f"- **[{r['ref']}]** {who}*{d['title_en']}*. {d['publisher']}, "
                     f"{fdate(r['published'], 'n.d.')}. <{r['url']}> (accessed {fdate(r['created_at'])}). [{r['lang'].upper()}]")
    path = JSONL.parent / "bibliography.md"
    path.write_text("\n".join(lines) + "\n")
    print(f"{len(lines) - 1} references -> {path}")


def cmd_matrix(_):
    """Evidence grid of APPROVED sheets grouped by theme: the raw material of the source confrontation."""
    con = connect()
    themes = {}
    for r in _approved(con):
        d = json.loads(r["sheet"])
        themes.setdefault(d["taxonomy"]["theme"], []).append((r, d))
    out = ["# Evidence matrix (approved sheets, grouped by theme)\n"]
    for theme, items in sorted(themes.items()):
        out.append(f"## {theme}\n\n| Ref | Source | Type | Lang | Rel. | Date | Claims (kind) |\n|---|---|---|---|---|---|---|")
        for r, d in items:
            claims = "<br>".join(f"({c['kind'][0].upper()}) {c['claim']}" for c in d["key_claims"] if c["quote_verified"])
            out.append(f"| {r['ref']} | {r['source']} | {r['source_type']} | {r['lang']} | {r['reliability']} | "
                       f"{fdate(r['published'], '?')} | {claims} |")
        out.append("")
    path = JSONL.parent / "matrix.md"
    path.write_text("\n".join(out))
    print(f"{sum(len(v) for v in themes.values())} sheets in {len(themes)} themes -> {path}")


def cmd_add(args):
    """Add one article by its ORIGINAL url (e.g. a French article found via a news search)."""
    import subprocess
    import requests
    import trafilatura
    from urllib.parse import urlparse
    body, matched = "", "manual"
    if args.file:  # document downloaded by the user (sites that block scripts): PDF or text, cited by its original URL
        f = Path(args.file).expanduser()
        body = (subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, text=True, check=True).stdout
                if f.suffix.lower() == ".pdf" else f.read_text())
        matched, meta = "manual-file", None
        if not args.title:
            raise SystemExit("--title is required with --file")
    else:
        r = requests.get(args.url, timeout=30, headers={"User-Agent": "Mozilla/5.0 veille-bot"})
        r.raise_for_status()
        meta = trafilatura.extract_metadata(r.content)  # bytes: let the parser detect the encoding
    title = args.title or (meta.title if meta and meta.title else args.url)
    date = args.date or (meta.date if meta and meta.date else None)
    pub = f"{date}T00:00:00+00:00" if date else None
    con = connect()
    cur = con.execute(
        "INSERT OR IGNORE INTO articles(url,title,source,source_type,reliability,lang,published,fetched_at,summary,score,matched,relevant,status)"
        " VALUES(?,?,?,?,?,?,?,?,?,?,?,1,'shortlisted')",
        (args.url, title, urlparse(args.url).netloc.removeprefix("www."), args.type, args.reliability, args.lang, pub,
         datetime.now(timezone.utc).isoformat(), body, 0, matched))
    con.commit()
    print(("added" if cur.rowcount else "already present") + f": {title[:90]}")


def main():
    p = argparse.ArgumentParser(prog="veille")
    s = p.add_subparsers(required=True)
    c = s.add_parser("collect"); c.add_argument("--days", type=int, default=14); c.add_argument("--only", nargs="*"); c.set_defaults(f=cmd_collect)
    s.add_parser("rescore").set_defaults(f=cmd_rescore)
    s.add_parser("stats").set_defaults(f=cmd_stats)
    s.add_parser("export").set_defaults(f=cmd_export)
    sh = s.add_parser("sheet"); sh.add_argument("--top", type=int, default=5); sh.add_argument("--max-usd", type=float, default=1.0)
    sh.add_argument("--url", nargs="*"); sh.add_argument("--per-source", type=int, default=3); sh.add_argument("--max-age-days", type=int, default=90); sh.set_defaults(f=cmd_sheet)
    rd = s.add_parser("render"); rd.add_argument("--api", action="store_true", help="translate missing sheets through the paid API (default: never; use `pending` instead)")
    rd.add_argument("--no-api", action="store_true", help="kept for compatibility (this is now the default)")
    rd.add_argument("--fr", action="store_true", help="kept for compatibility: both views are always rendered"); rd.set_defaults(f=cmd_render)
    s.add_parser("reverify").set_defaults(f=lambda _: print(f"{__import__('veille.sheets', fromlist=['x']).reverify(connect())} sheets re-verified"))
    ev = s.add_parser("evidence"); ev.add_argument("--archive", action="store_true"); ev.add_argument("--approved", action="store_true"); ev.add_argument("--all", action="store_true")
    ev.set_defaults(f=cmd_evidence)
    dg = s.add_parser("digest"); dg.add_argument("--days", type=int, default=7); dg.set_defaults(f=cmd_digest)
    au = s.add_parser("autosheet"); au.add_argument("--max", type=int, default=2); au.add_argument("--daily-cap", type=float, default=0.20)
    au.add_argument("--total-cap", type=float, default=8.0); au.add_argument("--dry-run", action="store_true"); au.set_defaults(f=cmd_autosheet)
    s.add_parser("pending").set_defaults(f=cmd_pending)
    s.add_parser("checkpoint").set_defaults(f=cmd_checkpoint)
    it = s.add_parser("import-translations"); it.add_argument("file"); it.set_defaults(f=cmd_import_translations)
    s.add_parser("bib").set_defaults(f=cmd_bib)
    s.add_parser("matrix").set_defaults(f=cmd_matrix)
    ad = s.add_parser("add"); ad.add_argument("url"); ad.add_argument("--lang", default="fr")
    ad.add_argument("--type", choices=["primary", "secondary", "tertiary"], default="secondary")
    ad.add_argument("--reliability", type=int, default=3); ad.add_argument("--title"); ad.add_argument("--date"); ad.add_argument("--file")
    ad.set_defaults(f=cmd_add)
    rv = s.add_parser("review"); rv.add_argument("url"); rv.add_argument("status", choices=["approved", "rejected", "draft"]); rv.set_defaults(f=cmd_review)
    s.add_parser("import").set_defaults(f=cmd_import)
    t = s.add_parser("top"); t.add_argument("-n", type=int, default=20); t.set_defaults(f=cmd_top)
    a = p.parse_args()
    a.f(a)
