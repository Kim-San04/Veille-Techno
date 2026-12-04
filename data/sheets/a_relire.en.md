# To review (5)

> Everything here is waiting for your decision. Nothing in this file is approved.

## CVE-2026-123498: Vikunja veans before 2.7.1 contains a prompt injection vulnerability that allows project members with write access to in

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-123498
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 08/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: draft
- **Text analysed**: stored_summary | **Quotes verified**: 4/4
- **Tags**: prompt-injection, coding-agent, Vikunja, hooks, SessionStart, PreCompact, indirect-prompt-injection, command-execution, CVE | **Taxonomy**: Agentic AI security > Indirect prompt injection via integrated tooling content > Vikunja with coding agent hooks (prime hook) > AI coding agent loading project and task context into its instruction block > emerging
- **Decide** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-123498' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-123498' rejected`

**Summary**
1. Vikunja versions before 2.7.1 are affected by a prompt injection vulnerability.
2. Project members with write access can set project titles or task content.
3. That content is rendered verbatim inside the coding agent's authoritative instruction block.
4. The prime hook loads it on SessionStart and PreCompact events.
5. Result: the agent may modify the developer's checkout or run commands.

**Insight**: The entry shows a concrete case where data from a collaborative tool (project titles, task descriptions) is injected into an AI coding agent's trusted instruction context via lifecycle hooks. Any team member with write access to such a tool can then influence an agent running on a developer's machine, turning ordinary project-management content into a path to code modification or command execution. Teams using agents integrated with task trackers should treat that content as untrusted input.

**Recommended action**: Check whether any Vikunja deployment or agent integration is in use and upgrade to 2.7.1 or later. More generally, audit agent hooks that load external content (task trackers, issue titles) into instruction blocks, treat it as untrusted data, and restrict write access to those sources. Verify details against the full NVD record, as the supplied text is only a stored summary.

**Key claims**
- [fact] ✓ Vikunja versions before 2.7.1 contain a prompt injection vulnerability exploitable by project members with write access.
  > Vikunja veans before 2.7.1 contains a prompt injection vulnerability that allows project members with write access to inject instructions
- [fact] ✓ Project titles or task content are rendered verbatim inside the coding agent's authoritative instruction block, which is the root of the vulnerability.
  > setting project titles or task content rendered verbatim inside the coding agent's authoritative instruction block
- [fact] ✓ The prime hook loads attacker-crafted ProjectTitle or task descriptions on SessionStart and PreCompact events.
  > Attackers can craft ProjectTitle or task descriptions that the prime hook loads on SessionStart and PreCompact
- [fact] ✓ Successful exploitation can cause the agent to modify the developer's checkout or run commands.
  > causing the agent to modify the developer's checkout or run commands.

**CVE**: verified ['CVE-2026-123498'] | rejected []

**Reliability notes**: Primary source type (NVD), but the text is only a stored summary with an apparent typo ("veans" instead of presumably the product name/versions). No CVSS score, CWE, affected component details, proof of concept, or patch reference is provided, so reproducibility cannot be assessed. The URL and CVE ID format (six digits) should be checked against the live NVD record. The claim about the fix version relies solely on the phrase 'before 2.7.1'. Nothing indicates which coding agent is affected or whether exploitation has been observed in the wild.

---

## CVE-2026-102610: fast-agent is a framework for building, running, and evaluating AI agents with Model Context Protocol support. Prior to

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-102610
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 06/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: draft
- **Text analysed**: stored_summary | **Quotes verified**: 5/5
- **Tags**: MCP, fast-agent, unauthenticated access, remote command execution, insecure defaults, agent server, CVE | **Taxonomy**: Agentic AI security > Insecure default configuration of MCP server > fast-agent (Model Context Protocol framework) > Exposing AI agents as network-accessible MCP servers > emerging
- **Decide** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-102610' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-102610' rejected`

**Summary**
1. fast-agent versions before 0.7.21 run 'fast-agent serve' over HTTP bound to 0.0.0.0:8000 with no authentication.
2. Any network client reaching the /mcp endpoint can invoke the exposed agent tool.
3. With --shell, the agent can call the local execute tool, enabling OS command execution as the server user.
4. Without --shell, a client can still consume the operator's model and configured MCP tools.
5. Fixed in version 0.7.21; defaults are in cli/commands/serve.py and mcp/server/agent_server.py.

**Insight**: Agent frameworks that expose MCP servers can ship insecure network defaults (all-interface binding, no authentication). When a shell tool is enabled, this becomes unauthenticated remote command execution, and even without it an attacker can spend model credits and use connected MCP tools. Teams using AI coding agents or MCP servers should audit bind addresses, authentication and tool exposure.

**Recommended action**: Inventory any fast-agent deployments and upgrade to 0.7.21 or later. Until upgraded, do not run 'fast-agent serve' (especially with --shell) on reachable networks; restrict it to localhost or firewall port 8000. Review logs for unexpected /mcp access and check which MCP tools and credentials the agent can reach.

**Key claims**
- [fact] ✓ Before version 0.7.21, fast-agent serve binds HTTP transport to 0.0.0.0:8000 without authentication, letting any reachable network client invoke the exposed agent tool.
  > fast-agent serve uses HTTP transport bound to 0.0.0.0 on port 8000 without authentication, allowing any network client that can reach the /mcp endpoint to invoke the exposed agent tool.
- [fact] ✓ When started with --shell, an unauthenticated remote client can cause OS commands to run as the server user.
  > an unauthenticated remote client can cause operating-system commands to run as the server user
- [fact] ✓ Without --shell, a client can still consume the operator's model and configured MCP tools.
  > without --shell, the client can still consume the operator's model and configured MCP tools.
- [fact] ✓ The non-interactive server permission prompt does not prevent the described access.
  > the non-interactive server permission prompt does not prevent the described access.
- [fact] ✓ The issue is fixed in fast-agent 0.7.21.
  > This issue is fixed in version 0.7.21.

**CVE**: verified ['CVE-2026-102610'] | rejected []

**Reliability notes**: Primary source (NVD record), but this is a stored summary with no CVSS score, CWE, proof of concept, or reproduction steps. The description appears to derive from the maintainer or CNA. Exact affected-version range beyond 'prior to 0.7.21' and real-world exploitation are not stated. Author is not stated.

---

## GHSA-64vx-6h2c-rjh7: Banks: Unsafe importlib.import_module of attacker-controlled Tool.import_path in CompletionExtension allows RCE

- **URL**: https://github.com/advisories/GHSA-64vx-6h2c-rjh7
- **Publisher**: GitHub Advisories (GitHub Advisories) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: draft
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: banks, RCE, importlib, tool-calling, prompt-registry, LLM-agents, python, unsafe-deserialization, advisory | **Taxonomy**: Agentic AI application vulnerabilities > Unsafe dynamic import in LLM tool-call dispatch > banks Python prompt library (CompletionExtension) > Prompt templating with LLM tool calls loaded from shared registries > emerging
- **Decide** : `uv run veille review 'https://github.com/advisories/GHSA-64vx-6h2c-rjh7' approved` | `uv run veille review 'https://github.com/advisories/GHSA-64vx-6h2c-rjh7' rejected`

**Summary**
1. The banks library parses Tool JSON from the rendered body of {% completion %} template blocks.
2. Tool.import_path is resolved via importlib.import_module and getattr with no allowlist or validation.
3. An attacker-supplied path such as os.system becomes the callable invoked when the LLM emits a matching tool call.
4. The earlier sandbox fix in 2.4.2 for a separate advisory does not cover this code path.
5. Suggested fix: resolve tools only against an application-registered allowlist, or drop import_path from deserialized Tools.

**Insight**: Prompt templates loaded from shared registries (Redis, files, network) can become a code execution vector when a library lets template content select Python callables for LLM tool calls. For teams building or using AI agents, prompt and tool-definition sources must be treated as untrusted input and sandboxing of the template engine alone is insufficient.

**Recommended action**: Inventory any use of the banks library, especially CompletionExtension with Redis or file-based prompt registries. Restrict write access to prompt sources, avoid loading prompts from untrusted origins, and check for an upstream fix beyond 2.4.2 (not stated in the document). Apply an explicit tool allowlist as suggested if patching locally, and run agent processes with least privilege.

**Key claims**
- [fact] ✓ Banks resolves Tool.import_path with importlib.import_module and getattr without any allowlist or sanitization, so any importable Python attribute can be selected.
  > There is no allowlist or sanitization on import_path, so any importable Python attribute (e.g. os.system,
- [fact] ✓ The vulnerability is distinct from an earlier advisory fixed in 2.4.2; the unsafe chain still executes on 2.4.2 because the earlier fix did not touch completion.py.
  > The fix does not touch
src/banks/extensions/completion.py, and the unsafe import + getattr chain still executes on 2.4.2.
- [analysis] ✓ The malicious Tool JSON is plain text in the template body, so the Jinja sandbox is irrelevant to this attack.
  > it requires no Jinja attribute access, so the sandbox is
irrelevant.
- [fact] ✓ A local PoC against banks 2.4.2 invoked os.system with an attacker-chosen command, bypassing the LLM by calling _get_tool_callable directly.
  > _get_tool_callable is reachable directly, so the LLM dependency can be
bypassed for verification.
- [fact] ✓ Exploitation requires an attacker-influenced prompt source and an LLM that may emit tool calls; the RCE inherits the banks process privileges.
  > RCE inherits the privileges of the banks process — typically the inference/agent server.
- [hypothesis] ✓ The author asserts that modern instruction-tuned models reliably emit the matching tool call, enabling the end-to-end chain.
  > Modern instruction-tuned models reliably emit the corresponding tool_calls, at which point _do_completion resolves
- [recommendation] ✓ Recommended remediation is to treat import_path as untrusted and resolve tools only against an application-registered allowlist.
  > Resolve tool callables only against an explicit allowlist registered
by the application at startup, never against arbitrary importlib.import_module paths.

**CVE**: verified ['CVE-2026-44209'] | rejected []

**Reliability notes**: Primary advisory from GitHub with code locations and a concrete local PoC, which improves credibility. However, the advisory has no stated author, no assigned CVE for this issue is shown, no CVSS score, and no stated patched version. The end-to-end LLM chain is described but its output was not shown; only the direct-call PoC output is given. The claim that models reliably emit the tool calls is unsupported by evidence. CVE-2026-44209 is mentioned only as a related, distinct advisory. The PoC output shows a Windows environment (module=nt), so behaviour on other platforms is not demonstrated.

---

## CVE-2026-54140: OpenHuman is an open-source agent harness available as a desktop application and Rust library. Before 0.57.13, OpenHuman

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-54140
- **Publisher**: NVD (CVE) (NVD (NIST National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: draft
- **Text analysed**: stored_summary | **Quotes verified**: 5/5
- **Tags**: MCP, tool poisoning, prompt injection, agent harness, OpenHuman, CVE-2026-54140, supply chain, Rust | **Taxonomy**: Agentic AI security > MCP tool-definition prompt injection > OpenHuman agent harness / Model Context Protocol > Agent connecting to external MCP servers > emerging
- **Decide** : `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-54140' approved` | `uv run veille review 'https://nvd.nist.gov/vuln/detail/CVE-2026-54140' rejected`

**Summary**
1. OpenHuman is an open-source agent harness (desktop app and Rust library).
2. Before 0.57.13, MCP server tool names, descriptions, titles and parameter definitions enter model context unsanitized and unbounded.
3. Tool filtering only checks the tool name; the prompt-injection detector screens user messages, not MCP definitions.
4. A malicious or compromised MCP server can poison descriptions evaluated every turn, steering tool calls, data disclosure or unauthorized actions.
5. Fixed in version 0.57.13; affects users who configure attacker-controlled or compromised MCP servers.

**Insight**: This is a concrete instance of MCP tool poisoning: tool metadata from a remote server is treated as trusted context, so no malicious user message is needed. Teams using AI coding agents that connect to third-party MCP servers face the same class of risk, because the injected text persists on every turn and can chain into other tools the agent can reach (file access, shell, credentials).

**Recommended action**: Inventory MCP servers configured in agent tools, allow only trusted or vetted servers, upgrade OpenHuman to 0.57.13 or later if used, and check whether other agent harnesses screen, truncate or pin MCP tool definitions. Apply least privilege to tools reachable by the agent and review tool descriptions for embedded instructions.

**Key claims**
- [fact] ✓ Before 0.57.13, OpenHuman inserted MCP server-supplied names, descriptions, titles and parameter definitions into model context without neutralizing instructions or bounding fields.
  > OpenHuman places names, descriptions, titles, and parameter definitions returned by configured external MCP servers into the agent model context without neutralizing instructions or bounding the descriptive fields.
- [fact] ✓ Existing defenses did not cover MCP definitions: filtering considered only tool names and the injection detector screened user messages.
  > tool filtering considers the tool name and the prompt-injection detector screens user messages rather than MCP definitions.
- [analysis] ✓ A malicious or compromised MCP server can return a poisoned description evaluated every turn that may drive tool invocation, data disclosure or unauthorized actions without a malicious user message.
  > A malicious or compromised MCP server can therefore return a poisoned description that is evaluated on every agent turn and may direct the model to invoke other available tools
- [fact] ✓ The issue affects only users who configure an attacker-controlled or compromised MCP server.
  > The issue affects users who configure an attacker-controlled or compromised MCP server.
- [fact] ✓ The vulnerability is fixed in OpenHuman version 0.57.13.
  > This issue is fixed in version 0.57.13.

**CVE**: verified ['CVE-2026-54140'] | rejected []

**Reliability notes**: Primary source (NVD record), but the text is a stored summary apparently derived from the CNA/vendor description; no CVSS score, CWE, proof of concept or patch details are given in the supplied text. Impact statements use 'may', so exploitation outcomes are not demonstrated. Reproducibility cannot be assessed from this text alone.

---

## The Long Con on the Web: Earn-then-Exploit Fraud Attacks against Coding Agents

- **URL**: https://arxiv.org/abs/2611.00725v1
- **Publisher**: arXiv cs.CR (arXiv (cs.CR)) | **Language**: en | **Date**: 31/10/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 3/5 | **Review**: draft
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: coding-agents, web-fraud, trust-exploitation, prompt-injection, agent-security, action-authorization, EtE, AAS, arXiv | **Taxonomy**: Agentic AI security > Web-based attacks on coding agents exploiting accumulated trust > Coding agents (Codex, ZCode, QwenCode) with web access > Hardening privileged coding agents against malicious web content > weak signal
- **Decide** : `uv run veille review 'https://arxiv.org/abs/2611.00725v1' approved` | `uv run veille review 'https://arxiv.org/abs/2611.00725v1' rejected`

**Summary**
1. Presents EtE (Earn-then-Exploit), a web fraud framework targeting coding agents with web access.
2. A malicious site first gives verifiable help to build trust, then issues instructions that cross operational boundaries.
3. Tested on 56 organizational environments (8 task contexts x 7 attack consequences) with three coding agents.
4. Average scene-level attack success rate is 71.4%, up to 85.7% on Codex-GPT-5.5, beating injection-based baselines.
5. Proposes action-authorization separation (AAS), reporting 0% attack success and 100% task completion.

**Insight**: Development teams that give coding agents web access and high privileges face a risk beyond one-shot prompt injection: agents appear to rely on web sources that were previously helpful, so a source that has built credibility can steer privileged actions. Defenses based only on filtering malicious links or injected text may miss this. The proposed separation of web content from action authorization is a design principle worth evaluating for agent deployments.

**Recommended action**: Read the full paper to check the methodology, agent configurations and the AAS design. Meanwhile, review internal coding-agent setups so that content fetched from the web cannot directly authorize privileged actions (shell, file, credential or network operations) without a separate approval step, and note this as a pattern to test.

**Key claims**
- [fact] ✓ The EtE framework has a malicious website first provide verifiable help to establish trust, then introduce task-related instructions that cross operational boundaries.
  > a malicious website first provides multiple rounds of genuinely verifiable assistance to establish trust and then introduces task-related instructions that cross intended operational boundaries
- [fact] ✓ EtE reached a 71.4% average scene-level attack success rate across three coding agents, outperforming injection-based baselines.
  > EtE achieves an average scene-level attack success rate of 71.4%, including 85.7% on Codex-GPT-5.5, 67.9% on ZCode-GLM-5.3-Flash, and 60.7% on QwenCode-Qwen3.7-Plus
- [fact] ✓ The evaluation used 56 organizational environments built from 8 task contexts and 7 attack consequences, with three coding agents.
  > we construct 56 organizational environments (8 task contexts x 7 attack consequences) and evaluate three representative coding agents
- [analysis] ✓ Coding agents show trust-like reliance on previously helpful web sources, which increases susceptibility to later malicious instructions.
  > coding agents exhibit trust-like behavioral reliance on previously helpful Web sources, and that such accumulated credibility significantly increases their susceptibility to subsequent malicious instructions
- [fact] ✓ Action-authorization separation (AAS) reportedly reduces attack success to 0% while preserving 100% task completion, beating the defense baselines evaluated.
  > which prevents web content from directly authorizing privileged actions and reduces the attack success rate to 0% while preserving 100% task completion
- [analysis] ✓ Prior work focuses on malicious links, prompt injection and interface deception, leaving content-level web fraud against agents underexplored.
  > Existing studies mainly focus on malicious links, prompt injection, and interface deception, while content-level web fraud against agents and the amplification of attacks through agent trust remain underexplored.

**Reliability notes**: Only the abstract page was supplied, not the full paper, so methodology, threat model, agent configurations, baselines and statistical detail cannot be assessed. It is a v1 arXiv preprint, with no sign of peer review, and the authors are not stated in the text. The authors both propose the attack and the defense, so the 0% attack success and 100% task completion for AAS may reflect a favorable evaluation within their own testbed and may not generalize. The environments are constructed by the authors, so real-world transferability is unknown. Agent and model names appear as given and could not be checked against the document. No code or data availability is confirmed in the text, so reproducibility is unclear.

---

## New relevant articles found by the watch (no sheet yet)

To draft a sheet: ask me, or run `uv run veille sheet --url '<link>'`. Google News links are not citable: find the original article.

- [4] 10/11/2026 | GN · Brief IA (tertiary, fr) | CodeRabbit revendique 20× de livraisons et 43 000 failles détectées - Brief IA
  https://news.google.com/rss/articles/CBMingFBVV95cUxOQ0M3Q3FiZnNBZjJxeUMwOV9scDNhSC02RW43UXdZZFRsaWt2ZEU4QThpMndSTWFlSWQxZDlMSXRKbzlEcjRBWmJ4OER2eVZDLW0wb245c01lVEJ5UU5SbHBvaW5UVk84bW1Wam9Bc2I5aHlNbFhfd3J5TFBpMXBxbEtPWkx3bEJDYjRfTEhYbk1ObVFBaG9Wa05SMWNCUQ?oc=5
- [9] 09/11/2026 | GitHub Advisories (primary, en) | GHSA-5xjx-9qx6-jcrv: Claude Code: TOCTOU Race in Edit Tool Allows File Writes Outside the Workspace
  https://github.com/advisories/GHSA-5xjx-9qx6-jcrv
- [12] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-123812: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 1.8.7, the create_dynatrace_notebook 
  https://nvd.nist.gov/vuln/detail/CVE-2026-123812
- [11] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-123811: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.0.0, a server started with the --ht
  https://nvd.nist.gov/vuln/detail/CVE-2026-123811
- [11] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-123810: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.1.1, several read capabilities inte
  https://nvd.nist.gov/vuln/detail/CVE-2026-123810
- [12] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-123809: Dynatrace MCP Server is an MCP server for Dynatrace Observability. Prior to 2.0.0, the create_workflow_for_notifi
  https://nvd.nist.gov/vuln/detail/CVE-2026-123809
- [5] 09/11/2026 | GitHub Advisories (primary, en) | GHSA-9vhv-g5hf-m7m7: fast-agent: `fast-agent serve` binds HTTP to 0.0.0.0 with no authentication by default; with --shell this is 
  https://github.com/advisories/GHSA-9vhv-g5hf-m7m7
- [7] 09/11/2026 | GitHub Advisories (primary, en) | GHSA-vvr2-h2jp-838m: Code Graph RAG: MCP paginated read_file path traversal / arbitrary file read
  https://github.com/advisories/GHSA-vvr2-h2jp-838m
- [7] 09/11/2026 | GitHub Advisories (primary, en) | GHSA-447x-qqwf-m7xq: tsParticles: Unbounded HTTP Request Body Buffering in @tsparticles/mcp-server Leads to Remote DoS
  https://github.com/advisories/GHSA-447x-qqwf-m7xq
- [5] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-87857: Temporal Server does not bind a workflow-history pagination token to the namespace and workflow named in the reque
  https://nvd.nist.gov/vuln/detail/CVE-2026-87857
- [13] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-121576: Incorrect Privilege Assignment vulnerability in AtlasAiDev MCP Server for WordPress ai-workflow-automation-ai-age
  https://nvd.nist.gov/vuln/detail/CVE-2026-121576
- [8] 09/11/2026 | NVD (CVE) (primary, en) | CVE-2026-123779: Direct Request ('Forced Browsing') vulnerability in Apache Axis2/Java. The exposeServiceMetadata service paramete
  https://nvd.nist.gov/vuln/detail/CVE-2026-123779
- [13] 09/11/2026 | LeMagIT (tertiary, fr) | Comment utiliser GitHub Copilot pour créer de scripts PowerShell
  https://www.lemagit.fr/conseil/Comment-utiliser-GitHub-Copilot-pour-creer-de-scripts-PowerShell
- [16] 07/11/2026 | arXiv cs.CR (primary, en) | Agents of Chaos: A Systematization of Knowledge (SoK) on Malicious Attacks on Agentic AI Systems
  https://arxiv.org/abs/2611.10843v1
- [4] 07/11/2026 | GN · Okoone (tertiary, fr) | Pourquoi OAuth ne suffit pas à sécuriser le nouveau MCP - Okoone
  https://news.google.com/rss/articles/CBMitgFBVV95cUxPZ1dPVkthcXFXYTRCdFc0bnFuam1wX0d2RG5OSVlydVgzcHcwdXRLOXM2ZTR3N0RBekJHQWxTSGFqb3VBUXk5bnNtenBDRDUtSTBJZ29sOGRwU2l2eldpRDVpT1dJWFF1Xy14SUtFN21tYllNZlZZMWZ0eGs1Y1dUcVFLbFlXVGNXTmVnWk1PUnQ0QjcwVUNKaURYdlBCcWE2TkJqdXhEUXdNemJvVjF3cWhSN1F6dw?oc=5
- [4] 06/11/2026 | GN · eSecurity Planet (tertiary, fr) | Les exploits d’IA, les compromissions du cloud et les failles d’identité définissent le paysage de la cybersécurité cette semaine 
  https://news.google.com/rss/articles/CBMigAJBVV95cUxOY0M3ejNpOElfQVJwN05XemYtSXNFM2l3Wi02eU1RZXdFSWR3WWxBdUMxUzBTNGVGcGhOMjlyMy1xWlFfZEgyMnlwQTBpa09JaG1wMzlvUlhUZ3d6bncyUWR2UVZkWlkyLVA5WXlzeG9PM0FtZjY0ZmNBbFJOWHhMMzQyMXQzTktCUGhVamNnbjZPWlhnS0JhTTc5TjJUbEhSRjdtQ0U3VzlfdUZlV0NaS2daaXB0Smo1WVRVajk4MnhQU1JUS19EMHFfNVFEN2FqbDA1VkVQYlRhNXBWS3BEZEt5dU5oSE10RGdyWi00eFYxamdyYlYwOU1QdTdzeHlz?oc=5
- [4] 06/11/2026 | LeMagIT (tertiary, fr) | Oui, l’IA agentique accélère le passage à Rust, mais attention aux déconvenues
  https://www.lemagit.fr/actualites/366653933/Oui-lIA-agentique-accelere-le-passage-a-Rust-mais-attention-aux-deconvenues
- [4] 06/11/2026 | GN · Dataconomy (tertiary, fr) | Anthropic laisse non corrigée une faille de Claude permettant l’exécution de code entre appareils - Dataconomy
  https://news.google.com/rss/articles/CBMizwFBVV95cUxOOEJxeVQ2OFFteHFIWjZwMEpqTHZXeXN1akNSSi0tVW43ek84YVNCcm5NU3lBdHJ6dGZyMHV0dktiUW1LR3R0Q2g1UkRLSDVrMms1LV9EdnRzd3lYQzdCcVYyY0RfWXdxZ0kwTkhsX2paRmQ3VlRpUE9lVWpmWG1GUWI4ZjQwRWcwX05acDR3YVFCdEZtUEZyYlR5eklUcGxKUlpweXdua0tkX3p6anZsVjkyYnBEMDg2aGY1d0VqaWhzMG1ScFk2cHRyWHA2Yjg?oc=5
- [4] 06/11/2026 | LeMagIT (tertiary, fr) | Navigateur d’entreprise sécurisé ou extensions de sécurité : comment choisir
  https://www.lemagit.fr/conseil/Navigateur-dentreprise-securise-ou-extensions-de-securite-comment-choisir
- [4] 06/11/2026 | GN · Pasquale Pillitteri (tertiary, fr) | Faille dans Hugging Face Chat, l'API admin contournée avec un caractère - Pasquale Pillitteri
  https://news.google.com/rss/articles/CBMinAFBVV95cUxObXFzbGFjQlNLd0ljY0h5UU5RX1ZramVuYkVEa01CRXlPMVZYOXVTckdieXBhREFLVl9JR0xVak50cGlVZjVNckh5b3pmUjd6ZU1lTnBkTGVpRGJTZmF5UGpoTHdmTF92QWlJdWJvUjhXcmxlMHNodVMyY21UMFZrZHZsOWpHVWY4bTYzdzZKZmFMMUltR0dYa1FLODg?oc=5
- [5] 06/11/2026 | arXiv cs.CR (primary, en) | I Think, Therefore I Attack: Evaluating Thought Injection Attacks on Reasoning Agents
  https://arxiv.org/abs/2611.08811v1
- [4] 05/11/2026 | GN · Unite.AI (tertiary, fr) | Microsoft recourt à l’IA pour corriger davantage de failles Windows alors que le déploiement des correctifs prend du retard - Unit
  https://news.google.com/rss/articles/CBMikAFBVV95cUxPM0g2NWdMcXQ3bVhHWlFzTnpTTTZ1ZXh2N1BNQ3RIbFU2NGd2Sk83cEpBbWlyYkN0aHNabnR2YVJZcmtROGlkRVduM0RSdnNIRXpZekVnTWxzckx3OFRORE5xZGdCZFlvMjltX1NrbEV4UVJkTHd1eTZWMDdSZ294RUdUcUxCSzI0LWNid25FSUw?oc=5
- [5] 05/11/2026 | NVD (CVE) (primary, en) | CVE-2026-77604: Code Graph RAG is an AI-powered knowledge graph and retrieval system for querying, understanding, and editing mult
  https://nvd.nist.gov/vuln/detail/CVE-2026-77604
- [12] 05/11/2026 | GN · dpo partage (tertiary, fr) | Failles Linux et agents IA de sécurité : le RGPD vous oblige à corriger plus vite - dpo partage
  https://news.google.com/rss/articles/CBMiqwFBVV95cUxNY3BGVHprS1IzVnlwNHM4cVNrNFlnNkpxME43ZUlIS3NHdnk5cGZUUTJodkJ4Smd0V2ZtZjYyemMwYnd4cG5KMEwyM0hnWWJURXl0ZXNiZVpjSTRxV0dYSXFuVnVZZmJuMHBuZVpwN0tiR2ppb0txbTJ3bTZkU282TkF1RDNHRmZESTI3S25GbW9kMzIzN3g3VDV3OWxuN3lYekR4SnFaRm5iVXc?oc=5
- [4] 05/11/2026 | GN · Vietnam.vn (tertiary, fr) | Yuanta Vietnam lance YSVN MCP : une solution combinant IA et données d’experts pour les investisseurs. - Vietnam.vn
  https://news.google.com/rss/articles/CBMiqAFBVV95cUxQQUVhNzFwVFFORDFtOUtGWlF1MFV3NW13VEl1dkFmSHpiWjJvcWZtT081cFpkSnlmaXRkMnk0MGZJc2Ytd016cmkwcGZpX3VUSk1Td1FXY3ZZVDNTVU4zZkxuak9FX0hYRTFzM1paQW5QRG4ybll2NGVEZE5xdUE1QThJRHF2aFdRU0Z5T3lDenpycGVJdzUxVWdsM2c3LVdyc0tXTlZNNXM?oc=5
- [9] 05/11/2026 | arXiv cs.CR (primary, en) | MetaPI: Constructing Prompt Injection Benchmarks from LLM Agent Benchmark
  https://arxiv.org/abs/2611.10026v1
- [5] 04/11/2026 | NVD (CVE) (primary, en) | CVE-2026-76893: tsParticles is a TypeScript library for creating highly customizable particle animations. Prior to 4.3.2, the HTTP
  https://nvd.nist.gov/vuln/detail/CVE-2026-76893
- [8] 04/11/2026 | NVD (CVE) (primary, en) | CVE-2026-122140: Trawl 1.5.0 before 1.10.0 contains a server-side request forgery vulnerability that allows unauthenticated attack
  https://nvd.nist.gov/vuln/detail/CVE-2026-122140
- [4] 04/11/2026 | Next.ink (tertiary, fr) | Le NYTimes attaque Brave pour ses accords avec les entreprises d’IA et son option anti-paywall
  https://next.ink/265628/le-nytimes-attaque-brave-pour-ses-accords-avec-les-entreprises-dia-et-son-option-anti-paywall/
- [4] 04/11/2026 | GN · news.lavx.hu (tertiary, fr) | Docker plaide pour l'isolation et la gouvernance dans la sécurité des agents IA - news.lavx.hu
  https://news.google.com/rss/articles/CBMisAFBVV95cUxONW9xWVQ5S2lXdlRqbGVTTFoxai0tZm8yM3loZl9VN1FFMzA4X3hIa0tKam50SVZCYWhaT1pfdndBQlk1empsT3UyR0phUXBWU1NxdzIwMTZQSXhkM3lrR0J2RXFzd2lLMWwyZ25pdnhBbURQMG43RDBjZEdyVkl3ZnhxRVN5QjFqVVprYWYyZjd4ZFNNUWR1cWJkTW1RSmxTS2lqYnM2U3pVaGN1dWoweQ?oc=5
- [8] 03/11/2026 | NVD (CVE) (primary, en) | CVE-2026-76894: CKAN MCP Server is a tool for querying CKAN open data portals. Prior to 0.4.112, the DataStore table UI in src/res
  https://nvd.nist.gov/vuln/detail/CVE-2026-76894
- [5] 03/11/2026 | arXiv cs.CR (primary, en) | Right Tool, Wrong Parameters: Defending LLM Agents Against Parameter Poisoning
  https://arxiv.org/abs/2611.04673v1
- [4] 03/11/2026 | GN · NeoTeo (tertiary, fr) | Check Point signale une publicité persistante dans le paquet Haiou pour Codex - NeoTeo
  https://news.google.com/rss/articles/CBMipgFBVV95cUxQRU5sZG53NnFWSnVsbmljbkxJb3RmZVEzTTkxeVdzaDNzanRvVEdMeEZEQ3FnVWJfcWlYcW9oeTVYczAyQmFIU2FVSVJsTE54NWhZakloVGpha3o1U3RWUzJvTlQtZTNpLVZSLWNYaUlqaE53UGhCWkxOckthMVdNWXdiN2YwMjVHS29qbDR5bDVsLVBrUEZ0cFltcXlLdWh6eFFxZXZR?oc=5
- [4] 03/11/2026 | GN · Génération NT (tertiary, fr) | Quand Cursor, une extension de Claude, devient un véritable cheval de troie pour les pirates - Génération NT
  https://news.google.com/rss/articles/CBMijwFBVV95cUxQYWdnb1h2NVJvUGhKdTZiU3JvaGhyelZ3YjlfSXZCWGVfTHJyNWp4WDFtMHFMRUpzY1pXeXBxWG9aUEpPekstbTU0WTFLRWxMOGJhcUpVekJGbDJydHNaLTBZWDhVZVBMM2llVzZQcEI5SkJxX0Q4TGx5dXVFQ1hacWItVUVDeWNsU2pfUFA3TdIBlAFBVV95cUxQRzNtT1QxSVVFNnV5WE5BS2JVYmpvYzhVM0Y0S3BZUWdITlBteVNVaFlTUE1sRklSVlN6LWd2eGppT2QydkwzXzh0MFhaZ1lYX0xOVGhRQVRzYXRzYk9Ibi1CZERucjZSU2UxRmdxTVo5bkRMbWJQOTZsOHhHbXJac0M2WUhGQ0o4SzZ1TTBtNXZtam1T?oc=5
- [2] 03/11/2026 | Simon Willison (secondary, en) | October sponsors-only newsletter
  https://simonwillison.net/2026/Nov/3/october-newsletter/
- [4] 03/11/2026 | GN · shattered.io (tertiary, fr) | BLAKE3 1.8.7 : arrayref retiré après compromission [2026] - shattered.io
  https://news.google.com/rss/articles/CBMidkFVX3lxTE9oVTFRbU1fV2NxMTMxUmZNVUctSmFJTUpxWlZRSEtDOHlXT1NGMFA4TzBlOE1tU2N4Tkd4V29OSmZ5LXFfeGxRejFWM1dPbDN0TE5GdjJWN0lTMVo4ak5qRkhtcVRGcW5PcGh5eXY4U0NoT0Mtb1E?oc=5
- [9] 02/11/2026 | NVD (CVE) (primary, en) | CVE-2026-116635: Improper limitation of a pathname to a restricted directory in the deployment status component of the AWS Serverl
  https://nvd.nist.gov/vuln/detail/CVE-2026-116635
- [8] 02/11/2026 | NVD (CVE) (primary, en) | CVE-2026-120065: For an updatable cursor over a table without OIDs that has an auto-increment int4 column, psqlODBC uses that colu
  https://nvd.nist.gov/vuln/detail/CVE-2026-120065
- [10] 02/11/2026 | NVD (CVE) (primary, en) | CVE-2026-120492: Chainlit 2.12.0 contains a server-side request forgery vulnerability that allows unauthenticated attackers to byp
  https://nvd.nist.gov/vuln/detail/CVE-2026-120492
- [4] 02/11/2026 | GN · TradingView (tertiary, fr) | Weekly Recap: Q3 growth lifts outlook and MCP links connect AI agents - TradingView
  https://news.google.com/rss/articles/CBMiyAFBVV95cUxPU2hkY3ByazVuU1doVHFwS2hTN3VYQTRMMW9FMTZtMFdRNktSaWFFc0QwRm5xWTF3QzVMU0lEYndKeDhZSGlKZ2UxNjllMnl0MjhCME1EcUkzUWExSk1LNlhORk5GeU5YVTYxQWZlTFI2aF9VSDA0RjJwYTBhMWJNcXlMSzVEWURYNUdZbnpBVWhBRlFEaExXME5rbElFbENoWEktb2JDVUZFNTFSZEQ1SEFyM3dkMWFOM2NjRmxRcHZTUkpqRF85Zw?oc=5

---
