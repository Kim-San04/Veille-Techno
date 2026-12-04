# Capitalisation and continuous improvement (Phase 5)

## What is kept, and where

| Asset | Location | Role |
|---|---|---|
| Collected relevant items | data/relevant.jsonl (diff-friendly, versioned) | archive of what was seen, with source, date, score, matched terms |
| Source sheets | data/sheets.jsonl, readable in data/sheets/ (a_relire, approuvees, rejetees; French and English) | qualified information with verified quotes and review status |
| Evidence snapshots | data/evidence/*.txt, SHA-256 and quote re-check in each sheet's "evidence" list | proof of what the source said when it was read |
| Collection history | data/runs.jsonl (last 30 days) | proof the collection really ran, per collector |
| Weekly bulletins | data/digests/YYYY-Www.md | what was disseminated and when |
| Decisions and changes | docs/adjustment_log.md | why each source, rule or tool was added, changed or dropped |
| Prompt log | data/prompt_log.jsonl | each AI-assisted step: date, objective, model, cost, outcome, human validation |
| References | data/bibliography.md (approved sheets only) | traceable citations with consultation date |

The repository is private on purpose: evidence snapshots contain copies of third-party text kept for verification only.
The version history of the repository is the knowledge archive; nothing is deleted when a source is dropped.

## Weekly maintenance routine (about 30 minutes)

1. Read section 6 "System health" of the latest bulletin. A collector with errors, or with no new item for 14 days, is
   checked (feed moved, site blocking, query too narrow). Example already handled: CERT-FR moved to a new domain.
2. Read the alerts and advisories to follow; decide who must act.
3. Open data/sheets/a_relire.fr.md: it holds only what is not decided yet (draft sheets and new relevant articles found since the last checkpoint). Approve or reject sheets with the commands shown under each one, then run the checkpoint command so that only newer finds appear next time. Review new source sheets: approve or reject them (only approved sheets feed the bibliography and the evidence matrix).
   Reject off-topic items; if the same kind of noise recurs, tighten config/keywords.yaml and run the rescore command.
3b. French reading copy: run the pending command; when sheets are listed, have them translated in a Claude Code session
   (no paid API call) and store the result with the import-translations command. Rendering is automatic afterwards.
4. Run the evidence command for newly approved sheets (add the archive option to also request a public archive copy).
5. Record every change of sources, keywords, thresholds or tooling in docs/adjustment_log.md with its reason.
6. Check expiry dates: the repository push token expires on 10 November 2026.

## Continuous improvement rules

- A source is added when a gap is observed (for example no French primary source) and dropped when it fails repeatedly or
  stays silent without reason; both are logged.
- A keyword is added when a relevant item was missed, and removed when it produces repeated false positives.
- An alert criterion is changed only after looking at what the previous week produced (alerts were reduced from 16 to 6 per
  week by tying them to company assets).
- Any AI-assisted output is a draft: quotes are machine-checked against the source text, and a human approves the sheet.

## Handover at the end of the watch

Freeze the collection (disable the pipeline schedule), keep the repository as the archive, and list open questions in the
final report's outlook section (sources to keep watching, technologies to add to the watchlist).
