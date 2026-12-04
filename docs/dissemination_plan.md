# Dissemination plan (Phase 4)

Status legend: IMPLEMENTED = produced by the running system today. PLANNED = how the fictional company would use it;
not automated here (no e-mail or chat integration has been built).

## Recipients and needs

| Recipient | Need | Gets |
|---|---|---|
| Security team lead (CISO office) | Decide on controls, track exposure of the AI tools in use | weekly bulletin, alerts |
| Head of engineering | Know what changes for developers and what must be patched | weekly bulletin (sections 1 to 3) |
| Developers / platform team | Act on a concrete advisory (update a tool, disable a plugin) | alert block of the bulletin |
| Management (occasional) | Understand the risk and the decision requested | executive summary of the final report |

## Cadence and channels

| What | Cadence | Channel | Status |
|---|---|---|---|
| Collection | every 3 hours (Europe/Paris, minute 43) | GitLab CI schedule | IMPLEMENTED |
| Weekly bulletin | rewritten at each run, one archived copy per ISO week (data/digests/YYYY-Www.md) | file in the repository | IMPLEMENTED |
| Bulletin sent to recipients | weekly, Monday morning | e-mail to the security team, link in the team chat channel | PLANNED |
| Alert | as soon as an alert criterion is met | same bulletin block, plus a message in the security channel | block IMPLEMENTED, push message PLANNED |
| Monthly review | monthly | 30-minute meeting: decisions, sources to add or drop | PLANNED |

## Alert criteria (config/watchlist.yaml, applied by code in src/veille/digest.py)

An item becomes an ALERT only if all of the following hold:
1. it is relevant (an AI-tooling term and a risk term in the FR/EN matrix);
2. its source is primary (CERT, public agency, vulnerability database, vendor advisory);
3. it is published in the bulletin window (7 days);
4. it is a security advisory (CVE, GHSA, CERT-FR or CISA notice, or the word "advisory");
5. a company asset appears in its title: GitHub Copilot, Cursor, Claude Code, Claude Desktop, or an official MCP SDK.

Primary advisories about third-party components (for example an MCP server for a niche tool) and research papers are
listed in "Security advisories to follow", not as alerts, to avoid alert fatigue. Observed on the first full week
(12 to 19 October 2026): 50 relevant items, 6 alerts, 11 advisories to follow.

## Bulletin format

Sections: 1 at a glance; 2 alerts (title, source and reliability, why it matters, suggested action, matched terms);
3 advisories to follow; 4 priority reading; 5 French-language watch; 6 system health (runs, errors, items fetched and new
per collector). The bulletin is generated without any AI model call. When a source sheet exists for an alert, its
"insight" and "recommended action" are reused; otherwise a generic action line is shown.

## Example alert message (from real data of 19 October 2026; content from the verified sheet S-GHSA-pq7j-f95f-qfcv)

> **Subject: [ALERT] Claude Code plugin installation can be bypassed (GHSA-pq7j-f95f-qfcv, High, CVSS v4 7.5)**
>
> **What happened.** The plugin installation flow of Claude Code and Claude Desktop checked out a pinned commit SHA
> without verifying that the resulting HEAD matched it. An attacker controlling a plugin's upstream repository could
> create a branch named like the pinned 40-character SHA and get attacker-controlled code installed despite the pin.
> Exploitation requires a user to install a malicious plugin and a git host that permits SHA-shaped branch names.
>
> **Why it matters to us.** Developers install plugins from third-party marketplaces on machines that hold source code
> and credentials. A reviewed hash did not guarantee reviewed code.
>
> **Action (owner: platform team, within 48 h).** Check that all Claude Code and Claude Desktop installations are on the
> fixed version, especially manual-update users. List plugins installed from third-party repositories and verify that the
> checked-out HEAD matches the intended SHA. Add plugin sources to the supply-chain review.
>
> **Source.** GitHub Advisory Database, 2026-10-15, https://github.com/advisories/GHSA-pq7j-f95f-qfcv (primary source,
> reliability 5/5). Fix status: fixed according to the advisory; confirm the exact fixed version in the vendor release notes.
