# Framing of the watch report (validated 2026-10-19, updated after the teacher's adjusted subject)

Requirements: "Sujet - Dossier de Veille Technologique - Ajusté.pdf" (supersedes "Sujet final Veille Cybersecurite
Individuel.pdf"). Individual file, fully in English, FR and EN sources, no oral presentation.
Weighting: 50 % method and watch system (Volet A) / 50 % results (Volet B).
Length: 10 to 15 pages excluding bibliography and appendices, roughly half for each part.

## Watch question (decision-oriented)

Should a French mid-sized SaaS software company let AI coding agents and MCP servers operate on its source code,
CI/CD pipelines and cloud environments, and under which prioritised controls, given what the recent evidence
actually establishes?

## Organisation (fictional, no confidential data)

- French software publisher (SaaS), about 200 developers, about 600 employees.
- Besides the SaaS product, it installs, operates, administers and maintains customers' environments (managed
  hosting and maintenance).
- Developers use agentic coding assistants (GitHub Copilot, Cursor, Claude Code); a few internal MCP servers are
  connected to Git repositories, the ticketing system and cloud consoles.
- Critical assets: source code, CI/CD secrets, customer-facing production environments, customer data.

## NIS2 scoping: verified against the official text (Directive (EU) 2022/2555, OJ L 333, 27.12.2022)

Source: Docs/sources/CELEX_32022L2555_EN_TXT.pdf, sheet in data/sheets/approuvees.en.md. Confirmed:
- Annex I, sector 8 "Digital infrastructure" lists "Cloud computing service providers"; sector 9 "ICT service
  management (business-to-business)" lists "Managed service providers".
- Article 6(30) defines a cloud computing service; recital (33) states that the service models of cloud computing
  include IaaS, PaaS, SaaS and NaaS. So a multi-tenant SaaS platform falls under sector 8 (route B, now supported by the text).
- Article 6(39) defines a managed service provider (installation, management, operation or maintenance of ICT
  products, networks, infrastructure, applications, by assistance or active administration). Route A holds too.
- Article 2(1): applies to entities of Annex I or II types that are medium-sized or exceed the medium-size ceilings.
- Article 3(1)(a): Annex I entities exceeding the medium-size ceilings are essential entities; Article 3(2): other
  entities are important entities.
Not yet verified (do not state as fact): the actual size thresholds (Recommendation 2003/361/EC, Article 2), so the
"about 600 employees means essential entity" step is a reasoning to confirm; the French transposition status.

French legal status (secondary sources only so far, to confirm on primary ones): as of 19 October 2026 France had not
transposed NIS2 (the "loi Résilience" was not adopted; the Assemblée nationale agenda item of 7 October was withdrawn
on 6 October; the European Commission referred France to the Court of Justice on 8 July 2026). Some online guides
present the law as already adopted: a divergence between sources to report. To confirm on: Assemblée nationale
legislative file; Commission or CJEU publication.

## Period observed

Active watch: 19 October to 9 November 2026. Baseline events from 2025 to October 2026 are background evidence.

## Working hypotheses (to confirm OR refute with evidence, never assumed)

- H1: indirect prompt injection is the most realistic attack vector against coding agents.
- H2: third-party components (MCP servers, plugins, packages suggested by the model) are the weakest link.
- H3: available controls (sandboxing, least privilege, human approval) reduce the risk, but vendor defaults are not
  sufficient alone.
- Divergence to test: French institutional sources (ANSSI, CNIL, CERT-FR) emphasise governance and compliance, English
  research and vendor sources emphasise concrete exploits. Do they lead to different recommendations?

## Report structure (suggested by the subject; any equivalent structure is accepted)

1 Executive summary | 2 Scope and watch objectives | 3 Watch methodology and operating system |
4 Dissemination and knowledge management | 5 Key findings and source comparison | 6 Cybersecurity impact assessment |
7 Prioritised recommendations and outlook | 8 References and appendices.

## Mapping the subject's expected deliverables to what exists in this project

| Expected element | Where it is |
|---|---|
| P1 watch question, plan, structured source list, FR/EN keywords | this file, config/sources.yaml, config/keywords.yaml |
| P2 operating schema, example queries/alerts, modifications and why | .gitlab-ci.yml, config/, docs/adjustment_log.md |
| P3 validation method, qualified and cross-checked example, classification, evidence preservation | sheets (quote checks), data/matrix.md, data/evidence/ (snapshots, SHA-256) |
| P4 dissemination plan and example message | docs/dissemination_plan.md, data/digest.md, data/digests/ |
| P5 capitalisation and continuous improvement | docs/maintenance.md, data/ archive, bibliography, adjustment log |
| R1 verified findings with FR/EN confrontation (one convergence, nuance or divergence) | data/matrix.md, to complete from approved sheets |
| R2 impacts, R3 prioritised recommendations with priority, actors, indicators | to write from approved sheets |
