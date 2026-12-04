"""Readable views of the source sheets, split by review status so that what the author has validated never mixes with
what is still to be reviewed (folder data/sheets/):

  a_relire.fr.md / a_relire.en.md       sheets in draft + NEW relevant articles found since the author's last checkpoint
  approuvees.fr.md / approuvees.en.md   approved sheets (the ones the report may cite)
  rejetees.en.md                        archive of rejected sheets
  LISEZ-MOI.md                          counts and how to work with these files

The French view is kept in sync automatically:
  * labels, dates, statuses, flags and numbers are produced by code (no AI, always current, free);
  * only the written content of a sheet (summary, insight, action, claims, notes, taxonomy) is translated, ONCE per
    content version: the translation is cached (table `translations`, keyed by url + hash of the English content);
  * verbatim quotes are never translated.
"""
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .fmt import d as fdate, recency

DATA = Path(__file__).resolve().parents[2] / "data"
SHEETS_DIR = DATA / "sheets"
CHECKPOINT = DATA / "checkpoint.txt"   # ISO time of the author's last review: newer relevant articles are "new"

FR = {
    "kind": {"fact": "fait", "analysis": "analyse", "hypothesis": "hypothèse", "recommendation": "recommandation"},
    "review": {"draft": "brouillon", "approved": "approuvée", "rejected": "rejetée"},
    "recency": {"watch period": "période de veille", "recent (last 90 days)": "récent (90 jours)",
                "reference (older)": "référence (plus ancien)", "undated": "sans date"},
    "text_kind": {"full_text": "texte complet", "supplied_document": "document fourni", "stored_summary": "résumé stocké"},
    "source_type": {"primary": "primaire", "secondary": "secondaire", "tertiary": "tertiaire"},
    "maturity": {"weak signal": "signal faible", "emerging": "émergent", "established": "établi", "mainstream": "courant"},
    "lang": {"en": "anglais", "fr": "français"},
}

TR_SCHEMA = {
    "type": "object",
    "properties": {
        "summary_lines": {"type": "array", "items": {"type": "string"}},
        "insight": {"type": "string"},
        "recommended_action": {"type": "string"},
        "claims": {"type": "array", "items": {"type": "string"}},
        "reliability_notes": {"type": "string"},
        "taxonomy": {"type": "object", "properties": {k: {"type": "string"} for k in ("theme", "sub_theme", "technology", "use_case")},
                     "required": ["theme", "sub_theme", "technology", "use_case"], "additionalProperties": False},
    },
    "required": ["summary_lines", "insight", "recommended_action", "claims", "reliability_notes", "taxonomy"],
    "additionalProperties": False,
}
TR_SYSTEM = ("Translate the JSON values into French (sober, precise technical French). Keep product names, CVE/GHSA identifiers, "
             "code identifiers, version numbers and URLs unchanged. Do not add, remove or reinterpret information. "
             "Return exactly the same structure, with arrays of the same length and in the same order.")


def _rows(con, status=None):
    q = ("SELECT s.*, a.title, a.source, a.source_type, a.lang, a.published FROM sheets s "
         "JOIN articles a USING(url)" + (" WHERE s.review=?" if status else "") + " ORDER BY a.published DESC, a.reliability DESC")
    return con.execute(q, (status,) if status else ()).fetchall()


def source_fields(d: dict) -> dict:
    t = d["taxonomy"]
    return {"summary_lines": d["summary_lines"], "insight": d["insight"], "recommended_action": d["recommended_action"],
            "claims": [c["claim"] for c in d["key_claims"]], "reliability_notes": d["reliability_notes"],
            "taxonomy": {k: t[k] for k in ("theme", "sub_theme", "technology", "use_case")}}


def src_hash(d: dict) -> str:
    return hashlib.sha256(json.dumps(source_fields(d), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def update_translations(con, client=None) -> tuple[int, float]:
    """Translate the sheets whose English content has no cached French version. Returns (translated, cost USD)."""
    from . import sheets as S
    n, cost = 0, 0.0
    current = {(r["url"], src_hash(json.loads(r["sheet"]))) for r in _rows(con)}
    for url, h in con.execute("SELECT url, src_hash FROM translations").fetchall():
        if (url, h) not in current:                      # outdated version of a sheet: drop its cached translation
            con.execute("DELETE FROM translations WHERE url=? AND src_hash=?", (url, h))
    con.commit()
    for r in _rows(con):
        if r["review"] == "rejected":
            continue          # rejected sheets are not translated (no reading value)
        d = json.loads(r["sheet"])
        h = src_hash(d)
        if con.execute("SELECT 1 FROM translations WHERE url=? AND src_hash=?", (r["url"], h)).fetchone():
            continue
        if client is None:
            return n, cost            # cache-only mode: leave the sheet untranslated (shown in English)
        src = source_fields(d)
        resp = client.messages.create(
            model=S.MODEL, max_tokens=4000, system=TR_SYSTEM,
            messages=[{"role": "user", "content": json.dumps(src, ensure_ascii=False)}],
            output_config={"effort": "low", "format": {"type": "json_schema", "schema": TR_SCHEMA}})
        c = resp.usage.input_tokens * S.PRICE_IN + resp.usage.output_tokens * S.PRICE_OUT
        now = datetime.now(timezone.utc).isoformat()
        con.execute("INSERT INTO prompt_log(ts,phase,objective,model,prompt_ref,input_tokens,output_tokens,cost_usd,outcome,human_validation)"
                    " VALUES(?,?,?,?,?,?,?,?,?,?)", (now, "reading aid", "Translate sheet content to French for the author's reading",
                    S.MODEL, f"translate-fields-v1 | {r['url']}", resp.usage.input_tokens, resp.usage.output_tokens, c,
                    resp.stop_reason, "reading aid only, not used in the report"))
        cost += c
        if resp.stop_reason == "refusal":
            con.commit()
            continue
        fr = json.loads(next(b.text for b in resp.content if b.type == "text"))
        if len(fr["summary_lines"]) != len(src["summary_lines"]) or len(fr["claims"]) != len(src["claims"]):
            con.commit()
            continue                  # structure mismatch: do not cache a bad translation
        con.execute("INSERT OR REPLACE INTO translations(url,src_hash,fr,model,created_at) VALUES(?,?,?,?,?)",
                    (r["url"], h, json.dumps(fr, ensure_ascii=False), S.MODEL, now))
        con.commit()
        n += 1
    return n, cost


def candidates(con, limit: int = 40):
    """Relevant, recent articles first seen after the author's checkpoint and without a sheet: what the watch found since."""
    if not CHECKPOINT.exists():
        return []
    since = CHECKPOINT.read_text().strip()
    horizon = (datetime.now(timezone.utc) - timedelta(days=45)).isoformat()
    return con.execute(
        "SELECT * FROM articles a WHERE relevant=1 AND fetched_at > ? AND published IS NOT NULL AND published >= ? "
        "AND source != 'Hacker News' AND NOT EXISTS (SELECT 1 FROM sheets s WHERE s.url=a.url) "
        "ORDER BY published DESC, score DESC LIMIT ?", (since, horizon, limit)).fetchall()


def _cmds(url: str, fr: bool) -> str:
    q = "'" + url + "'"
    return (f"- **{'Décider' if fr else 'Decide'}** : `uv run veille review {q} approved` | `uv run veille review {q} rejected`\n")


def _block_en(r, d, cmds=False) -> str:
    out = [f"## {r['title']}\n",
           f"- **URL**: {r['url']}\n- **Publisher**: {r['source']} ({d['publisher']}) | **Language**: {r['lang']} | "
           f"**Date**: {fdate(r['published'], '?')} | **Recency**: {recency(r['published'])}\n- **Source type**: {r['source_type']} | "
           f"**Reliability prior**: {d['reliability_prior']}/5 | **Review**: {r['review']}{' | **Ref**: ' + r['ref'] if r['ref'] else ''}\n"
           f"- **Text analysed**: {r['text_kind']}{' (truncated)' if r['truncated'] else ''} | "
           f"**Quotes verified**: {r['quotes_ok']}/{r['quotes_total']}\n"
           f"- **Tags**: {', '.join(d['tags'])} | **Taxonomy**: " + " > ".join(d['taxonomy'].values()) + "\n"
           + (_cmds(r["url"], False) if cmds else ""),
           "**Summary**\n" + "\n".join(f"{i}. {l}" for i, l in enumerate(d["summary_lines"], 1)) + "\n",
           f"**Insight**: {d['insight']}\n\n**Recommended action**: {d['recommended_action']}\n",
           "**Key claims**\n" + "\n".join(
               f"- [{c['kind']}] {'✓' if c['quote_verified'] else '✗ QUOTE NOT FOUND'} {c['claim']}\n  > {c['evidence_quote']}"
               for c in d["key_claims"]) + "\n"]
    if d["cve_ids"]:
        out.append(f"**CVE**: verified {d['cve_ids_verified']} | rejected {d['cve_ids_rejected']}\n")
    out.append(f"**Reliability notes**: {d['reliability_notes']}\n\n---\n")
    return "\n".join(out)


def _block_fr(con, r, d, cmds=False) -> tuple[str, bool]:
    row = con.execute("SELECT fr FROM translations WHERE url=? AND src_hash=?", (r["url"], src_hash(d))).fetchone()
    tr = json.loads(row["fr"]) if row else source_fields(d)
    t = tr["taxonomy"]
    mat = FR["maturity"].get(d["taxonomy"]["maturity"], d["taxonomy"]["maturity"])
    out = [f"## {r['title']}\n"]
    if not row:
        out.append("> ⚠ Traduction en attente : contenu affiché en anglais.\n")
    out += [f"- **URL** : {r['url']}\n- **Éditeur** : {r['source']} ({d['publisher']}) | **Langue** : {FR['lang'].get(r['lang'], r['lang'])} | "
            f"**Date** : {fdate(r['published'], '?')} | **Fraîcheur** : {FR['recency'][recency(r['published'])]}\n"
            f"- **Type de source** : {FR['source_type'][r['source_type']]} | **Fiabilité a priori** : {d['reliability_prior']}/5 | "
            f"**Relecture** : {FR['review'][r['review']]}{' | **Réf.** : ' + r['ref'] if r['ref'] else ''}\n"
            f"- **Texte analysé** : {FR['text_kind'].get(r['text_kind'], r['text_kind'])}{' (tronqué)' if r['truncated'] else ''} | "
            f"**Citations vérifiées** : {r['quotes_ok']}/{r['quotes_total']}\n"
            f"- **Étiquettes** : {', '.join(d['tags'])} | **Taxonomie** : {t['theme']} > {t['sub_theme']} > {t['technology']} > {t['use_case']} > {mat}\n"
            + (_cmds(r["url"], True) if cmds else ""),
            "**Résumé**\n" + "\n".join(f"{i}. {l}" for i, l in enumerate(tr["summary_lines"], 1)) + "\n",
            f"**Enseignement** : {tr['insight']}\n\n**Action recommandée** : {tr['recommended_action']}\n",
            "**Affirmations clés**\n" + "\n".join(
                f"- [{FR['kind'][c['kind']]}] {'✓' if c['quote_verified'] else '✗ CITATION NON RETROUVÉE'} {tr['claims'][i]}\n  > {c['evidence_quote']}"
                for i, c in enumerate(d["key_claims"])) + "\n"]
    if d["cve_ids"]:
        out.append(f"**CVE** : vérifiés {d['cve_ids_verified']} | rejetés {d['cve_ids_rejected']}\n")
    out.append(f"**Notes de fiabilité** : {tr['reliability_notes']}\n\n---\n")
    return "\n".join(out), row is None


def _candidates_md(cands, fr: bool) -> str:
    if not cands:
        return ("## Nouveaux articles pertinents\n\nAucun nouvel article pertinent depuis ton dernier point de contrôle.\n\n---\n" if fr
                else "## New relevant articles\n\nNo new relevant article since your last checkpoint.\n\n---\n")
    out = ["## Nouveaux articles pertinents trouvés par la veille (sans fiche)\n" if fr else "## New relevant articles found by the watch (no sheet yet)\n",
           ("Pour en faire une fiche : demande-le moi, ou `uv run veille sheet --url '<lien>'`. Les liens Google Actualités ne sont pas citables : "
            "il faut retrouver l'article d'origine.\n") if fr else
           ("To draft a sheet: ask me, or run `uv run veille sheet --url '<link>'`. Google News links are not citable: find the original article.\n")]
    for r in cands:
        out.append(f"- [{r['score']}] {fdate(r['published'], '?')} | {r['source']} ({FR['source_type'][r['source_type']] if fr else r['source_type']}, {r['lang']}) | "
                   f"{r['title'][:130]}\n  {r['url']}")
    return "\n".join(out) + "\n\n---\n"


def render_views(con) -> str:
    """Write the status-split files in data/sheets/. Returns a one-line summary."""
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)
    groups = {st: _rows(con, st) for st in ("draft", "approved", "rejected")}
    cands = candidates(con)
    missing = 0
    def head(title_fr, title_en, n, fr):
        return f"# {title_fr if fr else title_en} ({n})\n"
    # --- English
    inbox_en = [head("", "To review", len(groups["draft"]), False),
                "> Everything here is waiting for your decision. Nothing in this file is approved.\n"]
    inbox_en += [_block_en(r, json.loads(r["sheet"]), cmds=True) for r in groups["draft"]] + [_candidates_md(cands, False)]
    (SHEETS_DIR / "a_relire.en.md").write_text("\n".join(inbox_en))
    (SHEETS_DIR / "approuvees.en.md").write_text("\n".join(
        [head("", "Approved sheets", len(groups["approved"]), False), "> Validated by the author: the report cites only these (refs S01, S02...).\n"]
        + [_block_en(r, json.loads(r["sheet"])) for r in sorted(groups["approved"], key=lambda r: r["ref"] or "")]))
    (SHEETS_DIR / "rejetees.en.md").write_text("\n".join(
        [head("", "Rejected sheets (archive)", len(groups["rejected"]), False), "> Kept for traceability only.\n"]
        + [_block_en(r, json.loads(r["sheet"])) for r in groups["rejected"]]))
    # --- French
    parts = {}
    for st in ("draft", "approved"):
        blocks = []
        for r in (sorted(groups[st], key=lambda r: r["ref"] or "") if st == "approved" else groups[st]):
            b, miss = _block_fr(con, r, json.loads(r["sheet"]), cmds=(st == "draft"))
            blocks.append(b); missing += miss
        parts[st] = blocks
    (SHEETS_DIR / "a_relire.fr.md").write_text("\n".join(
        [head("À relire", "", len(groups["draft"]), True), "> Tout ce qui est ici attend ta décision. Rien dans ce fichier n'est approuvé. "
         "Version française de lecture : la référence est `a_relire.en.md`.\n"] + parts["draft"] + [_candidates_md(cands, True)]))
    (SHEETS_DIR / "approuvees.fr.md").write_text("\n".join(
        [head("Fiches approuvées", "", len(groups["approved"]), True), "> Validées par toi : le rapport ne cite que celles-ci (réf. S01, S02…).\n"] + parts["approved"]))
    (SHEETS_DIR / "LISEZ-MOI.md").write_text(
        "# Fiches source : où lire quoi\n\n"
        f"| Fichier | Contenu | Nombre |\n|---|---|---|\n"
        f"| `a_relire.fr.md` (et `.en.md`) | **ce que tu n'as pas encore traité** : fiches en brouillon + nouveaux articles pertinents | {len(groups['draft'])} fiches, {len(cands)} articles |\n"
        f"| `approuvees.fr.md` (et `.en.md`) | ce que tu as validé (cité dans le rapport) | {len(groups['approved'])} |\n"
        f"| `rejetees.en.md` | archive des rejets | {len(groups['rejected'])} |\n\n"
        "Après avoir relu `a_relire`, décide avec les commandes affichées sous chaque fiche (`approved` ou `rejected`) : la fiche change de fichier toute seule.\n"
        "Quand tu as fini de trier, lance `uv run veille checkpoint` : seuls les articles trouvés **après** ce moment apparaîtront comme nouveaux.\n")
    return f"views rendered in data/sheets/ (to review {len(groups['draft'])}, approved {len(groups['approved'])}, rejected {len(groups['rejected'])}, new articles {len(cands)}; {missing} awaiting translation)"


def render_all(con, use_api: bool = True) -> str:
    """Re-render every view; translate what is missing (needs the API key) unless use_api is False."""
    client = None
    if use_api:
        try:
            import anthropic
            from . import sheets as S
            S.load_env()
            client = anthropic.Anthropic()
        except SystemExit:
            client = None
    n, cost = update_translations(con, client)
    return f"{render_views(con)}; {n} translated now (${cost:.3f})"
