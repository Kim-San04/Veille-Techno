"""Watch bulletin (phase 4: dissemination). Deterministic, no LLM call: it only re-uses collected data and approved/draft sheets.

Audience: security team lead and head of engineering of the (fictional) company. Cadence: weekly bulletin, plus an alert
block as soon as an alert criterion is met. Alert criteria (all must hold, see config/watchlist.yaml): relevant article, primary source, published in the
window, a security advisory, and a company asset (Copilot, Cursor, Claude Code, official MCP SDKs) in its title.
"""
import json
import re
import yaml
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .fmt import d as fdate

ALERT_SCORE = 8
OUT = Path(__file__).resolve().parents[2] / "data"
WATCHLIST = yaml.safe_load((Path(__file__).resolve().parents[2] / "config" / "watchlist.yaml").read_text())


def is_alert(r) -> bool:
    title = r["title"]
    asset = any(re.search(a, title, re.I) for a in WATCHLIST["alert_assets"])
    advisory = any(re.search(m, f"{title} {r['url']}", re.I) for m in WATCHLIST["advisory_markers"]) or r["source"] in (
        "CERT-FR", "CISA advisories", "NCSC UK", "cert.cyber.gouv.fr")
    return r["relevant"] == 1 and r["source_type"] == "primary" and asset and advisory


def _when(r) -> datetime | None:
    """Publication date only. Items without one are NOT treated as fresh (archive posts would look new)."""
    v = r["published"]
    if not v:
        return None
    try:
        t = datetime.fromisoformat(v.replace("Z", "+00:00"))
        return (t.replace(tzinfo=timezone.utc) if t.tzinfo is None else t).astimezone(timezone.utc)   # naive = UTC
    except Exception:
        return None


def _insight(con, url) -> tuple[str, str] | None:
    r = con.execute("SELECT sheet FROM sheets WHERE url=?", (url,)).fetchone()
    if not r:
        return None
    d = json.loads(r["sheet"])
    return d["insight"], d["recommended_action"]


def health(con, days: int = 7) -> list[dict]:
    """Per-collector view of the real collection activity (evidence that the watch actually runs)."""
    since = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    out = []
    for r in con.execute(
        "SELECT collector, COUNT(*) runs, SUM(error IS NOT NULL) errors, SUM(COALESCE(fetched,0)) fetched, "
        "SUM(inserted) new, MAX(CASE WHEN error IS NULL THEN started_at END) last_ok "
        "FROM runs WHERE started_at >= ? GROUP BY collector ORDER BY collector", (since,)):
        out.append(dict(r))
    return out


def build(con, days: int = 7) -> str:
    now = datetime.now(timezone.utc)
    start = now - timedelta(days=days)
    rows = [r for r in con.execute("SELECT * FROM articles WHERE relevant=1") if (w := _when(r)) and w >= start]
    rows.sort(key=lambda r: (r["score"], r["reliability"]), reverse=True)
    alerts = [r for r in rows if is_alert(r)]
    follow = [r for r in rows if r not in alerts and r["source_type"] == "primary" and r["score"] >= ALERT_SCORE]
    rest = [r for r in rows if r not in alerts and r not in follow]
    undated = con.execute("SELECT COUNT(*) FROM articles WHERE relevant=1 AND published IS NULL").fetchone()[0]
    total = con.execute("SELECT COUNT(*) FROM seen").fetchone()[0] or con.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
    sheets = con.execute("SELECT COUNT(*) FROM sheets").fetchone()[0]
    L = [f"# Watch bulletin: AI coding agents and MCP security",
         f"*Period: {start:%d/%m/%Y} to {now:%d/%m/%Y} (UTC). Audience: security team lead, head of engineering. "
         f"Generated automatically from the collection database; no AI model is called to produce this file.*\n",
         "## 1. At a glance",
         f"- {len(rows)} relevant items in the period ({sum(r['lang']=='fr' for r in rows)} French, "
         f"{sum(r['lang']=='en' for r in rows)} English); {len(alerts)} alert(s), {len(follow)} advisory(ies) to follow; "
         f"{total} distinct articles seen since the start, {sheets} source sheets drafted. "
         f"{undated} relevant archive items carry no publication date and are excluded from this bulletin.\n"]
    L.append("## 2. Alerts (primary advisory touching a company asset)")
    if not alerts:
        L.append("No alert in the period.\n")
    for r in alerts[:8]:
        ins = _insight(con, r["url"])
        L += [f"**[ALERT] {r['title'][:110]}**",
              f"- Source: {r['source']} ({r['source_type']}, reliability {r['reliability']}/5), {(_when(r) or now):%d/%m/%Y}, <{r['url']}>",
              f"- Why it matters: {ins[0] if ins else (r['summary'] or '')[:280]}",
              f"- Suggested action: {ins[1] if ins else 'Check whether the affected component is in use (inventory), apply the vendor fix or mitigation, and review exposure.'}",
              f"- Matched terms: {r['matched']}\n"]
    L.append("## 3. Security advisories to follow (third-party components, primary sources)")
    for r in follow[:8]:
        L.append(f"- {r['title'][:110]} ({r['source']}, {(_when(r) or now):%d/%m/%Y}) <{r['url']}>")
    if not follow:
        L.append("- None this period.")
    L.append("\n## 4. Priority reading (other relevant items)")
    for r in rest[:6]:
        L.append(f"- [{r['lang'].upper()}] {r['title'][:110]} ({r['source']}, {r['source_type']}) <{r['url']}>")
    fr = [r for r in rows if r["lang"] == "fr"][:5]
    L.append("\n## 5. French-language watch")
    L += [f"- {r['title'][:110]} ({r['source']}) <{r['url']}>" for r in fr] or ["- Nothing relevant this period."]
    L.append("\n## 6. System health (last %d days)\n\n| Collector | Runs | Errors | Fetched | New | Last success (DD/MM/YYYY HH:MM, UTC) |\n|---|---|---|---|---|---|" % days)
    for h in health(con, days):
        L.append(f"| {h['collector']} | {h['runs']} | {h['errors']} | {h['fetched']} | {h['new'] if h['new'] is not None else 'n/a'} | {(fdate(h['last_ok']) + ' ' + h['last_ok'][11:16]) if h['last_ok'] else '-'} |")
    L.append("\nSilent or failing collectors are reviewed at the weekly maintenance step (see docs/maintenance.md).")
    return "\n".join(L) + "\n"


def write(con, days: int = 7) -> Path:
    text = build(con, days)
    OUT.mkdir(exist_ok=True)
    (OUT / "digests").mkdir(exist_ok=True)
    now = datetime.now(timezone.utc)
    (OUT / "digest.md").write_text(text)
    iso = now.isocalendar()
    (OUT / "digests" / f"{iso.year}-W{iso.week:02d}.md").write_text(text)   # one archived bulletin per ISO week
    return OUT / "digest.md"
