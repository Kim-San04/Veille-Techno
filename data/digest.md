# Watch bulletin: AI coding agents and MCP security
*Period: 03/11/2026 to 10/11/2026 (UTC). Audience: security team lead, head of engineering. Generated automatically from the collection database; no AI model is called to produce this file.*

## 1. At a glance
- 47 relevant items in the period (15 French, 32 English); 6 alert(s), 16 advisory(ies) to follow; 6379 distinct articles seen since the start, 64 source sheets drafted. 1 relevant archive items carry no publication date and are excluded from this bulletin.

## 2. Alerts (primary advisory touching a company asset)
**[ALERT] CVE-2026-88968: Claude Code is an agentic coding tool. Prior to 2.1.251, the Edit tool validates a target usin**
- Source: NVD (CVE) (primary, reliability 5/5), 03/11/2026, <https://nvd.nist.gov/vuln/detail/CVE-2026-88968>
- Why it matters: The flaw lets code confined to the Bash sandbox influence a privileged, unsandboxed component (the Edit tool) through a time-of-check/time-of-use race. This undermines the sandbox boundary that development teams rely on when agents process untrusted repositories or dependencies. The attack precondition (running untrusted code, such as a malicious repo or dependency script) is a realistic scenario for AI coding agents.
- Suggested action: Upgrade Claude Code to version 2.1.251 or later on all developer machines, especially macOS. Until then, avoid running the agent on untrusted repositories or dependencies. Inventory installed versions and treat third-party repos and dependency scripts as hostile input.
- Matched terms: agentic, claude code, cve-20\d\d-\d+, sandbox, malicious

**[ALERT] CVE-2026-111769: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementatio**
- Source: NVD (CVE) (primary, reliability 5/5), 05/11/2026, <https://nvd.nist.gov/vuln/detail/CVE-2026-111769>
- Why it matters: AI coding agents commonly connect to remote MCP servers over HTTP using API keys and OAuth. A malicious or compromised MCP or authorization server could redirect the client and harvest credentials, session IDs and OAuth secrets, enabling account or session takeover. Client-side SDK versions in agent tooling therefore matter as much as server trust.
- Suggested action: Inventory projects and agent tools that use @modelcontextprotocol/sdk or @modelcontextprotocol/client; upgrade to sdk 1.32.0 or client 2.3.0 or later; do not re-enable unrestricted redirect following; rotate API keys, refresh tokens and client secrets that may have been sent to untrusted or redirecting servers.
- Matched terms: mcp, model context protocol, cve-20\d\d-\d+, malicious

**[ALERT] GHSA-5xjx-9qx6-jcrv: Claude Code: TOCTOU Race in Edit Tool Allows File Writes Outside the Workspace**
- Source: GitHub Advisories (primary, reliability 5/5), 09/11/2026, <https://github.com/advisories/GHSA-5xjx-9qx6-jcrv>
- Why it matters: Claude Code validated Edit tool targets using point-in-time pathname and symlink resolution that was not bound to the underlying directory inodes or file descriptors. On macOS, a process running inside Claude Code's Bash sandbox could exploit the resulting time-of-check to time-o
- Suggested action: Check whether the affected component is in use (inventory), apply the vendor fix or mitigation, and review exposure.
- Matched terms: claude code, sandbox, malicious

**[ALERT] CVE-2026-111770: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementatio**
- Source: NVD (CVE) (primary, reliability 5/5), 05/11/2026, <https://nvd.nist.gov/vuln/detail/CVE-2026-111770>
- Why it matters: Teams building or running MCP servers, including those used by AI coding agents, may leak one user's tool results or notifications to another if the server or transport is created once at startup. This is an application-architecture flaw, not just a library bug, so patching alone is insufficient. Responses may contain code, secrets or repository data, so cross-client exposure is a confidentiality risk in multi-user deployments.
- Suggested action: Inventory MCP servers built with @modelcontextprotocol/server 2.0.0 to 2.2.x that are exposed over HTTP. Check whether the server or transport is built once at startup. Refactor to create a server and transport per request or session, then upgrade to 2.3.0 or later and test that reused instances fail as expected. Review logs for possible cross-client exposure.
- Matched terms: mcp, model context protocol, cve-20\d\d-\d+

**[ALERT] CVE-2026-111771: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementatio**
- Source: NVD (CVE) (primary, reliability 5/5), 05/11/2026, <https://nvd.nist.gov/vuln/detail/CVE-2026-111771>
- Why it matters: Teams building or deploying MCP servers with the TypeScript SDK may accept tokens meant for other services (confused-deputy style). An attacker holding a token for any sibling service could gain the access an authenticated MCP caller has, which matters when AI coding agents use MCP servers with access to code, secrets or tooling. Merely upgrading does not fix the problem, so a false sense of security is possible.
- Suggested action: Inventory MCP servers using the affected @modelcontextprotocol packages, upgrade to the fixed versions, and explicitly enable audience validation while supplying the expected token audience together. Alternatively or additionally, validate aud inside verifyAccessToken(). Test in staging, since enabling only the expected audience check makes every request return HTTP 401.
- Matched terms: mcp, model context protocol, cve-20\d\d-\d+

**[ALERT] CVE-2026-111768: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementatio**
- Source: NVD (CVE) (primary, reliability 5/5), 05/11/2026, <https://nvd.nist.gov/vuln/detail/CVE-2026-111768>
- Why it matters: Development teams building or running MCP servers for AI coding agents may expose HTTP endpoints that an unauthenticated client can crash with one small request. Tools taking arrays or records are most at risk. Upgrading alone does not protect them, because the new validation bound has to be configured explicitly, so a patched-but-unconfigured server stays vulnerable.
- Suggested action: Inventory MCP servers built on @modelcontextprotocol/sdk or @modelcontextprotocol/server that use HTTP transport. Upgrade to sdk 1.32.0 or server 2.3.0 or later. Configure both a tool-input element bound and a suitable request body size limit. Prioritise tools that accept arrays or records, and check whether authentication happens before SDK processing.
- Matched terms: model context protocol, cve-20\d\d-\d+

## 3. Security advisories to follow (third-party components, primary sources)
- Agents of Chaos: A Systematization of Knowledge (SoK) on Malicious Attacks on Agentic AI Systems (arXiv cs.CR, 07/11/2026) <https://arxiv.org/abs/2611.10843v1>
- CVE-2026-123272: Mark3labs mcp-go before v1.2.1 contains an improper validation vulnerability in OAuthHandler. (NVD (CVE), 05/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123272>
- CVE-2026-121576: Incorrect Privilege Assignment vulnerability in AtlasAiDev MCP Server for WordPress ai-workfl (NVD (CVE), 09/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-121576>
- CVE-2026-123271: ChatCLI before v1.215.2 contains an improper validation vulnerability in the MCP OAuth login  (NVD (CVE), 05/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123271>
- CVE-2026-123498: Vikunja veans before 2.7.1 contains a prompt injection vulnerability that allows project memb (NVD (CVE), 08/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123498>
- CVE-2026-123809: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.0.0, the create (NVD (CVE), 09/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123809>
- CVE-2026-123812: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 1.8.7, the create (NVD (CVE), 09/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123812>
- CVE-2026-123810: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.1.1, several re (NVD (CVE), 09/11/2026) <https://nvd.nist.gov/vuln/detail/CVE-2026-123810>

## 4. Priority reading (other relevant items)
- [FR] Comment utiliser GitHub Copilot pour créer de scripts PowerShell (LeMagIT, tertiary) <https://www.lemagit.fr/conseil/Comment-utiliser-GitHub-Copilot-pour-creer-de-scripts-PowerShell>
- [FR] Failles Linux et agents IA de sécurité : le RGPD vous oblige à corriger plus vite - dpo partage (GN · dpo partage, tertiary) <https://news.google.com/rss/articles/CBMiqwFBVV95cUxNY3BGVHprS1IzVnlwNHM4cVNrNFlnNkpxME43ZUlIS3NHdnk5cGZUUTJodkJ4Smd0V2ZtZjYyemMwYnd4cG5KMEwyM0hnWWJURXl0ZXNiZVpjSTRxV0dYSXFuVnVZZmJuMHBuZVpwN0tiR2ppb0txbTJ3bTZkU282TkF1RDNHRmZESTI3S25GbW9kMzIzN3g3VDV3OWxuN3lYekR4SnFaRm5iVXc?oc=5>
- [EN] Researchers Uncover Prompt Adware Hidden in OpenAI Codex Jailbreak Toolkit (The Hacker News, tertiary) <https://thehackernews.com/2026/11/researchers-uncover-prompt-adware.html>
- [EN] GHSA-447x-qqwf-m7xq: tsParticles: Unbounded HTTP Request Body Buffering in @tsparticles/mcp-server Leads to Re (GitHub Advisories, primary) <https://github.com/advisories/GHSA-447x-qqwf-m7xq>
- [EN] GHSA-64vx-6h2c-rjh7: Banks: Unsafe importlib.import_module of attacker-controlled Tool.import_path in Completi (GitHub Advisories, primary) <https://github.com/advisories/GHSA-64vx-6h2c-rjh7>
- [EN] GHSA-vvr2-h2jp-838m: Code Graph RAG: MCP paginated read_file path traversal / arbitrary file read (GitHub Advisories, primary) <https://github.com/advisories/GHSA-vvr2-h2jp-838m>

## 5. French-language watch
- Comment utiliser GitHub Copilot pour créer de scripts PowerShell (LeMagIT) <https://www.lemagit.fr/conseil/Comment-utiliser-GitHub-Copilot-pour-creer-de-scripts-PowerShell>
- Failles Linux et agents IA de sécurité : le RGPD vous oblige à corriger plus vite - dpo partage (GN · dpo partage) <https://news.google.com/rss/articles/CBMiqwFBVV95cUxNY3BGVHprS1IzVnlwNHM4cVNrNFlnNkpxME43ZUlIS3NHdnk5cGZUUTJodkJ4Smd0V2ZtZjYyemMwYnd4cG5KMEwyM0hnWWJURXl0ZXNiZVpjSTRxV0dYSXFuVnVZZmJuMHBuZVpwN0tiR2ppb0txbTJ3bTZkU282TkF1RDNHRmZESTI3S25GbW9kMzIzN3g3VDV3OWxuN3lYekR4SnFaRm5iVXc?oc=5>
- ZD Tech : Cybersécurité : comment des agents IA contournent vos pare-feux pour 50 dollars (ZDNet FR) <https://www.zdnet.fr/actualites/zd-tech-cybersecurite-comment-des-agents-ia-contournent-vos-pare-feux-pour-50-dollars-506827.htm#xtor=RSS-1>
- Le NYTimes attaque Brave pour ses accords avec les entreprises d’IA et son option anti-paywall (Next.ink) <https://next.ink/265628/le-nytimes-attaque-brave-pour-ses-accords-avec-les-entreprises-dia-et-son-option-anti-paywall/>
- Oui, l’IA agentique accélère le passage à Rust, mais attention aux déconvenues (LeMagIT) <https://www.lemagit.fr/actualites/366653933/Oui-lIA-agentique-accelere-le-passage-a-Rust-mais-attention-aux-deconvenues>

## 6. System health (last 7 days)

| Collector | Runs | Errors | Fetched | New | Last success (DD/MM/YYYY HH:MM, UTC) |
|---|---|---|---|---|---|
| BleepingComputer | 55 | 9 | 690 | 55 | 10/11/2026 06:08 |
| CERT-FR | 55 | 0 | 2200 | 47 | 10/11/2026 06:08 |
| CERT-FR CTI | 55 | 0 | 2200 | 0 | 10/11/2026 06:08 |
| CISA advisories | 55 | 10 | 1350 | 7 | 10/11/2026 06:08 |
| CNIL | 55 | 0 | 550 | 6 | 10/11/2026 06:08 |
| Developpez.com | 55 | 7 | 940 | 73 | 10/11/2026 06:08 |
| Embrace The Red | 55 | 0 | 12815 | 0 | 10/11/2026 06:08 |
| GitHub blog security | 55 | 0 | 550 | 0 | 10/11/2026 06:08 |
| Korben | 55 | 0 | 783 | 17 | 10/11/2026 06:08 |
| Le Monde Informatique | 55 | 0 | 780 | 6 | 10/11/2026 06:08 |
| LeMagIT | 55 | 0 | 1100 | 30 | 10/11/2026 06:08 |
| LinuxFr | 55 | 0 | 825 | 6 | 10/11/2026 06:08 |
| NCSC UK | 55 | 0 | 1100 | 0 | 10/11/2026 06:08 |
| Next.ink | 55 | 0 | 2750 | 63 | 10/11/2026 06:08 |
| Numerama | 55 | 0 | 825 | 159 | 10/11/2026 06:08 |
| OWASP GenAI | 55 | 0 | 550 | 0 | 10/11/2026 06:08 |
| Silicon.fr | 55 | 0 | 2750 | 24 | 10/11/2026 06:08 |
| Simon Willison | 55 | 0 | 1650 | 16 | 10/11/2026 06:08 |
| Snyk | 55 | 0 | 7634 | 2 | 10/11/2026 06:08 |
| The Hacker News | 55 | 0 | 2750 | 54 | 10/11/2026 06:08 |
| Trail of Bits | 55 | 0 | 1100 | 2 | 10/11/2026 06:08 |
| Unit 42 | 55 | 0 | 825 | 1 | 10/11/2026 06:08 |
| Wiz | 55 | 0 | 39383 | 2 | 10/11/2026 06:08 |
| ZDNet FR | 55 | 0 | 2750 | 102 | 10/11/2026 06:08 |
| Zataz | 55 | 0 | 550 | 12 | 10/11/2026 06:08 |
| arxiv | 55 | 3 | 4628 | 13 | 10/11/2026 03:10 |
| ghsa | 55 | 0 | 590 | 13 | 10/11/2026 06:10 |
| gnews | 55 | 1 | 4051 | 52 | 10/11/2026 06:10 |
| hn | 55 | 0 | 19 | 2 | 10/11/2026 06:10 |
| nvd | 55 | 4 | 985 | 32 | 10/11/2026 06:09 |

Silent or failing collectors are reviewed at the weekly maintenance step (see docs/maintenance.md).
