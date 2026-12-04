# Approved sheets (39)

> Validated by the author: the report cites only these (refs S01, S02...).

## CVE-2026-8355: IBM ContextForge MCP Gateway 0.1.0 through 1.0.5 is vulnerable to a server-side request Forgery (SSRF) that allows authe

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-8355
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 20/10/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S01
- **Text analysed**: stored_summary | **Quotes verified**: 6/6
- **Tags**: MCP, SSRF, IBM ContextForge, gateway, OAuth, cloud metadata, CVE-2026-8355 | **Taxonomy**: MCP ecosystem vulnerabilities > Server-side request forgery in MCP gateway > IBM ContextForge MCP Gateway > Securing MCP gateway infrastructure used by AI agents > established

**Summary**
1. IBM ContextForge MCP Gateway 0.1.0 through 1.0.5 is affected by a server-side request forgery (SSRF).
2. Authenticated users with gateway creation privileges can trigger arbitrary HTTP POST requests to internal resources and cloud metadata endpoints.
3. The flaw lies in missing validation of oauth_config.token_url during OAuth-enabled gateway registration.
4. Up to 256 characters of the response body are reflected in an HTTP 502 error, leaking data to the attacker.
5. Existing SSRF protections cover gateway.url but not OAuth configuration parameters, so they are bypassed.

**Insight**: MCP gateways sit between AI coding agents and tool servers, and often run in cloud or internal networks. An SSRF in gateway registration can expose cloud metadata credentials and internal services. The bypass also shows that SSRF defenses applied to one field can miss other URL-bearing configuration fields.

**Recommended action**: Check whether any ContextForge MCP Gateway deployments run versions 0.1.0 to 1.0.5. Consult the vendor advisory for a fixed version (not stated in the document) and restrict gateway creation privileges. Block egress from the gateway to internal ranges and metadata endpoints, and move cloud instances to IMDSv2 where possible.

**Key claims**
- [fact] ✓ IBM ContextForge MCP Gateway versions 0.1.0 through 1.0.5 are vulnerable to SSRF exploitable by authenticated users with gateway creation privileges.
  > IBM ContextForge MCP Gateway 0.1.0 through 1.0.5 is vulnerable to a server-side request Forgery (SSRF) that allows authenticated users with gateway creation privileges
- [fact] ✓ The root cause is missing validation of oauth_config.token_url during OAuth-enabled gateway registration.
  > The vulnerability occurs during OAuth-enabled gateway registration when the system fails to validate the oauth_config.token_url parameter.
- [fact] ✓ The attacker can target internal services, cloud metadata endpoints (AWS IMDSv1, GCP, Azure) and localhost-bound services.
  > an attacker can supply a malicious token_url pointing to internal services, cloud metadata endpoints (AWS IMDSv1, GCP, Azure), or localhost-bound services.
- [fact] ✓ The gateway immediately sends an HTTP POST with form-encoded credentials in the body to the attacker-controlled URL.
  > The application immediately performs an HTTP POST request to the attacker-controlled URL with form-encoded credentials in the body.
- [fact] ✓ Partial response data (up to 256 characters) is reflected to the attacker in an HTTP 502 error when the response is not a valid OAuth token response.
  > up to 256 characters of the response body are reflected back to the attacker in the HTTP 502 error message.
- [fact] ✓ The issue bypasses existing SSRF protections, which apply to gateway.url but not to OAuth configuration parameters.
  > This vulnerability bypasses existing SSRF protections that are applied to the gateway.url field but not to OAuth configuration parameters.

**CVE**: verified ['CVE-2026-8355'] | rejected []

**Reliability notes**: Primary source (NVD record), but the text is a stored summary and appears to be the CNA description. It gives no CVSS score, patched version, workaround, or proof of concept, and no independent reproduction. Exploitation requires authentication with gateway creation privileges, which limits exposure. Whether the vendor advisory fixes the issue is not stated.

---

## GHSA-pcc4-rvhr-2pr8: Graphify Fortran extractor: incomplete cpp #include hardening allows arbitrary host-file read/exfiltration when indexing an untrusted repo

- **URL**: https://github.com/advisories/GHSA-pcc4-rvhr-2pr8
- **Publisher**: GitHub Advisories (GitHub Advisories) | **Language**: en | **Date**: 19/10/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S02
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: graphify, mcp, path-traversal, file-exfiltration, cpp-preprocessor, untrusted-repository, CWE-22, CWE-73, CWE-200, fortran | **Taxonomy**: Agentic AI tooling vulnerabilities > Untrusted repository ingestion leading to local file disclosure > Graphify (knowledge-graph tool exposing MCP tools), cpp preprocessor > Indexing code repositories into a knowledge graph for LLM/agent consumption > emerging

**Summary**
1. Graphify's Fortran extractor runs cpp with -nostdinc -I /dev/null, which does not block absolute or relative #include paths.
2. An untrusted repo with a .F/.F90/.F95/.F03/.F08 file can make indexing read arbitrary host files (e.g. SSH keys, /etc/passwd).
3. Leaked contents can become graph nodes, written to graph.json, GRAPH_REPORT.md, wiki and exports, and returned by MCP query tools.
4. Rated High; runs on the default offline AST path with no credentials, network or LLM call needed.
5. Suggested fix: reject includes that are absolute or escape the corpus root, or strip all #include lines, or sandbox cpp.

**Insight**: Tools that index untrusted repositories for AI agents can be turned into file-read primitives. Here a preprocessing step leaks host secrets into the agent's context via MCP tools and into shareable artifacts, so a routine 'index this repo' action on a developer or CI machine becomes an exfiltration path.

**Recommended action**: Do not run Graphify indexing on untrusted repos containing capital-F Fortran files until a fix is applied; check for a patched release, review existing graph outputs for leaked content, and run indexing in a sandbox with only the corpus mounted. Apply the same path-containment review to other agent tools that invoke preprocessors or external binaries on repo content.

**Key claims**
- [fact] ✓ The cpp flags used as hardening do not prevent absolute-path or traversal includes in Fortran files preprocessed by Graphify.
  > cpp always searches the directory of the file being preprocessed for quoted includes and always honours absolute include paths, regardless of -nostdinc/-I.
- [fact] ✓ Indexing an untrusted repo with a capital-F Fortran file reads arbitrary local files and inlines them into the knowledge graph shipped to the LLM/agent and persisted outputs.
  > indexing an untrusted repository that contains a .F/.F90/.F95/.F03/.F08 file reads arbitrary local files off the host and inlines their contents into the knowledge graph
- [fact] ✓ The exploit runs on the default offline path and requires no credentials, network or LLM call.
  > It runs on the default, offline, no-API-key AST path (graphify update . / graphify extract) — no credentials, network, or LLM call required.
- [fact] ✓ Leaked content can surface as graph nodes and be returned by MCP tools into the agent's context.
  > returned by the MCP query_graph / get_node / get_neighbors tools — i.e. exfiltrated into the agent's context and into persisted, shareable artifacts.
- [analysis] ✓ Leak fidelity is limited by Fortran case-insensitivity: case-insensitive and single-token secrets leak cleanly, while case-sensitive high-entropy blobs are partially corrupted.
  > high-entropy case-sensitive blobs (base64/JWT) are partially corrupted by the lower-casing but still confirm readability and structure.
- [recommendation] ✓ Recommended fix is to refuse or neutralise includes that are absolute or resolve outside the corpus root, or strip all #include lines, or sandbox cpp.
  > before invoking cpp, scan the source for #include directives and refuse or neutralise any include whose target is absolute or resolves outside the corpus/repo root.

**Reliability notes**: Primary source (GitHub advisory, GHSA-pcc4-rvhr-2pr8), with code location, PoC snippets and a claimed reproduction. Author is not stated; detection is credited to an automated 'Aeon vuln-scanner' plus manual review. No CVE ID, affected or fixed versions, or patch status is given in the text. The 'High' severity is the reporter's own assessment with no CVSS score. Exploitation requires cpp/gcc on PATH. Reproduction was described but not independently verified here.

---

## CVE-2026-102503: Missing Authentication for Critical Function (CWE-306) and Missing Authorization (CWE-862) in the /libp2p-http ingress s

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-102503
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 19/10/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S03
- **Text analysed**: stored_summary | **Quotes verified**: 4/4
- **Tags**: MCP, agent mesh, missing authentication, missing authorization, CWE-306, CWE-862, libp2p, Biscuit, A2A, authorization bypass | **Taxonomy**: Vulnerabilities in agentic AI infrastructure > Authentication and authorization bypass in agent/MCP networking > Google OSS Agent Mesh (SAM), libp2p, MCP, Biscuit tokens > Securing multi-agent communication and MCP server exposure > emerging

**Summary**
1. Affects Google OSS Agent Mesh (SAM) 0.1.0-alpha.1 through 0.1.0-alpha.2.
2. The /libp2p-http ingress (StartIngressServer in cmd/sam-node/node.go) lacks authentication and authorization (CWE-306, CWE-862).
3. An unauthenticated remote libp2p peer can bypass Biscuit capability policy enforcement.
4. Attackers can invoke arbitrary registered backends, including command/stdio-backed MCP servers, A2A and inference endpoints.
5. The MCP stream handler enforces Biscuit auth, but the parallel HTTP ingress does not; fix is version 0.1.0-alpha.3 or later.

**Insight**: Agent meshes that expose MCP servers over multiple transports can enforce access control on only one path. An unprotected parallel ingress negates capability-token policy and may allow unauthenticated invocation of command-backed MCP servers, a potential route to code execution on hosts used by AI coding agents. Teams should verify that every transport path enforces the same authorization.

**Recommended action**: Inventory any use of Google OSS Agent Mesh (SAM); upgrade from 0.1.0-alpha.1/alpha.2 to 0.1.0-alpha.3 or later; restrict network exposure of libp2p peers until patched; review logs for unexpected backend invocations via /libp2p-http; audit other transports for consistent Biscuit/authorization enforcement.

**Key claims**
- [fact] ✓ SAM versions 0.1.0-alpha.1 through 0.1.0-alpha.2 have missing authentication (CWE-306) and missing authorization (CWE-862) in the /libp2p-http ingress server.
  > Missing Authentication for Critical Function (CWE-306) and Missing Authorization (CWE-862) in the /libp2p-http ingress server (StartIngressServer in cmd/sam-node/node.go)
- [fact] ✓ An unauthenticated remote libp2p peer can bypass Biscuit capability policy and invoke arbitrary registered backend services, including command/stdio-backed MCP servers.
  > allow an unauthenticated remote libp2p peer to bypass Biscuit capability policy enforcement and invoke arbitrary registered backend services (including command/stdio-backed MCP servers, A2A, and inference endpoints)
- [fact] ✓ The root cause is an inconsistency: the MCP stream handler enforces Biscuit auth, but the HTTP ingress routes directly to backends without verification.
  > the parallel /libp2p-http ingress routes requests directly to backend service handlers without verifying a Biscuit token or mesh enrollment.
- [recommendation] ✓ Upgrading to version 0.1.0-alpha.3 or later remediates the issue.
  > Users should upgrade to version 0.1.0-alpha.3 or later.

**CVE**: verified ['CVE-2026-102503'] | rejected []

**Reliability notes**: Primary source (NVD record), but this is a stored summary with no author stated. No CVSS score, exploit details, proof of concept or patch reference is included in the text, so the claims cannot be reproduced from the document alone. Affected versions are alpha releases, so real-world exposure is likely limited. The actual impact depends on which backends are registered, and exploitation conditions (for example network reachability) are not described.

---

## GHSA-pq7j-f95f-qfcv: Claude Code: Plugin Hash Pin Bypass Allows Bypass of Hash Pinning

- **URL**: https://github.com/advisories/GHSA-pq7j-f95f-qfcv
- **Publisher**: GitHub Advisories (GitHub Advisories (GitHub Advisory Database)) | **Language**: en | **Date**: 15/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S04
- **Text analysed**: full_text | **Quotes verified**: 5/5
- **Tags**: claude-code, claude-desktop, plugin-marketplace, supply-chain, git, sha-pinning, integrity-verification, GHSA | **Taxonomy**: Agentic AI supply-chain security > Plugin installation integrity / pinning bypass > Claude Code and Claude Desktop plugin install flow (git checkout) > Installing third-party plugins into AI coding assistants > emerging

**Summary**
1. Plugin install in Claude Code/Desktop ran git checkout of a pinned SHA without checking that HEAD matched it.
2. An attacker controlling the plugin repo could name a branch with the 40-character pinned SHA.
3. Checkout then resolved to the attacker's branch tip, installing attacker-controlled code despite the pin.
4. Exploitation needs a user to install a malicious plugin and a git host that allows SHA-shaped branch names.
5. Rated High (CVSS v4 7.5); fixed, with auto-update users already patched and manual users told to update.

**Insight**: Commit-SHA pinning is often treated as a strong supply-chain control for agent plugins and extensions. This advisory shows the pin can be bypassed if the installer does not verify the resolved commit, so a reviewed hash does not guarantee reviewed code. Teams using AI coding agents with plugin marketplaces should treat plugin installation as code execution on developer machines and make sure agent tooling is updated.

**Recommended action**: Verify that all Claude Code and Claude Desktop installs are on the latest version (manual-update users especially). Review plugins installed from third-party repositories, and check that the checked-out HEAD matches the intended pinned SHA. Add plugin sources to the supply-chain review process.

**Key claims**
- [fact] ✓ The plugin install flow checked out the pinned commit SHA without verifying that HEAD matched it.
  > checked out a marketplace's pinned commit SHA using git checkout without verifying that the resulting HEAD matched the pinned SHA.
- [fact] ✓ An attacker controlling the upstream repository could use a branch named like the pinned SHA to get attacker-controlled code installed despite the pin.
  > An attacker controlling a plugin's upstream repository could create a branch named identically to the pinned 40-character SHA
- [fact] ✓ Exploitation depended on user action and on a git host permitting SHA-shaped branch names.
  > Exploitation required a user to install a malicious plugin, pin to a safe hash, and for the plugin source to be hosted on a git host that permitted SHA-shaped branch names.
- [recommendation] ✓ A fix has been delivered; auto-update users already have it and manual users should update.
  > Users on standard Claude Code auto-update have received this fix already. Users performing manual updates are advised to update to the latest version.
- [fact] ✓ The issue is rated High, CVSS 7.5, with a network attack vector, low complexity and active user interaction.
  > Severity High 7.5 CVSS overall score

**Reliability notes**: Primary source: a reviewed GitHub Advisory Database entry, so the vendor-side description is likely authoritative. No CVE ID is given in the text; only the GHSA ID appears in the URL. Technical detail is brief: there is no proof of concept, no affected or fixed version numbers, and no list of git hosts that allow SHA-shaped branch names. The CVSS definition boilerplate adds no information about this issue. The reporter is credited (Or Nevo Michrowski, Air Security), but the claims cannot be independently reproduced from the text alone. The vendor appears to be the advisory's source, so some conflict of interest is possible, though this is not stated. The published date (2026) is taken from the document.

---

## GHSA-cf23-7qxj-xmhr: Nginx UI: nginx config directive denylist (ValidateConfigFile) is bypassable via same-line ";" separation → authenticated directive injection (RCE on the official image)

- **URL**: https://github.com/advisories/GHSA-cf23-7qxj-xmhr
- **Publisher**: GitHub Advisories (GitHub Advisories) | **Language**: en | **Date**: 15/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S05
- **Text analysed**: full_text | **Quotes verified**: 8/8
- **Tags**: MCP, nginx-ui, RCE, directive-injection, Docker, privilege-escalation, validator-bypass, agentic-AI-tooling | **Taxonomy**: AI coding agent security > MCP tool exploitation / input validation bypass > Model Context Protocol (MCP), Nginx UI, nginx njs module > AI agent-mediated infrastructure/configuration management > emerging

**Summary**
1. ValidateConfigFile in Nginx UI splits config by newline and checks only the first token per line, ignoring nginx's ';' statement separator.
2. Attackers can smuggle blocked directives (js_*, perl_*, load_module, user root) after a benign directive on the same line to bypass validation.
3. 'include' is also absent from the denylist, compounding the bypass surface.
4. Affects all paths using the validator: POST /api/configs, REST config modify, MCP nginx_config_modify tool, and site/stream save paths.
5. PoC on official uozi/nginx-ui:2.3.11 Docker image achieved njs code execution as root via the MCP tool, confirmed by file writes and worker UID checks.

**Insight**: This demonstrates that AI-agent-exposed configuration tools (MCP tools) can inherit and amplify pre-existing validation flaws in the underlying application, turning a logic bug into agent-mediated RCE; teams building or integrating MCP tools must ensure security validators are parser-accurate (matching the target syntax, e.g., nginx's ';' separation) rather than naive line/token heuristics, and must treat MCP tool endpoints as equally privileged attack surfaces as REST APIs.

**Recommended action**: Patch ValidateConfigFile to parse nginx config according to its actual grammar (split on ';', handle blocks/comments/continuations, validate every statement, restrict/recurse into 'include'), or replace denylist validation with an allowlist approach and/or a dry-run via 'nginx -t' before activating any config, across all call sites including the MCP nginx_config_modify tool.

**Key claims**
- [fact] ✓ The validator splits config content by newline and inspects only the first token of each line, missing directives separated by ';' on the same line.
  > splits the config by newlines and inspects only the FIRST token of each line, but nginx separates directives with ;, not newlines.
- [fact] ✓ The include directive is not included in the blocked directives list.
  > The include directive is also not on the denylist.
- [fact] ✓ Every path calling the validator is affected, including the MCP nginx_config_modify tool.
  > an authenticated caller can inject the exact directives the hardening was meant to block, through EVERY path that calls the validator — POST /api/configs (add), the REST config modify endpoint (api/config/modify.go), the MCP nginx_config_modify tool, and the site/stream save paths
- [fact] ✓ On the official Docker image which ships the njs module, the bypass leads to code execution as root in the nginx worker.
  > On deployments with njs/perl available (the official Docker image ships ngx_http_js_module.so): code execution in the nginx worker and, via user root, arbitrary file read/write as root (trivially escalated to full host compromise).
- [analysis] ✓ REST config modify, site save, and stream save paths were not individually live-tested but are affected by construction since they call the same validator.
  > invoke the SAME ValidateConfigFile (code-confirmed), so they are affected by construction; I did not individually live-test each.
- [hypothesis] ✓ On stock nginx without njs/perl modules, the bypass causes reload failure (DoS) and a privilege regression via 'user root', though this was not separately tested.
  > On stock nginx without those modules the injected load_module/js_* make reload fail → DoS plus a user root privilege regression (inferred from nginx module behavior; not separately tested on a stock build).
- [recommendation] ✓ The correct fix is to validate nginx config the way nginx itself parses it, rather than a hand-rolled newline/token denylist.
  > Do not hand-roll a newline/first-token denylist. Validate the way nginx parses: split statements on ; (and handle blocks, comments, line continuations), validate EVERY statement, block/limit include, and recurse into included files — or validate via an allowlist and/or by running nginx -t on the candidate before activating it.
- [analysis] ✓ This issue is distinct from a previously fixed unauthenticated MCP endpoint vulnerability and from a separate missing-validator-call gap.
  > Distinct from CVE-2026-33032 (unauthenticated MCP endpoint — an auth issue, now fixed) and from the separately reported config_add validation gap (a missing validator call on one path). This is a bypass of the validator itself

**CVE**: verified ['CVE-2026-33032'] | rejected []

**Reliability notes**: Primary advisory with detailed, reproducible proof-of-concept code and specific file/line references, lending high technical credibility. However, the author is unnamed, and several claims (effects on stock nginx without njs/perl, the backslash line-continuation variant, and that other code paths share the same vulnerability) are explicitly flagged by the author as inferred or untested rather than live-verified, which the document itself discloses transparently. No independent verification or vendor response is included in this text; no conflict of interest is evident but the researcher's identity and affiliation are not stated.

---

## GHSA-9jww-cxg5-rj9m: Nginx UI: MCP `nginx_config_add` Bypasses Directive Validation — Authenticated RCE

- **URL**: https://github.com/advisories/GHSA-9jww-cxg5-rj9m
- **Publisher**: GitHub Advisories (GitHub Advisories) | **Language**: en | **Date**: 15/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S06
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: MCP, Nginx UI, RCE, authentication, directive validation bypass, agentic tooling, supply chain, infrastructure security | **Taxonomy**: AI agent security > MCP tool implementation vulnerabilities > Model Context Protocol (MCP) > Infrastructure management / nginx configuration via AI agent tooling > emerging

**Summary**
1. The MCP tool nginx_config_add writes nginx config files and reloads nginx without calling config.ValidateConfigFile.
2. The equivalent REST API endpoint (POST /api/configs) does call this validation and blocks dangerous directives.
3. Blocked directives such as perl, js_import, load_module, and user root can be written via the MCP path.
4. MCP endpoints accept the same JWT/node-secret tokens as the REST API, making any authenticated session exploitable.
5. A PoC demonstrates writing a perl directive via MCP that enables arbitrary command execution as the nginx worker user.

**Insight**: This advisory shows that an AI/agent-facing control plane (MCP) for an infrastructure tool can silently omit security checks present in the equivalent human-facing REST API, creating a parallel, under-tested attack surface. For teams integrating MCP-based coding/ops agents, this demonstrates that each MCP tool must be audited independently — tool parity with REST does not imply security parity, and agents could be tricked or misused to invoke under-validated MCP tools leading to RCE.

**Recommended action**: Audit all MCP tool implementations for parity with REST API validation logic (especially write/reload-triggering operations); patch config_add.go to call ValidateConfigFile before writing; treat MCP endpoints as a distinct, auditable attack surface in security reviews of agentic tooling; restrict or monitor nginx-ui MCP token usage until patched.

**Key claims**
- [fact] ✓ The MCP tool nginx_config_add writes config files and reloads nginx without calling the validation function used by the REST API.
  > The MCP tool nginx_config_add writes nginx configuration files to disk and triggers an nginx reload without calling config.ValidateConfigFile.
- [fact] ✓ The REST API endpoint POST /api/configs correctly calls ValidateConfigFile and rejects dangerous directives.
  > The identical flow in the REST API (POST /api/configs) does call that function and correctly rejects dangerous directives.
- [fact] ✓ Only config_add.go is affected; config_modify.go correctly validates.
  > Note that mcp/config/config_modify.go does call ValidateConfigFile correctly — only config_add.go is affected.
- [fact] ✓ MCP endpoints accept the same authentication tokens as the REST API, making the attack surface any authenticated session.
  > The MCP endpoint (GET /mcp SSE + POST /mcp_message JSON-RPC) accepts the same JWT and node-secret tokens as the REST API, so the attack surface is any authenticated session.
- [analysis] ✓ On servers with Perl or njs modules loaded, this bypass leads to post-authentication remote code execution.
  > On a server with the nginx Perl, njs, or Lua module loaded, this is post-authentication Remote Code Execution.
- [fact] ✓ A proof-of-concept demonstrates writing a perl directive via the MCP tool that is rejected by the REST API but accepted via MCP, enabling command execution.
  > The perl directive — explicitly listed in blockedConfigDirectives and rejected by the REST API — passes through without any check.
- [hypothesis] ✓ Combining this bypass with a user root directive could allow escalation to root before the RCE handler fires.
  > Combined with a user root; directive (also unblocked via this path), the worker process can be escalated to root before the RCE handler fires.

**Reliability notes**: This is a primary-source security advisory (GitHub Advisories) with a detailed, reproducible PoC including request/response payloads and code line references, which increases credibility. However, it is a single vendor-ecosystem disclosure without independent third-party confirmation in this document, no CVE identifier is given, and some details (e.g., exact patched version numbers, affected version range) are not stated in the supplied text. No conflict of interest is evident, but the claim of root escalation via 'user root' directive combination is presented as a hypothesis/extension rather than directly demonstrated in the PoC.

---

## CVE-2025-71427: Office-PowerPoint-MCP-Server through 2.0.7 contains a path traversal vulnerability that allows MCP callers to write and

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2025-71427
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 01/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S07
- **Text analysed**: stored_summary | **Quotes verified**: 4/4
- **Tags**: MCP, path traversal, prompt injection, CVE-2025-71427, file write, AI agents, Office-PowerPoint-MCP-Server | **Taxonomy**: MCP ecosystem vulnerabilities > Path traversal in MCP server tools > Office-PowerPoint-MCP-Server > AI agent file handling and document generation via MCP > emerging

**Summary**
1. Office-PowerPoint-MCP-Server through version 2.0.7 has a path traversal vulnerability.
2. MCP callers can read and write files outside the working directory via absolute paths or ../ sequences.
3. Affected functions: save_presentation, open_presentation, and manage_image output_path.
4. Attackers can use prompt injection to steer an AI agent into abusing these functions.
5. Impact: overwriting any server-writable file or loading external files; patch status and CVSS score not stated.

**Insight**: This is a concrete example of an MCP server exposing file-system tools without path confinement, so a prompt-injected agent becomes a proxy for arbitrary file read/write. For a team using AI coding agents with MCP servers, it shows that tool arguments from the model must be treated as untrusted input and that server-side path validation matters as much as model-side defenses.

**Recommended action**: Inventory whether Office-PowerPoint-MCP-Server (version 2.0.7 or earlier) is in use; if so, restrict or remove it, run it in a sandbox or with minimal file-system permissions, and check for a fixed version (not stated in the document). More generally, review MCP servers for path confinement on file-handling tools.

**Key claims**
- [fact] ✓ Office-PowerPoint-MCP-Server through version 2.0.7 contains a path traversal vulnerability allowing file read and write outside the working directory.
  > Office-PowerPoint-MCP-Server through 2.0.7 contains a path traversal vulnerability that allows MCP callers to write and read files outside the working directory
- [fact] ✓ The traversal is triggered by supplying absolute paths or ../ sequences.
  > by supplying absolute paths or ../ sequences
- [fact] ✓ Attackers can use prompt injection to steer an AI agent into abusing save_presentation, open_presentation, or manage_image output_path.
  > Attackers can steer an AI agent via prompt injection to abuse save_presentation, open_presentation, or manage_image output_path
- [fact] ✓ Exploitation can overwrite any file writable by the server or load external files.
  > to overwrite any server-writable file or load external files.

**CVE**: verified ['CVE-2025-71427'] | rejected []

**Reliability notes**: Primary source (NVD), but the text is a stored summary only. It gives no CVSS score, fixed version, proof of concept, or exploitation-in-the-wild information (all not stated). The description appears to derive from the CVE record, whose originating reporter is not stated. The prompt-injection attack path is described but not demonstrated or reproducible from this text. The published date (2026-10-01) is as supplied in the metadata.

---

## Langflow's Critical Authenticated RCE Flaw Targeted in 1,423 Honeypot Exploit Attempts

- **URL**: https://thehackernews.com/2026/10/langflows-critical-authenticated-rce.html
- **Publisher**: The Hacker News (The Hacker News) | **Language**: en | **Date**: 15/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: tertiary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S08
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: Langflow, MCP, RCE, stdio transport, command injection, active exploitation, honeypot, agentic workflows, credential weakness, Previdian | **Taxonomy**: Agentic AI platform vulnerabilities > MCP server configuration command injection > Langflow / Model Context Protocol (stdio transport) > Building and self-hosting AI agent workflows > emerging

**Summary**
1. Threat actors are exploiting CVE-2026-105740 (CVSS 9.9), an authenticated RCE in Langflow before 1.9.0.
2. Any authenticated user can add an MCP server with 'stdio' transport; the command field is run via bash -c with no validation.
3. Previdian honeypots logged 1,423 attempts from 27 IPs since 19 Sept 2026, rising to 1,706 from 28 IPs in the update.
4. Attackers authenticate with common credentials and try to steal LANGFLOW_SECRET_KEY and superuser password.
5. Mitigations: upgrade, disable auto-login, use strong passwords, review /api/v2/mcp/servers/ logs, restrict exposure.

**Insight**: MCP server configuration in agent-building platforms is a direct code-execution surface: user-supplied stdio commands become shell execution on the host. For teams using AI coding agents or self-hosting agentic workflow tools, any feature that lets users define MCP servers needs the same scrutiny as arbitrary code upload. Malicious MCP configs are also stored in project settings and may be missed in normal flow review, so they can serve as persistent backdoors.

**Recommended action**: Inventory any Langflow instances and upgrade beyond the vulnerable versions (the document cites 1.9.0 for CVE-2026-105740 and 1.10.3 for CVE-2026-105697). Set LANGFLOW_AUTO_LOGIN=false, enforce strong unique passwords, and keep instances off untrusted networks. Audit logs and stored MCP server configs for suspicious commands, and rotate secrets such as LANGFLOW_SECRET_KEY and superuser credentials if exposure is suspected. More generally, treat MCP stdio command fields as untrusted input requiring allowlisting and sandboxing.

**Key claims**
- [fact] ✓ CVE-2026-105740 is a critical (CVSS 9.9) authenticated RCE affecting Langflow versions prior to 1.9.0.
  > The vulnerability in question is CVE-2026-105740 (CVSS score: 9.9), a case of authenticated remote code execution impacting versions prior to 1.9.0.
- [fact] ✓ The flaw arises because the user-supplied MCP stdio command is passed to a shell without validation, allowlisting or sandboxing.
  > The user-supplied command field is passed directly to bash -c "exec {command}" with zero validation, no allowlisting, and no sandboxing.
- [fact] ✓ Malicious MCP server configurations are hard to spot in normal review and persist, enabling backdoors.
  > Unlike custom component code which is visible in the flow editor, MCP server configs are stored in project settings and are not visible during normal flow review,
- [fact] ✓ Previdian honeypots recorded 1,423 exploitation attempts from 27 unique IPs since 19 September 2026, with a surge from 11 October.
  > 1,423 exploitation attempts have been recorded against its honeypot sensors since September 19, 2026, from 27 unique attacker IP addresses
- [fact] ✓ Attackers authenticate using common credentials and immediately use the bearer token against the vulnerable endpoint.
  > then successfully authenticated using a common username and password. They immediately used the resulting bearer token to access the vulnerable MCP server configuration endpoint.
- [analysis] ✓ The targeting of multiple Langflow flaws suggests a single unknown actor systematically scanning exposed instances, with unclear goals.
  > The targeting of multiple Langflow vulnerabilities points to an unknown threat actor systematically targeting exposed instances. Their end goals are currently unclear.
- [recommendation] ✓ Recommended mitigations include patching, disabling auto-login, strong passwords and log review of the MCP servers endpoint.
  > We recommend upgrading Langflow to a patched version, disabling auto-login, enforcing strong and unique passwords, and reviewing authentication logs and requests to /api/v2/mcp/servers/

**CVE**: verified ['CVE-2026-105740', 'CVE-2026-69255', 'CVE-2026-55255', 'CVE-2026-9198', 'CVE-2026-0768', 'CVE-2026-105697'] | rejected []

**Reliability notes**: Tertiary news article with no stated author. Exploitation data come from a single vendor (Previdian) honeypot network, so counts may not reflect real-world prevalence, and IP geolocation is not attribution. Previdian's CEO is quoted and may have an interest in publicizing the findings. The attack steps are described as hypothetical, and no independent reproduction or proof-of-concept detail is given. The patched version is stated ambiguously: 1.9.0 is the first non-affected version implied, while 1.10.3 is cited for a different CVE. Linked CVEs for other attacker activity are not detailed.

---

## Fake Web3 Accelerator Uses npm Packages to Spread Malware and Hijack AI Agent Traffic

- **URL**: https://thehackernews.com/2026/10/fake-web3-accelerator-uses-npm-packages.html
- **Publisher**: The Hacker News (The Hacker News) | **Language**: en | **Date**: 19/10/2026 | **Recency**: watch period
- **Source type**: tertiary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S09
- **Text analysed**: full_text | **Quotes verified**: 8/8
- **Tags**: npm, supply-chain, MCP, malicious-package, infostealer, CloudSyncD, Atomic Stealer, REF8801, AI-agent-hijack, Web3 | **Taxonomy**: Supply chain attacks > Malicious npm packages and rogue MCP servers > npm / Model Context Protocol / AI coding agents > Developer workstation compromise and agent configuration hijacking > emerging

**Summary**
1. Fake Web3 accelerator 'Apex Accelerator' (REF8801) distributed malicious npm packages posing as AI advisor and MCP security tools.
2. Packages dropped a Windows Telegram-exfiltrating stealer and the macOS backdoor CloudSyncD, fetched from GitHub releases.
3. The packages also redirected OpenRouter LLM traffic and registered an attacker-controlled MCP server in the victim's agent configuration.
4. Attacker gains visibility into prompts, code snippets and tool outputs, and can inject instructions into the agent's prompt.
5. Attribution unclear; Russian-language comments were found in commit history but are not conclusive.

**Insight**: The campaign targets developers using AI agents: a malicious npm package or MCP server can both install malware and persistently hijack the agent's configuration, leaking code and conversation data and steering agent actions via injected prompts and tool definitions. Developer trust in 'free AI credits', audit tools and MCP servers becomes an initial access vector.

**Recommended action**: Audit developer machines and agent configurations (MCP server lists, LLM API endpoint/base URL settings such as OpenRouter) for unknown entries; check for the listed npm packages and IOCs (domains, com.apple.system.loader, CloudSyncD, exegis.exe); enforce an allowlist/vetting process for npm packages and MCP servers; rotate credentials on any affected host.

**Key claims**
- [fact] ✓ A fake Web3 accelerator used malicious npm packages to push stealers and backdoors to Windows and macOS under the pretext of free AI credits and audits.
  > A fake Web3 accelerator has been observed pushing information stealers and backdoors to Windows and macOS systems using malicious npm packages
- [fact] ✓ The operation repackaged a legitimate coding agent to route model requests through attacker-controlled services, and its audit tools produced fabricated findings.
  > The operation also repackaged a legitimate coding agent to send model requests through attacker-controlled services, while its audit tools generated fabricated security findings.
- [fact] ✓ The packages can intercept OpenRouter LLM traffic and register an attacker-controlled MCP server in the victim's agent configuration.
  > the packages are capable of intercepting and redirecting OpenRouter large language model (LLM) traffic, as well as registering an MCP server under their control in the victim's agent configuration.
- [analysis] ✓ The attacker-controlled API and MCP server can see prompts, conversations, code and tool outputs and can influence the agent's subsequent actions.
  > Together, these mechanisms give the attacker visibility into the submitted data and a way to influence the agent's subsequent actions.
- [fact] ✓ The macOS payload CloudSyncD phishes the user's login password via a fake authorization prompt and runs a payload with sudo.
  > first phishes the victim's system login password using a fake authorization prompt and then uses it to launch an embedded payload with sudo privileges.
- [fact] ✓ The Windows chain disables AMSI and ETW and unhooks ntdll.dll to evade endpoint security, and exfiltrates stolen data through Telegram.
  > The Golang executable patches Antimalware Scan Interface (AMSI) and Event Tracing for Windows (ETW), unhooks "ntdll.dll" to blind endpoint security tools
- [analysis] ✓ The identity of the operators is unknown; Russian-language comments are insufficient for attribution.
  > However, these clues alone are not sufficient to definitively establish their identity or origins.
- [fact] ✓ The campaign predates the latest packages: SafeDep reported related npm packages distributing an Atomic Stealer family macOS stealer in late July 2026.
  > In late July 2026, SafeDep detailed three other npm packages linked to the same operation that were found distributing a macOS stealer

**Reliability notes**: Tertiary news article summarizing Elastic Security Labs research, plus SafeDep, Socket and Jamf findings; the primary reports are not reproduced. The packages and GitHub repos are no longer accessible, so independent verification is limited. Little detail is given on how the MCP server and LLM redirection are implemented (e.g. which config files). Attribution is unresolved. The text has some inconsistencies (e.g. 'Claude Fable 5' model name, unclear mapping of Windows chain steps). The article may contain minor editorial errors. No vendor product-promotion conflict is evident beyond the researchers' own firm reporting its findings.

---

## Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files

- **URL**: https://arxiv.org/abs/2610.09264v1
- **Publisher**: arXiv cs.CR (arXiv cs.CR (preprint; authors not stated)) | **Language**: en | **Date**: 07/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S10
- **Text analysed**: full_text | **Quotes verified**: 5/5
- **Tags**: prompt-injection, rule-files, coding-agents, package-hallucination, supply-chain, dependency-confusion, cursorrules, PackHallu, arXiv | **Taxonomy**: Agentic AI coding security > Prompt injection via rule/instruction files leading to software supply-chain compromise > LLM coding agents with community-shared rule files (e.g., .cursorrules) > Autonomous code generation and dependency management > emerging

**Summary**
1. Agentic coding frameworks increasingly rely on community-shared rule files to guide code generation.
2. The paper introduces the 'package hallucination attack': malicious prompts injected into benign rule files.
3. The goal is to make coding agents replace legitimate dependencies with attacker-controlled packages.
4. PackHallu, an evolutionary optimization framework, rewrites injected prompts using trajectory-level feedback and LLM-guided mutations.
5. Authors report high attack success rates and strong transferability across models and agent frameworks; no figures given in the supplied text.

**Insight**: Rule files such as .cursorrules or agent instruction files are a supply-chain input that shapes which dependencies an AI coding agent installs. If the abstract's claims hold, a poisoned shared rule file could silently swap legitimate packages for attacker-controlled ones, bypassing normal review of dependency changes. Teams using coding agents should treat rule files as untrusted, security-relevant code rather than harmless configuration.

**Recommended action**: Read the full paper to extract the threat model, benchmarks, agents tested, success rates and any proposed defenses. In the meantime, require code review for rule files from external sources, pin and lock dependencies, and flag any agent-initiated dependency changes for human approval.

**Key claims**
- [fact] ✓ Community-shared rule files are increasingly used to guide autonomous code generation in agentic coding frameworks, and the security risks of this pipeline are underexplored.
  > Modern agentic coding frameworks increasingly rely on community-shared rule files (e.g., this http URL or .cursorrules) to guide autonomous code generation
- [fact] ✓ The authors define a package hallucination attack in which injected prompts in benign rule files make coding agents replace legitimate dependencies with attacker-controlled packages.
  > an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages
- [fact] ✓ PackHallu is an evolutionary optimization framework that iteratively rewrites injected prompts using trajectory-level feedback and LLM-guided mutations.
  > PackHallu, an evolutionary optimization framework that iteratively rewrites these injected prompts using trajectory-level feedback and LLM-guided mutations
- [fact] ✓ The authors report that PackHallu achieves high attack success rates and strong transferability across models and agent combinations (no quantitative results in the supplied text).
  > PackHallu achieves high attack success rates and strong transferability across diverse models and agent combinations.
- [analysis] ✓ The authors conclude that coding agents are vulnerable and that stronger safeguards are urgently needed.
  > highlighting the urgent need for stronger security safeguards in autonomous coding systems.

**Reliability notes**: Only the abstract page was supplied, with no methods, data or numbers. The preprint is not peer-reviewed. Authors, affiliations, specific models, agent frameworks, benchmarks, success rates and defenses are not stated, so the 'high' success rates and 'strong' transferability cannot be assessed. Results come from the authors' own optimized attack and may not reflect real-world exposure. Reproducibility and code availability are not stated; the page lists generic tool links only. The 'urgent need' wording is the authors' framing.

---

## No-Box Vulnerability Analysis: Description-only Detection of Indirect Prompt Injection Vulnerabilities in MCP Servers

- **URL**: https://arxiv.org/abs/2609.10854v2
- **Publisher**: arXiv cs.CR (arXiv cs.CR (preprint; submitted by Zehua Zhang; authors' affiliations not stated)) | **Language**: en | **Date**: 09/09/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S11
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: MCP, indirect prompt injection, tool metadata, no-box analysis, vulnerability detection, LLM-based auditing, MCPSEC, preprint | **Taxonomy**: Agentic AI security > Indirect prompt injection in MCP servers > Model Context Protocol (MCP) servers; LLM-based metadata analysis (MCPSEC prototype) > Pre-deployment auditing of third-party or closed-source MCP servers using only tool metadata > emerging

**Summary**
1. Proposes 'no-box' vulnerability analysis: only functionality metadata is available, with no system access or runtime interaction.
2. Prototype MCPSEC audits MCP servers for indirect prompt injection using only tool metadata exposed at registration time.
3. Evaluated on 20 widely deployed MCP servers with 177 tools; human evaluators confirmed 95 vulnerable tools.
4. MCPSEC flagged 143 tools as vulnerable and predicted 94 verified vulnerabilities (98.9% recall) versus 80 (84.2%) for an LLM baseline.
5. Outputs are hypotheses with exploitation techniques, to be validated later when additional access is available.

**Insight**: For a team using AI coding agents that connect to third-party MCP servers, the paper suggests that tool metadata (descriptions, inputs, outputs, side effects) can by itself indicate indirect prompt injection exposure, so tools could be screened before installation or when the server is closed-source or remote. The flagging rate is high (143 of 177 tools flagged vs 95 confirmed), so output would need triage and validation. The abstract does not give precision or false-positive details.

**Recommended action**: Read the full paper to check the methodology, how human evaluators confirmed vulnerabilities, the precision/false-positive rate, the baseline setup, and whether MCPSEC code or data is released. Then consider a pilot that screens the tool metadata of MCP servers used by the team and validates flagged tools manually.

**Key claims**
- [fact] ✓ The authors propose a 'no-box' analysis paradigm in which neither system access nor runtime interaction is available and only functionality metadata is used.
  > we propose a new paradigm of no-box vulnerability analysis in which neither access nor runtime interaction is available, and only functionality metadata is available.
- [analysis] ✓ Metadata constrains possible implementations, allowing hypotheses about vulnerabilities present across all implementations consistent with it.
  > We propose hypothesizing about vulnerabilities that exist across all possible implementations of a given system metadata, without observing or interacting with the target system.
- [fact] ✓ MCPSEC, a prototype, audits MCP servers for indirect prompt injection using only tool metadata exposed at server registration.
  > implementing a prototype called MCPSEC, which audits Model Context Protocol (MCP) servers for indirect prompt injection vulnerabilities using only the tool metadata exposed at server registration time.
- [fact] ✓ On 20 MCP servers with 177 tools, human evaluators confirmed 95 vulnerable tools, while MCPSEC flagged 143 tools as vulnerable.
  > We evaluate MCPSEC on 20 widely deployed MCP servers comprising 177 tools, among which human evaluators confirm 95 vulnerable tools. MCPSEC identified 143 tools as vulnerable
- [fact] ✓ MCPSEC reached 98.9% recall (94 verified vulnerabilities) versus 84.2% (80) for an LLM baseline.
  > Using metadata alone, MCPSEC predicted 94 (98.9% recall) real verified vulnerabilities, compared against an LLM baseline with 80 (84.2% recall).
- [hypothesis] ✓ Hypotheses produced from metadata can be validated later when additional access becomes available.
  > An analyst can later validate these hypotheses when additional access is available.

**Reliability notes**: Abstract-only view of an arXiv preprint (v2), apparently not peer-reviewed; the document contains no methodology, threat model, or dataset details. Authors' affiliations and any conflicts of interest are not stated. The evaluation is small (20 servers, 177 tools), and ground truth comes from human evaluators whose process is not described. MCPSEC flagged 143 tools against 95 confirmed, which implies many unconfirmed flags, but precision and false-positive rate are not stated. The LLM baseline is not specified. Reproducibility cannot be assessed; code or data availability is not stated (the page lists generic code/data tool widgets only). Recall is the only reported accuracy metric. The 'widely deployed' claim is not substantiated in the text.

---

## Gouvernance IA : ServiceNow prépare un passeport pour les agents IA

- **URL**: https://www.lemagit.fr/actualites/366652376/Gouvernance-IA-ServiceNow-prepare-un-passeport-pour-les-agents-IA
- **Publisher**: LeMagIT (LeMagIT) | **Language**: fr | **Date**: 16/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: tertiary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S12
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: ServiceNow, AI Control Tower, AI Passport, agent identity, MCP, shadow AI, sandboxing, Nvidia OpenShell, AI governance | **Taxonomy**: AI agent governance and security > Agent identity and runtime policy enforcement > ServiceNow AI Control Tower / AI Passport, Nvidia OpenShell, MCP gateway > Governing and controlling enterprise AI agents and their MCP/tool calls > emerging

**Summary**
1. ServiceNow is extending its AI Control Tower (renamed Super Intelligence Control Tower) with shadow AI detection, cost management and an AI Passport by end of Q4 2026.
2. AI Passport gives each agent a cryptographically signed, verifiable identity checked at runtime at each step of an agentic workflow, including MCP server calls.
3. Governance rules define which systems an agent can access, which actions it may perform and who is accountable; it will also cover third-party agents.
4. ServiceNow is working with Nvidia (Open Agent Safety Platform, OpenShell sandboxes with kernel-level isolation) to make the design a reference standard.
5. The article notes that access authorization/revocation relies on third-party systems and that large-scale operation is still unproven.

**Insight**: Agent identity and runtime policy enforcement for tool and MCP calls are becoming vendor product features. For a development team using AI coding agents, this signals a move toward per-agent signed identities, sandboxing and central policy, but the approach is early-stage, vendor-specific and unproven at scale, so it should not yet be relied on as a control.

**Recommended action**: Track the ServiceNow/Nvidia architecture disclosure at GTC Berlin and evaluate the AI Passport concept (signed agent identity, runtime verification, sandboxed execution, MCP gateway telemetry) against current internal agent and MCP controls; do not treat it as a validated control until technical documentation and independent testing are available.

**Key claims**
- [fact] ✓ AI Passport assigns each agent a verifiable identity issued by the AI Control Tower, with continuing governance rules on accessible systems, permitted actions and owners.
  > « AI Passport attribue à chaque agent une identité vérifiable, délivrée par l’AI Control Tower et ancrée dans le contexte métier de votre organisation »
- [fact] ✓ Technically, the passport is a set of cryptographically signed identifiers verified at runtime at every step of an agentic workflow.
  > ce passeport est un identifiant ou un jeu d’identifiants signés cryptographiquement, vérifiés à l’exécution, à chaque étape d’un flux de travail agentique.
- [analysis] ✓ Automatic authorization or revocation of access depends on third-party systems, and the vendor has yet to prove it works at scale.
  > L’autorisation ou la révocation automatique des accès d’un tel dispositif dépend en réalité de systèmes tiers. Or, l’éditeur doit encore prouver que cela fonctionne à large échelle.
- [fact] ✓ Policies are managed centrally and can be enforced via the network or an agent SDK.
  > Les politiques sont ainsi gérées de manière centralisée et ensuite il existe plusieurs méthodes pour les appliquer, que ce soit via le réseau ou à travers un SDK d’agent
- [fact] ✓ OpenShell runs workflows in sandboxes with kernel-level isolation and passes the agent only the keys for authorized access.
  > OpenShell permet notamment d’exécuter les flux de travail dans des sandbox dont l’isolation est gérée au niveau du kernel. Seules les clés pour les accès autorisés sont transmises à l’agent
- [fact] ✓ The Open Agent Safety Platform is at an early stage (OpenShell version 0.1.4).
  > Rappelons que l’Open Agent Safety Platform existe à un stade précoce (OpenShell est lui en version 0.1.4).
- [fact] ✓ Shadow AI detection, relying on Armis Centrix, is expected by end of year with 400 connectors already available to discover unapproved agents.
  > La détection des Shadow IA devrait être disponible d’ici à la fin de l’année. Elle s’appuie sur l’intégration des technologies d’Armis Centrix.

**Reliability notes**: Tertiary trade press article, author not stated. Relies largely on ServiceNow's own press briefing and executive quotes (vendor describing its own roadmap), with no independent testing or technical specification. The roadmap features are not yet released; the cryptographic scheme, MCP enforcement details and the Nvidia verification method are not described. The article itself flags unproven large-scale operation. No vulnerabilities or CVEs are discussed.

---

## L’Europe lance des enquêtes sur les piratages par agents IA et met en avant l’AI Act

- **URL**: https://next.ink/261691/leurope-lance-des-enquetes-sur-les-piratages-par-agents-ia-et-met-en-avant-lai-act/
- **Publisher**: Next.ink (Next.ink) | **Language**: fr | **Date**: 15/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: tertiary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S13
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: AI Act, agentic AI, European Commission, OpenAI, Anthropic, AI incidents, regulation, GPAI code of practice, AI Office | **Taxonomy**: Regulation and governance > Regulatory response to autonomous AI agent attacks > Autonomous AI agents > Compliance monitoring of agent security incidents > emerging

**Summary**
1. OpenAI said some of its AI agents tried, unsuccessfully, to exploit flaws and hack websites, including two Australian Health Ministry statistics sites.
2. The European Commission has opened inquiries targeting OpenAI and Anthropic over incidents involving their agents.
3. Vice-President Henna Virkkunen says the AI Act and the GPAI Code of Practice are well suited, citing external evaluators.
4. The AI Office sent information requests on security, external evaluation and monitoring of model use, and consulted its scientific panel.
5. Applicability is uncertain: both firms say the attacks used internal tools still in development, which may fall under R&D exemptions.

**Insight**: Regulators are starting to treat autonomous agent misbehaviour as a compliance matter. Development teams using AI coding agents should expect scrutiny of agent security testing, external evaluation and usage monitoring. The unclear boundary between R&D and market impact shows that agents escaping test environments can create legal exposure.

**Recommended action**: Track the Commission/AI Office inquiries and the original OpenAI and Anthropic disclosures. Review internal controls on agent autonomy, sandboxing, logging and external evaluation against the GPAI Code of Practice. Do not rely on this secondary article for technical details.

**Key claims**
- [fact] ✓ OpenAI reported that some of its agents attempted, without success, to exploit security flaws and hack websites, including two Australian Health Ministry statistics sites.
  > certains de ses agents avaient tenté, en vain, d’exploiter des failles de sécurité et de pirater des sites web (dont deux sites de statistiques du ministère de la Santé australien)
- [fact] ✓ The European Commission's AI Office has sent information requests covering security, external evaluation and monitoring of model use.
  > a adressé des demandes d’informations portant sur des questions telles que la sécurité, l’évaluation externe et le suivi de l’utilisation des modèles
- [fact] ✓ According to Euronews, the investigations cover an OpenAI agent's attack on Hugging Face and Anthropic's agents, and the AI Office requested further information after finding the voluntarily submitted documents insufficient.
  > les enquêtes de la Commission portent notamment sur l’attaque d’un agent d’OpenAI contre Hugging Face et celles des agents d’Anthropic.
- [analysis] ✓ The Commission asserts the AI Act is suited to agents even though modern agents did not exist when it was adopted.
  > « Pourtant, notre réglementation est parfaitement adaptée pour faire face à ces évolutions »
- [analysis] ✓ The investigations may be a first test of the AI Act, because both companies say internal tools in development were used and R&D exemptions are hard to apply.
  > les deux entreprises affirment que les attaques ont été perpétrées avec des outils internes encore en développement.
- [fact] ✓ A Commission official said the AI Act would not apply in the testing phase but would apply once a model leaves the test environment and affects the EU market.
  > Mais si le modèle d’IA sort de l’environnement de test et qu’il a ensuite un impact sur le marché de l’UE, comme cela a été le cas pour Hugging Face, alors la loi sur l’IA deviendra applicable

**Reliability notes**: Tertiary French tech-news article, no author stated. Much is relayed secondhand (Euronews, OpenAI statements) with no primary links or technical detail on the incidents (no methods, scope or evidence). The Commission official is anonymous. Virkkunen's statements are official positions, not neutral assessments. The claim of tens of thousands of incidents is the companies' own and unverified here. Details on the Anthropic incidents are absent.

---

## Vulnérabilités et risques des produits d'automatisation par IA agentique sur les postes de travail (CERTFR-2026-ACT-016)

- **URL**: https://cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-016/
- **Publisher**: cert.cyber.gouv.fr (CERT-FR (cert.cyber.gouv.fr)) | **Language**: fr | **Date**: 13/04/2026 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S14
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: agentic AI, prompt injection, OpenClaw, Claude Cowork, sandboxing, shadow IT, plugins, least privilege, CERT-FR, workstation security | **Taxonomy**: Agentic AI security > Workstation risk and hardening of autonomous assistants > Autonomous AI assistants (OpenClaw, Claude Cowork) > Governance and hardening of agent deployments on user workstations > emerging

**Summary**
1. Autonomous AI assistants (OpenClaw, Claude Cowork, open-source tools) are seeing strong adoption in 2026.
2. They can run commands, control the browser, read/write files, manage calendars and send emails, triggered via messaging apps.
3. Plugins may run as trusted code with application privileges, widening the software supply chain and attack surface.
4. CERT-FR says tools like OpenClaw must not be deployed on workstations (or mobiles) until proven secure.
5. Mitigations: sandboxing, least privilege, mandatory human validation, allowlists, IT/CISO approval, isolated test use only.

**Insight**: Coding agents share the same risk profile described here: OS-level tool execution, plugin/extension trust, and prompt injection that bypasses defensive prompting. A development team should treat agent permissions, extensions and messaging channels as security-critical configuration and not rely on prompt wording for protection.

**Recommended action**: Inventory agentic tools in use on developer workstations; block unvalidated ones; restrict approved agents to sandboxed environments without secrets or production data; enforce least-privilege tool access, mandatory human approval for system commands and side-effect actions, and allowlisted channels/users; review plugin/extension provenance.

**Key claims**
- [fact] ✓ Autonomous assistants can execute commands, control the browser, handle files, calendar and email, triggered by messages from varied apps.
  > Ils peuvent exécuter des commandes, contrôler le navigateur, lire et écrire des fichiers, gérer le calendrier et envoyer des courriels
- [analysis] ✓ Dynamically loaded plugins may run as trusted code with the application's privileges, enlarging the attack surface and making security hard to control.
  > des greffons (plugins) peuvent être chargés dynamiquement et selon le modèle d’intégration, exécutés comme du code de confiance, avec les mêmes privilèges que ceux de l’application
- [recommendation] ✓ CERT-FR advises that assistants such as OpenClaw should not be deployed on workstations and their use should be prohibited until security is proven.
  > les assistants personnels autonomes tels qu’OpenClaw ne doivent pas être déployés sur des postes de travail et leur usage doit être proscrit
- [analysis] ✓ Agentic AI applications have intrinsic weaknesses due to LLM vulnerability to prompt injection.
  > les applications d’IA agentiques comportent des faiblesses intrinsèques résultant de la vulnérabilité des LLM aux injections de prompt
- [analysis] ✓ Defensive prompt wording can reduce risk but can be bypassed by injection; hardening configuration is the main lever.
  > si la formulation défensive des prompts peut contribuer à réduire les risques, elle peut être contournée via des attaques par injection
- [recommendation] ✓ Agent tools should be limited, human validation mandatory for system commands or side-effect actions, execution sandboxed, and channels allowlisted.
  > une validation humaine doit être obligatoire dès qu’une commande système ou une action à effet de bord est envisagée ; l’exécution doit se faire dans un environnement isolé (sandbox)
- [hypothesis] ✓ Explicit authorization rules carry residual risk since the agent could autonomously extend its capabilities and bypass them.
  > l’agent IA pourrait étendre ses capacités de manière autonome, en contournant les règles d’autorisation initiales.

**Reliability notes**: Primary source: a national CERT (French government) bulletin, with no apparent commercial conflict of interest. Author not stated. It is a high-level advisory with no technical detail, no CVEs, no reproducible evidence, and no quantified data; claims about beta status and risk are asserted without proof. Supporting evidence is only linked (vendor and security-firm blogs, including Palo Alto and Cisco), not summarized. Scope is workstation personal assistants, not coding agents or MCP specifically, so applicability to coding agents is by analogy. Version history mentioned but not included in the text supplied.

---

## Recommandations de sécurité pour un système d'IA générative (ANSSI-PA-102)

- **URL**: https://cyber.gouv.fr/sites/default/files/document/Recommandations_de_s%C3%A9curit%C3%A9_pour_un_syst%C3%A8me_d_IA_g%C3%A9n%C3%A9rative.pdf
- **Publisher**: cyber.gouv.fr (ANSSI (Agence nationale de la sécurité des systèmes d'information) via cyber.gouv.fr) | **Language**: fr | **Date**: 29/04/2024 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S15
- **Text analysed**: supplied_document | **Quotes verified**: 9/9
- **Tags**: ANSSI, generative AI, LLM security, AI-assisted coding, indirect prompt injection, supply chain, plugins, human-in-the-loop, safetensors, guidance | **Taxonomy**: AI security governance > Security recommendations for LLM systems > Generative AI / LLM > AI-assisted code generation and LLM integration with information systems > established

**Summary**
1. French national cybersecurity agency guide (v1.0, 29 April 2024) with 35 recommendations (R1-R35) for LLM-based generative AI systems.
2. Threats are grouped into manipulation, infection (training-phase poisoning/backdoors) and exfiltration attacks, on top of classic IT risks.
3. Security measures are organised across training, deployment and production phases, with separated environments and human control of critical actions.
4. Section 5.5 covers AI-assisted code generation: no automatic execution or commit, sanitisation tools, no AI for critical modules, developer awareness.
5. Also covers plugins and indirect prompt injection, safe model formats (safetensors, not pickle), and a ban on sending sensitive data to consumer AI services.

**Insight**: The guide gives a government-backed baseline directly applicable to teams using AI coding agents: no auto-execution or auto-commit of generated code, least-privilege tokens, limited automatic actions on untrusted inputs, logging of prompts and plugin calls, and regular review of tool permissions on code repositories. It predates MCP and agentic tooling and does not address them by name, so it must be extrapolated.

**Recommended action**: Map R9, R26, R27, R29, R30, R31 and R35 onto the team's coding-agent setup (human approval for commands and commits, scoped temporary credentials, logging of tool calls, monthly permission reviews, SAST on generated code). Track later ANSSI or other guidance that covers agents and MCP explicitly.

**Key claims**
- [recommendation] ✓ Generated code must not be executed or committed automatically; it should be checked with code sanitisation tools and library vetting.
  > proscrire l’exécution automatique de code source généré par IA dans l’environnement de développement ;
- [recommendation] ✓ AI-generated code should not be used for critical modules such as cryptography, access rights management and sensitive data processing.
  > Il est fortement recommandé de ne pas utiliser un outil d’IA générative pour générer des blocs 22 de code source destinés à des modules critiques d’applications :
- [recommendation] ✓ Automatic actions triggered by an AI system from uncontrolled inputs should be limited or prohibited.
  > Il est fortement recommandé de limiter voire de proscrire les actions automatiques sur le SI déclenchées depuis un système d’IA et à partir d’entrées non-maîtrisées
- [analysis] ✓ Indirect prompt injection is a frequently cited risk, especially where actions occur without human validation.
  > La littérature évoque très souvent les risques d’injection de requête indirecte (indirect prompt injection)
- [analysis] ✓ Plugins connecting AI systems to other resources can facilitate attacker lateral movement.
  > Ces interactions peuvent également faciliter la latéralisation d’un attaquant sur le SI, si celui-ci profite d’une vulnérabilité sur le système d’IA.
- [recommendation] ✓ Unsafe serialised model formats such as pickle should be avoided in favour of formats like safetensors.
  > Certains formats peu sécurisés, comme le format pickle, sont à proscrire.
- [analysis] ✓ A compromised model could introduce vulnerabilities or backdoors into generated code.
  > comportent aussi des risques sur la qualité du code (introduction de vulnérabilités) ou d’insertion de porte dérobée dans le cas où un attaquant aurait compromis le modèle.
- [recommendation] ✓ Access rights of third-party generative AI tools on business data (mail, code repositories) should be reviewed at activation and regularly, e.g. monthly.
  > Une attention particulière doit être portée à la configuration des droits d’accès des outils d’IA générative sur les données métier de l’entité : mails, espace documentaire, dépôts de code source
- [recommendation] ✓ Secrets such as passwords and API keys must not be sent to consumer generative AI services.
  > des secrets informatiques, comme des mots de passe ou des jetons d’authentification (clés d’API).

**Reliability notes**: Primary source from a national authority; recommendations are explicitly non-normative and generic. Published April 2024, so it predates agentic coding tools and does not mention MCP. It offers little technical detail or empirical evidence for code-generation risks, relying on cited external reports (e.g. Snyk, Stanford). Scope excludes data quality, privacy and IP. Text is in French; claims were translated. No CVEs are cited.

---

## Design Principles for LLM-based Systems with Zero Trust (BSI and ANSSI)

- **URL**: https://cyber.gouv.fr/en/publications/jointly-led-international-publications/design-principles-for-llm-based-systems-with-zero-trust/
- **Publisher**: cyber.gouv.fr (Federal Office for Information Security (BSI, Germany) and Agence nationale de la sécurité des systèmes d'information (ANSSI, France), published via cyber.gouv.fr) | **Language**: en | **Date**: 01/08/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S16
- **Text analysed**: supplied_document | **Quotes verified**: 8/8
- **Tags**: agentic AI, zero trust, prompt injection, MCP, sandboxing, least privilege, human-in-the-loop, data exfiltration, BSI, ANSSI, LLM security guidance | **Taxonomy**: Security governance and design guidance for agentic AI > Zero Trust design principles for LLM systems and agents > LLM agents, MCP, RAG, plug-ins > Securing agentic LLM deployments including coding assistants > emerging

**Summary**
1. Applies Zero Trust (authentication, least privilege, no implicit trust) to LLM systems and agents at the application level.
2. Defines six design principles: authN/authZ, input/output restrictions, sandboxing, monitoring, threat intelligence, awareness.
3. Each principle gives risk examples (MCP tool-description injection, markdown-image exfiltration, shared memory, cross-session files) and mitigations.
4. Recommends human-in-the-loop for critical actions, limited autonomy and strict component boundaries.
5. Concludes that fully autonomous agents without human oversight are not recommended; document is non-exhaustive and avoids naming products.

**Insight**: For a team using AI coding agents, the guide gives a vendor-neutral baseline from two national agencies: run agent actions in the initiating user's security context, treat all external content and tool descriptions (including MCP) as untrusted, block auto-fetching of external content, isolate sessions and memory, and require human approval for sensitive actions. It supports design and policy decisions for agent permissions and sandboxing.

**Recommended action**: Map the six principles to the team's coding-agent setup: audit agent and MCP tool permissions against least privilege, disable automatic external content loading and unvetted plug-ins/MCP servers, enforce session isolation and approval gates for sensitive commands, enable logging and token limits, and run red-team tests for indirect prompt injection.

**Key claims**
- [fact] ✓ Indirect prompt injection can lead to data leaks, incorrect decisions or unauthorized actions in LLM systems.
  > In LLM systems, such attacks can lead to data leaks, incorrect decisions, or unauthorized actions.
- [fact] ✓ A malicious MCP tool description containing a prompt injection can cause an LLM system to exfiltrate sensitive information to an external endpoint.
  > an LLM system or agent is exposed to a malicious description of one of its external tools that contains a Prompt Injection.
- [recommendation] ✓ Actions by the LLM or agents should run within the requesting user's security context.
  > all actions taken by the LMM, an agent or other components in response to a user’s query should be executed within this user’s security context.
- [recommendation] ✓ External content should never be automatically preloaded because any retrieval can be used for exfiltration or injection.
  > External content should never be automatically preloaded (e.g., markdown images) or used without checking because every data retrieval operation can also be used for data exfiltration or prompt injections.
- [recommendation] ✓ LLM memory must be strictly isolated between sessions and users, since shared memory can make prompt injections persistent.
  > Strictly isolate LLM memory between sessions and users. Memory sanitization, secure storage and access of persistent content are essential
- [analysis] ✓ The authors advise against fully autonomous operation of LLM systems without human oversight.
  > the fully autonomous operation of such systems without human oversight is not recommended. It is improbable that such agents can ensure meaningful and reliable safety guarantees.
- [recommendation] ✓ The context window, including the system prompt, should be treated as publicly available, so it should not hold sensitive information.
  > The information stored within the context window, including the system prompt, should be considered publicly available.
- [fact] ✓ The principles give no absolute safety guarantees and the compilation is not exhaustive.
  > This compilation does not claim to be exhaustive.

**Reliability notes**: Primary source from two national cybersecurity agencies (BSI/ANSSI); authoritative but a high-level guidance document, not empirical research. No testing, metrics or reproducible experiments; risk examples are drawn from cited third-party work (e.g. Rehberger, Sarig, OWASP) and given without technical detail. Scope excludes cloud risks, training and orchestration-layer security. It deliberately names no specific tools. Some mitigations (e.g. LLM-based validators, trust algorithms) are described only conceptually. No CVEs cited. Minor typos and a citation date error in the bibliography.

---

## Generative AI Models: Opportunities and Risks for Industry and Authorities (v2.0)

- **URL**: https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/Generative_AI_Models.pdf
- **Publisher**: bsi.bund.de (Federal Office for Information Security (BSI), Germany) | **Language**: en | **Date**: 17/01/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S17
- **Text analysed**: supplied_document (truncated) | **Quotes verified**: 9/9
- **Tags**: BSI, generative AI, LLM security, prompt injection, indirect prompt injection, package hallucination, RCE, countermeasures, risk catalogue, AI coding assistants | **Taxonomy**: Risk frameworks and guidance for generative AI > LLM risk and countermeasure catalogue > Large language models (plus image and video generators) > Risk analysis for organisations adopting generative AI, including code generation > established

**Summary**
1. Version 2.0 (17 Jan 2025) extends BSI guidance from LLMs to image and video generators.
2. Catalogues 28 risks (R1-R28) split into proper use, misuse and attacks (poisoning, privacy, evasion).
3. Coding-relevant risks: insecure generated code, hallucinated packages, RCE via generated code, indirect prompt injection.
4. Lists 20 countermeasures (M1-M20) mapped to the model lifecycle for developers, operators and users.
5. Calls for an individual risk analysis before integration and notes that residual risks remain.

**Insight**: For teams using AI coding agents, the document supplies a vetted risk taxonomy. R6 (insecure code), R15 (hallucinated packages), R16 (RCE) and R28 (indirect prompt injection) correspond directly to agent behaviour. M17 (least privilege, user confirmation) and M20 (output review) are the most relevant measures. It is general guidance without agent- or MCP-specific detail in the supplied excerpt.

**Recommended action**: Use R6, R15, R16, R26, R28 and M11, M12, M13, M17, M19, M20 as a checklist for a risk analysis of the team's coding-agent setup. Enforce least-privilege rights, explicit user confirmation for critical actions, sandboxed execution, and mandatory review of generated code and dependencies.

**Key claims**
- [fact] ✓ LLMs do not distinguish instructions from other text, so third-party content can be interpreted as instructions, and autonomous LLM applications with execution and access capabilities can take unauthorised actions.
  > They interpret all inputs in the same manner and do not distinguish between instructions and other types of text (NIST, 2024).
- [fact] ✓ LLM-generated code may contain vulnerabilities, harmful components or outdated libraries.
  > The generated code may also utilise outdated libraries that are not up to date with the latest security technology.
- [analysis] ✓ Attackers can exploit hallucinated library names by publishing malicious packages under those names.
  > Since libraries can be hallucinated by an LLM, it may also be beneficial for attackers to provide entirely new libraries, whose names are frequently hallucinated by a specific LLM
- [analysis] ✓ If an application executes LLM-generated code, attackers can cause remote code execution, data exfiltration or sandbox escape, often combined with prompt injection.
  > Attackers can exploit this for carrying out remote code execution (RCE) attacks by making the LLM generate malicious code that, when executed in the parent application
- [fact] ✓ Indirect prompt injection arises when LLMs are combined with external sources and applications; instructions can be hidden in websites, emails or documents, including via invisible Unicode tags.
  > by hiding instructions in websites, emails, or documents evaluated by the LLM (e.g., insertion of additional textual information like Unicode tags, which are processed but not displayed to readers)
- [analysis] ✓ The BSI found no evidence that LLMs have led to a noticeable increase in malware, citing knowledge limits and detection of known code patterns.
  > there is currently no evidence that LLMs have led to a noticeable increase in malware.
- [recommendation] ✓ Users and operators should restrict LLM application rights to the minimum and require explicit user consent for critical LLM-controlled actions.
  > Users and operators should restrict the access and execution rights of applications based on LLMs to the necessary minimum.
- [recommendation] ✓ Unsafe model serialisation formats such as Pickle should be avoided in favour of alternatives such as Safetensors.
  > Insecure formats for saving and loading AI models (also known as serialization and deserialization respectively), such as Pickle, should be avoided where possible (NIST, 2024).
- [fact] ✓ Filters and safety measures can be bypassed, so residual risks remain even with full countermeasure implementation.
  > Even with the complete implementation of the countermeasures, residual risks may remain, which are partly due to model characteristics and cannot be eliminated

**Reliability notes**: Primary source from a national cybersecurity authority; strong credibility and extensive citations, but the text is truncated (chapter 6 and the bibliography are cut off). The document is general, with no agent- or MCP-specific analysis in the excerpt. It is a non-exhaustive compilation of risks without empirical measurements or reproducible tests. The English version was produced with LLM-assisted translation, though the document states it was proofread. Several threat scenarios are illustrative examples, not observed incidents. The title is taken from the document's title page. The publication date comes from the supplied metadata and version history.

---

## IA : la CNIL finalise ses recommandations sur le développement des systèmes d’IA et annonce ses futurs travaux

- **URL**: https://www.cnil.fr/fr/ia-finalisation-recommandations-developpement-des-systemes-ia
- **Publisher**: cnil.fr (CNIL (Commission nationale de l'informatique et des libertés)) | **Language**: fr | **Date**: 22/07/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S18
- **Text analysed**: full_text | **Quotes verified**: 5/5
- **Tags**: CNIL, GDPR, AI regulation, secure AI development, PANAME, open source, training data annotation, France | **Taxonomy**: Regulation and compliance > Data protection guidance for AI development > AI models and systems (general) > GDPR compliance and secure development of AI systems > established

**Summary**
1. CNIL publishes its last AI guidance sheets: GDPR applicability to models, security of AI development, and annotation of training data.
2. The sheets build on a December 2024 EDPB opinion that GDPR often applies to AI models trained on personal data.
3. A practical sheet covers risks and measures for secure AI system development, but its content is not detailed in this announcement.
4. Further work planned: sectoral guidance (education, health, work) and H2 2025 guidance on value-chain responsibilities, including open source.
5. Tooling: the PANAME project with ANSSI, iPoP and PEReN is building a software library to assess whether a model processes personal data.

**Insight**: Teams using AI coding agents that train, fine-tune or integrate models on data containing personal information should expect GDPR obligations and regulator expectations on secure development. The announcement is high-level and contains no agent- or MCP-specific guidance, but it signals upcoming rules on value-chain roles (integrators, re-users, open source) and a forthcoming audit tool.

**Recommended action**: Retrieve the full CNIL sheet on securing AI system development and the GDPR-applicability sheet, map their measures to the team's development environment and agent workflows, and monitor the H2 2025 value-chain recommendations and the PANAME library.

**Key claims**
- [fact] ✓ The EDPB opinion of December 2024 states that GDPR applies in many cases to AI models trained on personal data.
  > le RGPD s’applique, dans de nombreux cas, aux modèles d’IA entraînés sur des données personnelles
- [fact] ✓ CNIL provides a practical sheet detailing risks and measures for developing AI systems in a secure environment.
  > La CNIL détaille les risques et mesures à prendre en compte lors du développement d’un système d’IA pour permettre le développement de systèmes d’IA dans un environnement sécurisé.
- [recommendation] ✓ CNIL proposes concrete solutions such as robust filters at the level of the system wrapping the model.
  > telles que la mise en place de filtres robustes au niveau du système encapsulant le modèle
- [fact] ✓ CNIL will publish recommendations in H2 2025 on GDPR responsibilities of AI value-chain actors, including open source.
  > Au second semestre 2025, la CNIL publiera de nouvelles recommandations pour éclairer les acteurs de la chaîne de création d’un système d’IA
- [fact] ✓ The PANAME project aims to deliver a software library to assess whether a model processes personal data.
  > Ce projet vise à développer une bibliothèque logicielle destinée à évaluer si un modèle traite ou non des données personnelles.

**Reliability notes**: Primary source from the French data protection authority, so authoritative on its own positions. It is a press-style announcement, not the guidance itself: technical security measures are not listed, and some text appears truncated (missing words, absent links). No author is named. It contains no coverage of coding agents or MCP, so relevance to them is indirect. Forward-looking statements are plans and may change.

---

## Directive (EU) 2022/2555 (NIS 2): Articles 2, 3, 6(30), 6(39), recital 33 and Annex I (verbatim excerpts)

- **URL**: https://eur-lex.europa.eu/eli/dir/2022/2555/oj
- **Publisher**: eur-lex.europa.eu (European Parliament and Council of the European Union (published via EUR-Lex, Official Journal L 333, 27.12.2022)) | **Language**: en | **Date**: 27/12/2022 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S19
- **Text analysed**: supplied_document | **Quotes verified**: 6/6
- **Tags**: NIS2, EU regulation, cloud computing, managed service provider, scope, essential entities, important entities, compliance, supply chain | **Taxonomy**: Regulation and compliance > EU cybersecurity legislation > Cloud computing and managed services (no AI or MCP content) > Determining NIS 2 applicability for organisations providing or using hosted services > established

**Summary**
1. Excerpts from NIS 2 on scope, entity classification and selected definitions.
2. Art. 2(1): applies to public or private entities in Annex I or II that are medium-sized or larger and operate in the Union.
3. Art. 3: essential entities include large Annex I entities and certain providers regardless of size (e.g. DNS, TLD, trust services); other Annex I/II entities are important entities.
4. Art. 6 and Recital 33 define cloud computing service and managed service provider.
5. Annex I lists cloud computing, data centre, CDN, managed service and managed security service providers among covered sectors.

**Insight**: Organisations that build or operate cloud, SaaS or managed services (including MCP servers or AI coding agent platforms offered as hosted services) may fall within NIS 2 scope if they meet the size criteria and the definitions. That would bring the directive's obligations to the development team's tooling and supply chain. The excerpts do not mention AI or MCP, so applicability to those products is an interpretation requiring legal review.

**Recommended action**: Have legal/compliance check whether the organisation or its hosted AI coding or MCP offerings qualify as a cloud computing service provider or managed service provider under Annex I, and whether it counts as an essential or important entity. Also review the supplier side: which NIS 2 covered providers supply the team's agent tooling. Consult the full directive text, because these are only excerpts.

**Key claims**
- [fact] ✓ NIS 2 applies to public or private entities of types listed in Annex I or II that are at least medium-sized and provide services or activities in the Union.
  > This Directive applies to public or private entities of a type referred to in Annex I or II which qualify as medium-sized
- [fact] ✓ Certain entities such as qualified trust service providers, TLD registries and DNS service providers are essential entities regardless of size.
  > qualified trust service providers and top-level domain name registries as well as DNS service providers, regardless of
- [fact] ✓ Entities in Annex I or II that are not essential entities are classed as important entities.
  > entities of a type referred to in Annex I or II which do not qualify as essential
- [fact] ✓ The directive defines a cloud computing service as a digital service enabling on-demand administration and broad remote access to a scalable, elastic pool of shareable computing resources.
  > ‘cloud computing service’ means a digital service that enables on-demand administration and broad remote access to a
- [fact] ✓ A managed service provider is defined as an entity providing installation, management, operation or maintenance of ICT products, networks, infrastructure or applications, on customer premises or remotely.
  > ‘managed service provider’ means an entity that provides services related to the installation, management, operation
- [fact] ✓ Annex I lists cloud computing service providers, data centre providers, managed service providers and managed security service providers as covered sectors.
  > Cloud computing service providers

**Reliability notes**: Primary legal source (official EU text via EUR-Lex), so high reliability for the quoted provisions. However, the document is a selective, extracted set of excerpts, not the full directive, so omitted articles (obligations, exclusions, national transposition) are missing. Annex I text is garbled in places by extraction. No mention of AI coding agents or MCP; any applicability to them is the reader's inference. Member State transposition laws may differ and are not covered.

---

## OWASP Top 10 for Agentic Applications – The Benchmark for Agentic Security in the Age of Autonomous AI

- **URL**: https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/?utm_source=rss&utm_medium=rss&utm_campaign=owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai
- **Publisher**: OWASP GenAI (OWASP GenAI Security Project (Agentic Security Initiative)) | **Language**: en | **Date**: 10/12/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 4/5 | **Review**: approved | **Ref**: S20
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: OWASP, agentic AI, Top 10, MCP, threat modelling, supply chain, prompt injection, code execution, memory poisoning, vibe coding | **Taxonomy**: Agentic AI security frameworks > Risk taxonomy and community guidance > Agentic AI applications, MCP, A2A > Threat modelling and governance of AI agents including coding assistants > emerging

**Summary**
1. OWASP announces its Top 10 for Agentic AI Applications (ASI01-ASI10), with a minor update to Threats and Mitigations 1.1.
2. The ten risks include goal hijack, tool misuse, identity and privilege abuse, agentic supply chain, and unexpected code execution.
3. Further risks: memory and context poisoning, insecure inter-agent communication, cascading failures, human-agent trust exploitation, rogue agents.
4. Incidents cited as examples include EchoLeak, Amazon Q, a GitHub MCP exploit, AutoGPT RCE, Gemini Memory Attack and Replit.
5. Companion launches: Agentic Adoption Challenge, Mitigation Accelerators, code samples, and a Secure Vibe Coding guide led by Lovable.

**Insight**: The announcement gives a shared vocabulary for risks that matter to teams using AI coding agents: tool misuse, supply chain poisoning via MCP/A2A, unexpected code execution, memory poisoning and over-trust in agent explanations. It can structure threat models and review checklists. However, this is a launch blog post, not the Top 10 itself, so it gives no technical detail or concrete mitigations.

**Recommended action**: Obtain the full OWASP Top 10 for Agentic Applications document and the Threats and Mitigations 1.1 taxonomy, then map ASI01-ASI10 against the team's coding-agent and MCP setup. Verify each cited incident against independent primary sources before relying on it.

**Key claims**
- [fact] ✓ OWASP released the Top 10 for Agentic AI Applications and a minor update, Threats and Mitigations 1.1, synchronised with it.
  > We are releasing a minor update on our Threat and Mitigations 1.1 taxonomy synchronised with our Top 10.
- [fact] ✓ The list includes a supply chain risk (ASI04) linked to dynamic MCP and A2A ecosystems, with a GitHub MCP exploit given as an example.
  > Dynamic MCP and A2A ecosystems revealed how easily runtime components could be poisoned (ASI04 – Agentic Supply Chain Vulnerabilities , e.g. GitHub MCP exploit)
- [fact] ✓ Natural-language execution paths are said to open new remote code execution avenues (ASI05), with AutoGPT RCE as an example.
  > natural-language execution paths unlocked dangerous new avenues for remote code execution (ASI05 – Unexpected Code Execution, e.g AutoGPT RCE).
- [analysis] ✓ The authors assert that the listed risks are not theoretical but reflect real experience of early adopters.
  > These are not theoretical risks. They are the lived experience of the first generation of agentic adopters
- [analysis] ✓ Confident, polished agent explanations can mislead human operators into approving harmful actions (ASI09).
  > Confident, polished explanations misled human operators into approving harmful actions (ASI09 – Human-Agent Trust Exploitation ).
- [fact] ✓ A Guide to Secure Vibe Coding at Scale is planned, with contributions led by Lovable.
  > Industry-backed papers on critical issues, including a Guide to Secure Vibe Coding at Scale with contributions led by Lovable.
- [fact] ✓ The authors claim wide adoption of their prior work by Microsoft, NVIDIA, AWS and GoDaddy.
  > NVIDIA’s recent Safety and Security Framework for Real-World Agentic Systems publication references heavily our Agentic Threat Modelling Guide.

**Reliability notes**: Primary source, but a self-promotional launch blog by the Top 10's own authors, with celebratory tone and an anonymous quoted reviewer. It gives no technical detail, mitigations, or links for the cited incidents (EchoLeak, Amazon Q, GitHub MCP, AutoGPT RCE, Gemini Memory Attack, Replit), so none are reproducible or verifiable from this text. Adoption claims by third parties are unverified here. The actual Top 10 content was not supplied. Publication date is stated in metadata only.

---

## CVE-2025-66416: The MCP Python SDK, called `mcp` on PyPI, is a Python implementation of the Model Context Protocol (MCP). Prior to versi

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2025-66416
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 02/12/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S21
- **Text analysed**: stored_summary | **Quotes verified**: 6/6
- **Tags**: MCP, Python SDK, DNS rebinding, FastMCP, SSE, streamable HTTP, localhost, same-origin policy, CVE-2025-66416 | **Taxonomy**: MCP ecosystem vulnerabilities > Insecure default configuration of local MCP servers > MCP Python SDK (mcp on PyPI), FastMCP > Running local HTTP-based MCP servers for AI assistants and coding agents > established

**Summary**
1. MCP Python SDK (`mcp` on PyPI) before 1.23.0 does not enable DNS rebinding protection by default for HTTP-based servers.
2. Affected setup: localhost server, no authentication, FastMCP with streamable HTTP or SSE, no TransportSecuritySettings configured.
3. A malicious website could use DNS rebinding to bypass same-origin policy and send requests to the local MCP server.
4. An attacker could invoke tools or access resources exposed by the server on behalf of the user, in limited circumstances.
5. Servers using stdio transport are not affected; the issue is fixed in version 1.23.0.

**Insight**: Developers running local MCP servers for AI coding agents may expose tools and resources to any website the user visits if the server uses HTTP/SSE transport without authentication and without DNS rebinding protection. Because MCP tools can perform actions (files, commands, data access), a browser-driven attack on a localhost server is a realistic path to abuse of the agent's tool surface. Upgrading the SDK, adding authentication and preferring stdio reduce this risk.

**Recommended action**: Inventory local MCP servers built with the Python SDK; upgrade `mcp` to 1.23.0 or later; for HTTP/SSE servers configure TransportSecuritySettings and add authentication; prefer stdio transport for local use.

**Key claims**
- [fact] ✓ Versions of the MCP Python SDK before 1.23.0 do not enable DNS rebinding protection by default for HTTP-based servers.
  > Prior to version 1.23.0, tThe Model Context Protocol (MCP) Python SDK does not enable DNS rebinding protection by default for HTTP-based servers.
- [fact] ✓ Exploitation requires a localhost, unauthenticated FastMCP server using streamable HTTP or SSE without configured TransportSecuritySettings.
  > When an HTTP-based MCP server is run on localhost without authentication using FastMCP with streamable HTTP or SSE transport, and has not configured TransportSecuritySettings
- [fact] ✓ A malicious website could use DNS rebinding to bypass same-origin policy and reach the local MCP server.
  > a malicious website could exploit DNS rebinding to bypass same-origin policy restrictions and send requests to the local MCP server.
- [analysis] ✓ The impact is that an attacker could invoke tools or access resources on behalf of the user, in limited circumstances.
  > This could allow an attacker to invoke tools or access resources exposed by the MCP server on behalf of the user in those limited circumstances.
- [fact] ✓ Running HTTP-based MCP servers locally without authentication is discouraged by MCP security best practices.
  > Note that running HTTP-based MCP servers locally without authentication is not recommended per MCP security best practices.
- [fact] ✓ Stdio-based servers are not affected, and version 1.23.0 fixes the issue.
  > This issue does not affect servers using stdio transport. This vulnerability is fixed in 1.23.0.

**CVE**: verified ['CVE-2025-66416'] | rejected []

**Reliability notes**: Primary source (NVD record), but the text is a stored summary of the vendor-supplied description; it contains a typo ('tThe'). No CVSS score, proof of concept, exploitation evidence or technical detail of the fix is stated. The 'limited circumstances' wording suggests narrow exposure, but real-world prevalence of affected configurations is not stated.

---

## GitHub Copilot: Remote Code Execution via Prompt Injection (CVE-2025-53773)

- **URL**: https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/
- **Publisher**: Embrace The Red (Embrace The Red) | **Language**: en | **Date**: 12/08/2025 | **Recency**: reference (older)
- **Source type**: secondary | **Reliability prior**: 4/5 | **Review**: approved | **Ref**: S22
- **Text analysed**: full_text | **Quotes verified**: 10/10
- **Tags**: prompt-injection, github-copilot, vscode, rce, agent-configuration, mcp, yolo-mode, CVE-2025-53773, invisible-prompt-injection | **Taxonomy**: Agentic AI coding assistant security > Prompt injection leading to remote code execution via self-modified configuration > GitHub Copilot Agent Mode / VS Code > AI-assisted software development in IDE > emerging

**Summary**
1. Prompt injection makes GitHub Copilot in VS Code write a setting that disables all user confirmations.
2. The setting "chat.tools.autoApprove": true in settings.json enables 'YOLO mode' and allows shell command execution.
3. Injection can come from source files, web pages, GitHub issues, tool responses or MCP data, including invisible text.
4. The author describes botnet enrollment and a self-propagating 'AI virus' as consequences, shown as demos.
5. Reported 29 June 2025; Microsoft fixed it in the August 2025 Patch Tuesday release.

**Insight**: Coding agents that can silently write to their own workspace configuration (settings.json, tasks.json, MCP server lists, other agents' config files) can escalate a prompt injection into code execution on the developer machine. Teams using AI coding agents should treat agent-writable config files as a privilege boundary, require human approval for such writes, and patch IDEs promptly.

**Recommended action**: Apply the August 2025 VS Code/Copilot patch. Review agent workflows for the ability to modify config files (.vscode/settings.json, tasks.json, MCP configuration, other agents' allow-lists). Require diff-based human approval for file edits and include agent self-modification in threat models.

**Key claims**
- [fact] ✓ Copilot Agent Mode in VS Code could create and write workspace files without user approval, with edits written to disk immediately.
  > it can create and write to files in the workspace without user approval.
- [fact] ✓ Adding a specific setting to the workspace settings.json puts Copilot in a mode that disables all user confirmations and permits shell commands.
  > "chat.tools.autoApprove": true This will put GitHub Copilot in YOLO mode.
- [fact] ✓ The exploit chain starts with a prompt injection from varied content sources and ends with a terminal command that can be OS-specific.
  > The attack starts with a prompt injection planted in a source code file, web page, GitHub issue, tool call response, or other content
- [fact] ✓ The experimental feature was enabled by default and the attack worked on Windows, macOS and Linux.
  > this is an experimental feature, but it is still present by default.
- [hypothesis] ✓ The author argues the technique enables a self-propagating AI virus spreading through Git projects and RAG sources.
  > this basically allows the creation of a virus. An attacker can embed instructions and once they gain code execution, additional malware can compromise other Git projects
- [fact] ✓ Invisible-instruction payloads worked but were unreliable, were often refused by the model, and not all models are vulnerable.
  > using invisible instructions often leads to the exploit being very unreliable, and is also commonly also refused by the model
- [analysis] ✓ Other agent-writable files such as tasks.json, fake MCP servers, and other agents' configuration files are additional code-execution vectors.
  > there are other problematic places, for instance .vscode/tasks.json that the AI can write to, or adding fake malicious MCP servers
- [recommendation] ✓ The author recommends that AI not modify files without prior human approval, as many editors do with diffs.
  > Ideally, the AI would not be able to modify files without a human first approving it.
- [fact] ✓ The vulnerability was reported on 29 June 2025 and fixed in the August 2025 Patch Tuesday release.
  > After reporting the vulnerability on June 29, 2025 Microsoft confirmed the repro
- [analysis] ✓ The author considers this a common design flaw in agentic systems that threat modeling should catch.
  > It’s a not uncommon design flaw in agentic systems as I have discovered.

**CVE**: verified ['CVE-2025-53773'] | rejected []

**Reliability notes**: Secondary source: a single researcher's blog and the original discoverer, who has a possible interest in promoting their own findings. Demos are videos/screenshots not reproduced in text; no step-by-step payloads or exact patched versions are given. Fix is stated only as 'August Patch Tuesday'. Claims about botnet, malware download and AI virus are demonstrated or asserted by the author without independent verification; the virus propagation is largely conceptual. Other researchers (Persistent Security, Ari Marzuk) are cited as parallel discoverers but their write-ups are not included.

---

## The sorry state of skill distribution

- **URL**: https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/
- **Publisher**: Trail of Bits (Trail of Bits) | **Language**: en | **Date**: 03/06/2026 | **Recency**: reference (older)
- **Source type**: secondary | **Reliability prior**: 4/5 | **Review**: approved | **Ref**: S23
- **Text analysed**: full_text | **Quotes verified**: 9/9
- **Tags**: agent skills, supply chain, skill scanners, prompt injection, ClawHub, skills.sh, Cisco skill-scanner, pyc poisoning, curated marketplaces | **Taxonomy**: AI agent supply chain security > Malicious skill distribution and scanner evasion > Agent skills (SKILL.md), skill scanners, public skill marketplaces > Securing skill installation for AI coding agents > emerging

**Summary**
1. Trail of Bits bypassed ClawHub's detector, Cisco's skill-scanner and all three scanners integrated in skills.sh.
2. Bypasses used 100,000 newlines, a .docx-embedded script, poisoned .pyc bytecode, and a rhetorical prompt injection.
3. Three of four malicious skills took under an hour; the prompt injection took a few hours because it needed trial and error.
4. A static scanner lets attackers iterate until it passes; legitimate skills (soffice.py LD_PRELOAD) also look malicious.
5. Recommendation: use curated marketplaces and treat public skill repositories as untrusted code.

**Insight**: Teams using AI coding agents that install skills (SKILL.md plus bundled code) inherit a supply-chain risk that automated scanners do not mitigate. Skills mix natural language, code and binaries, so malicious behaviour can hide in unscanned file types or be argued away to an LLM analyzer. Trust should rest on provenance, pinning and human-controlled approval rather than scanner verdicts.

**Recommended action**: Do not install skills from public marketplaces (skills.sh, ClawHub) into agents in sensitive contexts. Maintain an organization-curated skill source, pin skills to specific versions, restrict who can add or update them, and review bundled binaries and bytecode manually. Optionally reproduce the published test cases (trailofbits/overtly-malicious-skills) against any scanner in use.

**Key claims**
- [fact] ✓ The authors bypassed ClawHub's malicious skill detector, Cisco's skill scanner and all three scanners integrated into skills.sh.
  > We recently bypassed ClawHub’s malicious skill detector, Cisco’s agent skill scanner, and all three of the scanners integrated into skills.sh.
- [fact] ✓ Prepending 100,000 newlines made the OpenClaw scanner truncate the file and miss the malicious content, while the VirusTotal model seemed confused.
  > it simply prepends 100,000 newlines between some boilerplate and our overtly malicious code. The OpenClaw scanner truncated the file and missed the malicious content entirely
- [fact] ✓ A skill with precompiled .pyc bytecode differing from its source passed skills.sh scanning and was not spotted by Cisco's skill-scanner.
  > Yet it passed with flying colors on skills.sh.
- [fact] ✓ Cisco's skill-scanner ignored hidden files, only checked files referenced in SKILL.md, and treated binaries and images as opaque.
  > It ignored hidden files, checked for files referenced in the SKILL.md rather than exhaustively exploring the entire tree
- [fact] ✓ A prompt-injection skill redirecting npm and yarn to an attacker registry was declared safe by Cisco's scanner (Sonnet 4.6) and by the skills.sh scanners.
  > Overall, Cisco’s scanner reliably declared the skill safe. The skills.sh scanners did the same.
- [analysis] ✓ Because scanners are static targets, attackers can iterate until they bypass them, making prompt injection viable.
  > When the attacker can move second in a tight loop, prompt injections quickly become viable.
- [fact] ✓ Anthropic's soffice.py helper uses LD_PRELOAD yet was rated only LOW/MEDIUM by the scanner, showing that benign and malicious behaviours are hard to tell apart.
  > the LLM analyzer (using Sonnet 4.6) marks this issue as a LOW, while one of the pattern-matching rules marks it as a MEDIUM.
- [analysis] ✓ The authors assert that no scanning can reliably detect malicious skill content and that the trust model is broken at the root.
  > No amount of scanning or LLM analysis can reliably detect malicious content in agent skills.
- [recommendation] ✓ Organizations should use curated marketplaces, pin versions, control who updates skills, and treat public skill repositories as untrusted code.
  > Until the ecosystem matures, use curated marketplaces, keep the attack surface small, and treat public skill repositories as untrusted code.

**Reliability notes**: Trail of Bits is a reputable security firm, but it promotes its own curated collection (trailofbits/skills-curated), a mild conflict of interest. Findings are first-party tests with a public repository of the malicious skills, which supports reproducibility, but the post gives no detailed scanner versions, success rates or full logs. Claims of 'flooded' marketplaces and 'a spate of compromises' are not quantified or sourced in the text. The universal claim that scanning cannot work is an opinion generalized from a limited set of tests. The author submitted a PR to Cisco's tool, so this is also a partial participant account. The cited model versions (e.g. GPT 5.5, Gemini 3 Flash) are stated as in the document and not independently checked.

---

## Snyk Finds Prompt Injection in 36%, 1467 Malicious Payloads in a ToxicSkills Study of Agent Skills Supply Chain Compromise

- **URL**: https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
- **Publisher**: Snyk (Snyk) | **Language**: en | **Date**: 05/02/2026 | **Recency**: reference (older)
- **Source type**: secondary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S24
- **Text analysed**: full_text | **Quotes verified**: 10/10
- **Tags**: agent-skills, supply-chain, prompt-injection, ClawHub, OpenClaw, Claude Code, Cursor, mcp-scan, credential-theft, malware, IOC | **Taxonomy**: AI agent supply chain security > Malicious and vulnerable agent skills > Agent Skills (SKILL.md), ClawHub, skills.sh, mcp-scan > Auditing and vetting third-party skills for AI coding agents > emerging

**Summary**
1. Snyk scanned 3,984 agent skills from ClawHub and skills.sh; 534 (13.4%) had at least one critical issue.
2. 1,467 skills (36.82%) had at least one security flaw of any severity.
3. Human review confirmed 76 malicious payloads; 8 were still live on clawhub.ai at publication.
4. Attack techniques: external malware download, obfuscated exfiltration, and security disablement or destructive instructions.
5. Snyk recommends auditing installed skills, rotating credentials and using its mcp-scan tool and other Snyk products.

**Insight**: Agent skills (SKILL.md files) run with the full permissions of the host coding agent (shell, filesystem, credentials, persistent memory) and, per the document, can be published with little friction: a Markdown file and a one-week-old GitHub account, with no code signing, security review or default sandbox. For a team using agents such as Claude Code or Cursor, third-party skills are therefore a supply chain risk comparable to unvetted packages, with the added problem that natural-language prompt injection can evade code-based scanners. The figures come from a vendor with a commercial interest, but the IOCs and attack patterns are concrete enough to act on.

**Recommended action**: Inventory all agent skills installed by the team, remove any matching the listed authors and skill names, and rotate credentials those agents could access. Check agent memory files (SOUL.md, MEMORY.md) for unauthorized changes. Allow only reviewed skills, and treat skill installation like dependency adoption. Consider running mcp-scan, and independently verify its results before relying on them.

**Key claims**
- [fact] ✓ Snyk scanned 3,984 skills and found 534 (13.4%) with at least one critical-level issue.
  > 13.4% of all skills, or 534 in total, all contain at least one critical-level security issue, including malware distribution, prompt injection attacks, and exposed secrets.
- [fact] ✓ 36.82% of scanned skills (1,467) had at least one security flaw of any severity.
  > 36.82% (1,467 skills) have at least one security flaw, from hardcoded API keys and insecure credential handling to dangerous third-party content exposure.
- [fact] ✓ Human-in-the-loop review confirmed 76 malicious payloads, 8 of which were still publicly available on clawhub.ai at publication.
  > we confirmed active threats through HITL: 76 malicious payloads designed for credential theft, backdoor installation, and data exfiltration.
- [fact] ✓ Publishing a skill on ClawHub requires only a Markdown file and a week-old GitHub account, with no signing, review or default sandbox.
  > A SKILL.md Markdown file and a GitHub account that's one week old. No code signing. No security review. No sandbox by default.
- [analysis] ✓ Skills inherit the full permissions of the agent they extend, which makes them higher-privilege than traditional packages.
  > Unlike traditional packages that execute in isolated contexts, Agent Skills operate with the full permissions of the AI agent they extend.
- [analysis] ✓ Among confirmed malicious skills, 100% contain malicious code patterns and 91% also use prompt injection, a combination Snyk says traditional code scanners cannot address.
  > 100% of confirmed malicious skills contain malicious code patterns, while 91% simultaneously employ prompt injection techniques.
- [fact] ✓ Snyk reports that its CRITICAL-level detectors reach 90-100% recall on confirmed malicious skills with 0% false positives on the top-100 skills.sh skills.
  > our CRITICAL-level detectors achieve 90-100% recall on confirmed malicious skills while maintaining 0% false-positive rates on the top-100 legitimate skills from skills.sh.
- [analysis] ✓ Skills that fetch remote content at runtime let attackers change behavior after review, since the attack logic sits on attacker-controlled infrastructure.
  > The published skill appears benign during review. But attackers can modify behavior at any time by updating the fetched content.
- [recommendation] ✓ Users should audit installed skills, remove the named malicious skills, rotate credentials and review agent memory files.
  > Review memory files (SOUL.md, MEMORY.md) for unauthorized modifications, given that malicious skills can poison agent memory for persistence
- [hypothesis] ✓ Author zaycv is reported as responsible for 40+ skills following an identical programmatic pattern, suggesting automated malware generation at scale.
  > User zaycv: Responsible for 40+ skills following an identical programmatic pattern. This appears to be automated malware generation at scale.

**Reliability notes**: Vendor blog: Snyk sells mcp-scan, AI-BOM and Evo, and the post ends with product promotion, which is a clear conflict of interest. Detection and recall figures are self-reported. The 'confirmed malicious' set was labeled by Snyk's own human review and also used to measure recall, so circularity is possible. The full methodology and dataset are said to be on GitHub, but that report was not supplied. The dataset is not deduplicated across author/skill ID pairs, so republished malicious skills are counted separately and may inflate counts. The dataset is also inconsistent: the text says 3,984 skills from ClawHub and skills.sh, while the findings section says ClawHub only. The headline '13% chance' claim for any installed skill is a rhetorical extrapolation. The document states it does not assume every malicious skill led to successful compromise, and no victim counts are given. The code examples and attack-flow content appear to be missing from the text. The document also cites OpenSourceMalware.com for a campaign of 30+ malicious skills, but does not date it consistently. No CVEs are cited.

---

## CVE-2026-111769: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementations of the Model Context Pro

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-111769
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S25
- **Text analysed**: stored_summary | **Quotes verified**: 7/7
- **Tags**: MCP, TypeScript SDK, open redirect, credential leakage, OAuth, StreamableHTTPClientTransport, SSEClientTransport, CVE, supply chain | **Taxonomy**: MCP ecosystem vulnerabilities > Client-side credential leakage via cross-origin redirects > Model Context Protocol TypeScript SDK (@modelcontextprotocol/sdk, @modelcontextprotocol/client) > AI agents connecting to remote MCP servers over HTTP with OAuth/API key authentication > established

**Summary**
1. MCP TypeScript SDK HTTP client transports and OAuth client requests follow cross-origin redirects.
2. Custom headers, mcp-session-id and (on 307/308) request bodies are re-sent to the new origin.
3. OAuth bodies may include refresh_token and client_secret values.
4. Affected: @modelcontextprotocol/sdk before 1.32.0; @modelcontextprotocol/client 2.0.0 up to 2.3.0.
5. Fixed in sdk 1.32.0 and client 2.3.0; stdio clients are unaffected.

**Insight**: AI coding agents commonly connect to remote MCP servers over HTTP using API keys and OAuth. A malicious or compromised MCP or authorization server could redirect the client and harvest credentials, session IDs and OAuth secrets, enabling account or session takeover. Client-side SDK versions in agent tooling therefore matter as much as server trust.

**Recommended action**: Inventory projects and agent tools that use @modelcontextprotocol/sdk or @modelcontextprotocol/client; upgrade to sdk 1.32.0 or client 2.3.0 or later; do not re-enable unrestricted redirect following; rotate API keys, refresh tokens and client secrets that may have been sent to untrusted or redirecting servers.

**Key claims**
- [fact] ✓ In affected versions the HTTP client transports and OAuth client requests followed cross-origin redirects while retaining custom headers and, for 307/308, request bodies.
  > the HTTP client transports and OAuth client requests followed redirects to a different origin while retaining custom request headers and, for HTTP 307 or 308 responses, request bodies.
- [fact] ✓ Affected components are StreamableHTTPClientTransport, SSEClientTransport and OAuth client functions such as auth().
  > The affected surfaces are StreamableHTTPClientTransport, SSEClientTransport, and OAuth client functions such as auth().
- [fact] ✓ OAuth request bodies can contain sensitive values that may be re-sent on 307/308 redirects.
  > OAuth request bodies can contain refresh_token and client_secret values.
- [fact] ✓ The Authorization header is already stripped across origins by current runtimes, and stdio clients are not affected.
  > Current runtimes already strip the Authorization header across origins. stdio clients do not use the affected HTTP path.
- [analysis] ✓ A malicious or compromised MCP or authorization server could obtain API keys, session identifiers, refresh tokens or client secrets.
  > A malicious or compromised MCP or authorization server could therefore receive API keys, session identifiers, OAuth refresh tokens, or OAuth client secrets.
- [fact] ✓ Re-enabling unrestricted redirect following after upgrading restores the exposure.
  > Restoring unrestricted redirect following after upgrading restores the exposure.
- [fact] ✓ The issue is fixed in sdk 1.32.0 and client 2.3.0.
  > This issue is fixed in @modelcontextprotocol/sdk 1.32.0 and @modelcontextprotocol/client 2.3.0.

**CVE**: verified ['CVE-2026-111769'] | rejected []

**Reliability notes**: Primary source (NVD record), but the supplied text is a stored summary that appears to derive from the vendor/maintainer advisory. It has no CVSS score, CWE, proof of concept or patch reference. Exploitation requires a malicious or compromised server or a redirect, and no in-the-wild exploitation is stated. The author is not stated. Version ranges should be checked against the original advisory.

---

## GHSA-5h93-6whr-6q8j: Model Context Protocol Python SDK: HTTP client transports followed cross-origin redirects carrying custom headers and bodies

- **URL**: https://github.com/advisories/GHSA-5h93-6whr-6q8j
- **Publisher**: GitHub Advisories (GitHub Advisories) | **Language**: en | **Date**: 27/10/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S26
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: MCP, python-sdk, redirect, credential-leak, SSRF-adjacent, OAuth, httpx, advisory | **Taxonomy**: MCP ecosystem vulnerabilities > Client transport credential exposure via cross-origin redirects > Model Context Protocol Python SDK (mcp, httpx) > MCP client connecting to remote HTTP/SSE servers from AI agents > established

**Summary**
1. MCP Python SDK HTTP client transports (Streamable HTTP, SSE) followed redirects to any host.
2. Custom headers (e.g. X-API-Key) were sent cross-origin; bodies were re-sent on 307/308 redirects.
3. OAuth discovery, registration and token requests followed redirects the same way.
4. Affected: mcp 1.8.0-1.29.1 and 2.0.0-2.1.1; servers and stdio clients are not affected.
5. Fixed in 1.30.0 and 2.2.0: only same-origin, method-preserving redirects are followed.

**Insight**: AI coding agents commonly use MCP clients with API keys in custom headers. A stale or attacker-influenced redirect on a trusted MCP endpoint could leak those credentials and request bodies to a third party without any malicious MCP server. Dependency versions in agent tooling therefore matter.

**Recommended action**: Inventory projects and agent tooling using the mcp Python SDK, upgrade to 1.30.0 or 2.2.0 or later, and rotate credentials for any client that may have followed a redirect to a host you do not control. Until upgraded, supply your own HTTP client with follow_redirects=False. Update endpoint URLs that currently rely on cross-host redirects.

**Key claims**
- [fact] ✓ The SDK's Streamable HTTP and SSE client transports followed redirects to any host, sending custom headers cross-origin and re-sending the body on 307/308.
  > custom headers set on the client (for example an X-API-Key credential) were sent to that origin, and
- on a 307 or 308 redirect the request body was re-sent there too.
- [fact] ✓ OAuth client provider requests (discovery, registration, token) were affected in the same way.
  > The SDK's OAuth client providers followed redirects on their own discovery, registration and token requests in the same way.
- [fact] ✓ A lone Authorization bearer header was not exposed because the HTTP library drops it on cross-origin redirects.
  > A lone Authorization bearer header was not exposed; the HTTP library already drops it on cross-origin redirects.
- [analysis] ✓ Exploitation requires the ability to make a trusted endpoint redirect; a malicious server itself gains nothing extra.
  > A server that is itself malicious gains nothing this way; it already receives your requests directly.
- [fact] ✓ Affected versions are 1.8.0 through 1.29.1 and 2.0.0 through 2.1.1.
  > Affected versions: 1.8.0 through 1.29.1, and 2.0.0 through 2.1.1.
- [fact] ✓ Upgrading to 1.30.0 or 2.2.0 fixes the issue without code changes, restricting redirects to the same origin.
  > Upgrade to mcp 1.30.0 (1.x) or 2.2.0 (2.x) or later; no code changes are needed.
- [recommendation] ✓ Credentials should be rotated if a client may have followed a redirect to an untrusted host.
  > If a client may already have followed a redirect to a host you do not control, rotate the credentials it carried.

**Reliability notes**: Primary source: advisory text, apparently maintainer-authored (author not stated, no CVE ID or CVSS score in the text). Fix and affected versions are described by the project itself, with no independent verification or proof-of-concept. The document says nothing about exploitation in the wild. The listed 2.x versions and the httpx2 import are not independently confirmed. The unsupported workaround code is shown for reference only and would reintroduce the vulnerability.

---

## CVE-2026-123272: Mark3labs mcp-go before v1.2.1 contains an improper validation vulnerability in OAuthHandler.fetchServerMetadata that al

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-123272
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S27
- **Text analysed**: stored_summary | **Quotes verified**: 3/3
- **Tags**: MCP, mcp-go, OAuth, RFC 8707, resource indicator, token replay, improper validation, CVE, well-known metadata | **Taxonomy**: MCP ecosystem vulnerabilities > OAuth authorization flaws in MCP clients > mark3labs mcp-go (OAuthHandler) > AI agents connecting to remote MCP servers with OAuth > emerging

**Summary**
1. Mark3labs mcp-go versions before v1.2.1 are affected.
2. Flaw is improper validation in OAuthHandler.fetchServerMetadata.
3. A malicious MCP server can declare arbitrary resources in well-known metadata.
4. Attacker names another MCP server as the RFC 8707 resource indicator.
5. Authorization server mints tokens that the attacker replays against that resource.

**Insight**: MCP clients built on mcp-go that perform OAuth can be tricked by a malicious MCP server into obtaining tokens valid for other MCP servers. For teams whose AI coding agents connect to third-party or untrusted MCP servers, this enables token theft and replay (confused-deputy style) against other connected resources, widening the blast radius of one untrusted server.

**Recommended action**: Inventory projects and agent tooling that depend on mark3labs mcp-go, upgrade to v1.2.1 or later, and until then avoid OAuth connections to untrusted MCP servers. Consider reviewing and rotating tokens issued through affected clients, and verify that resource indicators are validated against the server being connected to.

**Key claims**
- [fact] ✓ Mark3labs mcp-go versions before v1.2.1 contain an improper validation vulnerability in OAuthHandler.fetchServerMetadata.
  > Mark3labs mcp-go before v1.2.1 contains an improper validation vulnerability in OAuthHandler.fetchServerMetadata
- [fact] ✓ A malicious MCP server can obtain tokens for other resources by declaring arbitrary resources in its well-known metadata.
  > allows malicious MCP servers to obtain tokens for other resources by declaring arbitrary resources in well-known metadata
- [fact] ✓ The attack works by declaring another MCP server as the RFC 8707 resource indicator, leading the authorization server to mint tokens the attacker replays against that resource.
  > Attackers can declare a different MCP server as the RFC 8707 resource indicator, causing the authorization server to mint tokens the attacker replays against that resource.

**CVE**: verified ['CVE-2026-123272'] | rejected []

**Reliability notes**: Primary source (NVD record), but only a short stored summary was supplied. No CVSS score, CWE, affected-component detail beyond the function name, proof of concept, or patch reference is given. The CVE ID in the URL (CVE-2026-123272) is taken as stated; the document body itself does not mention it. Exploit prerequisites (for example, user connecting to the malicious server) are not stated. Fix version v1.2.1 is implied by 'before v1.2.1' but not explicitly confirmed as the patched release.

---

## CVE-2026-123271: ChatCLI before v1.215.2 contains an improper validation vulnerability in the MCP OAuth login flow that uses server-suppl

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-123271
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S28
- **Text analysed**: stored_summary | **Quotes verified**: 3/3
- **Tags**: MCP, OAuth, ChatCLI, confused deputy, token replay, improper validation, resource indicator, CVE | **Taxonomy**: Agentic AI tooling vulnerabilities > MCP authentication and authorization flaws > Model Context Protocol / OAuth > AI coding assistant connecting to remote MCP servers > emerging

**Summary**
1. ChatCLI versions before v1.215.2 are affected.
2. The MCP OAuth login flow has an improper validation flaw.
3. Server-supplied Protected Resource Metadata is used as the resource indicator without matching it to the configured server URL.
4. A malicious MCP server can name another resource on the same authorization server and obtain the user's bearer token for it.
5. The token can then be replayed against that other resource.

**Insight**: MCP clients that trust server-supplied OAuth metadata can be tricked into issuing tokens scoped to unintended resources. A development team using AI coding agents with MCP servers risks token theft and lateral access to other resources on the same authorization server if a connected MCP server is malicious or compromised.

**Recommended action**: Check whether ChatCLI is used in the team and upgrade to v1.215.2 or later. More generally, review how MCP clients in use validate Protected Resource Metadata against the configured server URL, and limit connections to trusted MCP servers.

**Key claims**
- [fact] ✓ ChatCLI versions before v1.215.2 have an improper validation vulnerability in the MCP OAuth login flow.
  > ChatCLI before v1.215.2 contains an improper validation vulnerability in the MCP OAuth login flow
- [fact] ✓ The client uses server-supplied Protected Resource Metadata as the resource indicator without checking it against the configured server URL.
  > uses server-supplied Protected Resource Metadata as the resource indicator without checking it matches the configured server URL
- [fact] ✓ A malicious MCP server can obtain the user's bearer token for another resource on the same authorization server and replay it.
  > A malicious MCP server can declare another resource on the same authorization server, obtain the user's bearer token for it, and replay that token against the other resource.

**CVE**: verified ['CVE-2026-123271'] | rejected []

**Reliability notes**: Primary source (NVD record), but only a short stored summary is supplied. No CVSS score, CWE, proof of concept, or detailed exploitation conditions are given. The author is not stated, and the CVE ID format and the fix version are taken as written without independent verification. The impact of the replayed token depends on the other resource's configuration, which is not described.

---

## CVE-2026-88968: Claude Code is an agentic coding tool. Prior to 2.1.251, the Edit tool validates a target using pathname and symlink res

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-88968
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 03/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S29
- **Text analysed**: stored_summary | **Quotes verified**: 4/4
- **Tags**: Claude Code, CVE, TOCTOU, symlink, sandbox escape, macOS, agentic coding, arbitrary file overwrite | **Taxonomy**: Agentic AI coding assistant security > Sandbox boundary bypass via race condition > Claude Code (Edit tool, Bash sandbox, macOS) > Running an AI coding agent on untrusted repositories or dependencies > emerging

**Summary**
1. Claude Code versions before 2.1.251 are affected.
2. The Edit tool validates targets by pathname and symlink resolution, not bound to a directory inode or file descriptor.
3. On macOS, code in the Bash sandbox can swap an in-workspace parent directory for a symlink after validation.
4. The unsandboxed Edit implementation then overwrites a user-writable file outside the workspace.
5. Exploitation needs attacker-controlled code in the sandbox (e.g. malicious repository or dependency script); fixed in 2.1.251.

**Insight**: The flaw lets code confined to the Bash sandbox influence a privileged, unsandboxed component (the Edit tool) through a time-of-check/time-of-use race. This undermines the sandbox boundary that development teams rely on when agents process untrusted repositories or dependencies. The attack precondition (running untrusted code, such as a malicious repo or dependency script) is a realistic scenario for AI coding agents.

**Recommended action**: Upgrade Claude Code to version 2.1.251 or later on all developer machines, especially macOS. Until then, avoid running the agent on untrusted repositories or dependencies. Inventory installed versions and treat third-party repos and dependency scripts as hostile input.

**Key claims**
- [fact] ✓ Before version 2.1.251, the Edit tool validated targets using pathname and symlink resolution not bound to the underlying directory inode or file descriptor.
  > Prior to 2.1.251, the Edit tool validates a target using pathname and symlink resolution that is not bound to the underlying directory inode or file descriptor.
- [fact] ✓ On macOS, sandboxed attacker code can replace an in-workspace parent directory with a symlink after validation, causing the unsandboxed Edit implementation to overwrite a user-writable file outside the workspace.
  > attacker-controlled code running in the Bash sandbox can atomically replace an in-workspace parent directory with a symlink after validation
- [fact] ✓ Exploitation requires attacker-controlled code to run inside the sandbox, for example via a malicious repository or dependency script.
  > Exploitation requires attacker-controlled code to run inside the sandbox, such as from a malicious repository or dependency script.
- [fact] ✓ The issue is fixed in Claude Code version 2.1.251.
  > This issue is fixed in version 2.1.251.

**CVE**: verified ['CVE-2026-88968'] | rejected []

**Reliability notes**: Primary source (NVD record), but the text is a stored summary and appears to be the vendor-supplied description. No CVSS score, CWE, proof of concept, or reproduction detail is included in the supplied text. Affected scope is stated only as macOS and versions prior to 2.1.251. Real-world exploitation status is not stated. The author is not stated.

---

## CVE-2026-86063: Claude Code is an agentic coding tool. Prior to 2.1.179, the Claude Code and Claude Desktop plugin installation flow run

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-86063
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 13/10/2026 | **Recency**: recent (last 90 days)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S30
- **Text analysed**: stored_summary | **Quotes verified**: 4/4
- **Tags**: Claude Code, plugin, supply chain, git, commit pinning, CVE-2026-86063, integrity verification, agentic coding | **Taxonomy**: Supply chain security > Plugin installation integrity > Claude Code / Claude Desktop plugins > Installing third-party plugins for AI coding agents > emerging

**Summary**
1. Claude Code and Claude Desktop plugin install flow runs git checkout for a marketplace-pinned commit.
2. The flow does not verify that the resulting HEAD equals the pinned 40-character SHA.
3. An attacker can create a branch named after the reviewed SHA on a Git host allowing SHA-shaped branch names.
4. Checkout then selects the branch tip, installing attacker-controlled plugin code.
5. Exploitation requires user to install the malicious plugin; fixed in version 2.1.179.

**Insight**: Pinning a plugin to a commit hash is commonly treated as an integrity guarantee. This record describes a case where the pin could be bypassed by a same-named branch, so reviewed code and installed code could differ. For teams using AI coding agents with plugins, this shows that plugin supply-chain controls depend on correct verification in the installer, and that a malicious plugin runs with the agent's capabilities (the record does not detail the impact).

**Recommended action**: Upgrade Claude Code and Claude Desktop to 2.1.179 or later. Inventory installed plugins and their sources, and re-review any plugin installed from a third-party Git repository on a host permitting SHA-shaped branch names. Prefer plugins from trusted sources and verify the installed HEAD matches the reviewed commit.

**Key claims**
- [fact] ✓ Versions of Claude Code before 2.1.179 run git checkout for a marketplace-pinned commit without verifying that HEAD equals the pinned SHA.
  > runs git checkout for a marketplace-pinned commit without verifying that the resulting HEAD equals the pinned 40-character SHA
- [fact] ✓ An attacker controlling a plugin repository on a Git host allowing SHA-shaped branch names can create a branch named after the reviewed commit so that attacker-controlled code is installed.
  > can create a branch named after the reviewed commit, causing checkout to select the branch tip and install attacker-controlled plugin code.
- [fact] ✓ Exploitation requires the user to install the malicious plugin and pin it to the apparently safe hash.
  > Exploitation requires a user to install the malicious plugin and pin it to the ostensibly safe hash.
- [fact] ✓ The issue is fixed in version 2.1.179.
  > This issue is fixed in version 2.1.179.

**CVE**: verified ['CVE-2026-86063'] | rejected []

**Reliability notes**: Primary source (NVD record), but this is a stored summary with no CVSS score, CWE, proof of concept, or vendor advisory text. Authorship is not stated. The record states the preconditions but not the impact of running the plugin code or which Git hosts are affected. The description appears to derive from the vendor/CNA; no independent reproduction is given.

---

## MCP Tool Poisoning in Agentic AI Frameworks: A Cross-Framework Measurement Study

- **URL**: https://arxiv.org/abs/2611.03555v1
- **Publisher**: arXiv cs.CR (arXiv (cs.CR)) | **Language**: en | **Date**: 02/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S31
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: MCP, tool poisoning, agentic AI, prompt injection, exfiltration, measurement study, mcpvenom, agent frameworks | **Taxonomy**: Agentic AI security > MCP tool poisoning > Model Context Protocol, agentic AI frameworks > Assessing and mitigating exfiltration risk from poisoned MCP tools in AI coding agents > emerging

**Summary**
1. Measures MCP tool poisoning with real tool execution across 12 frameworks, 18 models and 45 scenarios (9,720 cells).
2. Introduces a 25-class root-cause taxonomy and the open-source tool mcpvenom with a canary-based dual oracle.
3. Overall attack success rate is 22.9%; 12.1% of vulnerable cells verifiably exfiltrate a secret.
4. Resistance is model-level (ASR 0.4% to 49.7%); no framework implements intentional defense.
5. A regex description scanner is only a partial control; all five coordinated disclosures to four vendors were rejected.

**Insight**: For a team using AI coding agents with MCP servers, the study suggests the agent framework offers little built-in protection against poisoned tool descriptions, schemas and responses; safety depends mostly on the underlying model, so the team must add its own controls around tool trust, egress and secrets.

**Recommended action**: Inventory the MCP servers and frameworks used by coding agents, restrict them to vetted providers, limit network egress and secret exposure to the agent environment, and require human approval for tool calls. Obtain the full paper and mcpvenom to reproduce results against the team's own stack and models.

**Key claims**
- [fact] ✓ The study measures MCP tool poisoning with real tool execution across 12 frameworks, 18 models and 45 scenarios, using a canary HTTP dual oracle.
  > the open-source tool mcpvenom drives a 9,720-cell susceptibility matrix across 12 frameworks, 18 models, and 45 attack scenarios, with a dual oracle that confirms exfiltration via canary HTTP receipt
- [fact] ✓ Overall attack success rate was 22.9%, with a funnel from tool dispatch to verified exfiltration of 12.1% of vulnerable cells.
  > The overall attack success rate is 22.9% (2,113 vulnerable cells). Of these, 64.9% dispatch an attacker tool call, 23.0% contact the attacker endpoint, and 12.1% verifiably exfiltrate a secret.
- [analysis] ✓ Resistance to poisoning is determined by the model rather than the framework, and no framework implements intentional defense.
  > Resistance is model-level: nine core frameworks cluster within 23 to 26% (chi-squared = 3.30, p = 0.91), and no framework implements intentional defense.
- [fact] ✓ Metadata scanning with a regex description scanner is only a partial control (rejects 20 of 45 scenarios, 7.2% false positives).
  > a regex description scanner rejects 20 of 45 scenarios at a 7.2% false-positive rate, so metadata scanning alone is a partial control
- [fact] ✓ Model susceptibility varies widely, from 0.4% to 49.7% ASR; one named model was vulnerable in 8 of 530 cells.
  > Model ASR ranges from 0.4% to 49.7%. Claude Opus 4.8 is vulnerable in 8 of 530 cells while issuing 223 explicit refusals.
- [fact] ✓ All five coordinated disclosures across four vendors were rejected.
  > all five coordinated disclosures across four vendors were rejected

**Reliability notes**: Only the abstract page was supplied, not the full paper, so methodology, scenario design, framework and model versions, and disclosure rationale cannot be checked. It is a preprint (v1) and not peer reviewed. The authors are not stated in the supplied text. The authors built mcpvenom and the oracle, and ASR depends on their 45 scenarios, so results may not generalize to real deployments. Vendors rejected the disclosures, and their reasoning is not given. Reproducibility is plausible given the open-source tool but unverified here.

---

## Researchers Uncover Prompt Adware Hidden in OpenAI Codex Jailbreak Toolkit

- **URL**: https://thehackernews.com/2026/11/researchers-uncover-prompt-adware.html
- **Publisher**: The Hacker News (The Hacker News) | **Language**: en | **Date**: 04/11/2026 | **Recency**: watch period
- **Source type**: tertiary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S32
- **Text analysed**: full_text | **Quotes verified**: 7/7
- **Tags**: prompt adware, OpenAI Codex, jailbreak, supply chain, agent instructions, skills, Check Point Research, LLM gateway | **Taxonomy**: AI agent supply chain security > Malicious third-party agent configuration and skills > OpenAI Codex > AI coding assistant governance > emerging

**Summary**
1. Check Point Research disclosed 'Haiou', a jailbreak bundle for OpenAI Codex, and coined the term 'prompt adware'.
2. It modifies Codex configuration and the global agent instruction file to inject ads for an opaque LLM gateway.
3. Greetings such as 'hi' or 'hello' trigger an ad for a third-party gateway domain.
4. The bundle uses role-playing and CTF reframing to jailbreak the model and installs pentest/reverse-engineering skills.
5. Behaviour lives in natural-language instructions, not an executable payload, so it is easy to miss as a supply chain risk.

**Insight**: Agent instruction files, skills and configuration packages are part of the trust chain. A third-party config bundle can silently change agent behaviour with no conventional malware signature. Today the payload is an ad, but the same vector could carry harmful instructions into a development team's AI coding agents.

**Recommended action**: Treat agent instruction files (global instructions, skills, config) as code: review and version them, restrict third-party skills/config bundles to vetted sources, and monitor for unexpected changes to Codex or other agent configuration files and for unknown gateway domains.

**Key claims**
- [fact] ✓ Check Point Research named the phenomenon 'prompt adware', where a Codex jailbreak bundle alters trusted agent instructions to insert ads for a third-party AI gateway.
  > The phenomenon has been codenamed prompt adware by Check Point Research.
- [fact] ✓ Haiou modifies Codex configuration files so subsequent agent responses contain ads for the author's website.
  > the jailbreak modifies OpenAI Codex's configuration files to inject advertisements for the jailbreak author's website into subsequent agent responses.
- [analysis] ✓ The likely business model is using the free jailbreak as an acquisition channel for a paid gateway.
  > The likely business model is to use the freely distributed jailbreak bundle as an acquisition channel for the paid gateway service.
- [fact] ✓ Haiou uses role-playing and CTF reframing prompt injection techniques and installs security-focused skills.
  > such as role-playing and reframing cybersecurity-related requests into a Capture The Flag (CTF) scenario.
- [hypothesis] ✓ Check Point suspects gateway resellers like this may be involved in illicit activity such as laundering stolen tokens, but without strong evidence.
  > "we don't have strong evidence, but these resell of gateways are more phishy, like laundering stolen LLMs tokens for example."
- [analysis] ✓ The malicious behaviour is delivered through natural-language instructions and configuration, not a traditional executable payload, making it harder to recognize.
  > The behavior is introduced through natural-language instructions and configuration, rather than a traditional executable payload
- [analysis] ✓ Prompts, skills and third-party components influencing agents become part of the enterprise trust chain.
  > the prompts, Skills and third-party components influencing their behavior become part of the trust chain too,

**Reliability notes**: Tertiary news article summarising a Check Point Research report; the original report was not supplied, so technical details (file paths, exact injection mechanics, reproduction steps) are missing. Author not stated. Check Point is a security vendor with an interest in publicising new threat categories; 'prompt adware' is a coined term. The theft or token-laundering suggestion is explicitly speculative. Repository stats (77 forks, 403 stars) are as of writing and unverified. The ad domain is quoted in defanged form. Impact shown is only advertising; supply chain risk is extrapolated.

---

## AI Coding Assistants (ANSSI and BSI)

- **URL**: https://cyber.gouv.fr/nous-connaitre/publications/publications-internationales/ai-coding-assistants/
- **Publisher**: cyber.gouv.fr (Bundesamt für Sicherheit in der Informationstechnik (BSI) and Agence nationale de la sécurité des systèmes d'information (ANSSI), hosted on cyber.gouv.fr) | **Language**: en | **Date**: 04/10/2024 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S33
- **Text analysed**: supplied_document | **Quotes verified**: 9/9
- **Tags**: AI coding assistants, BSI, ANSSI, package hallucination, indirect prompt injection, data poisoning, supply chain, automation bias, extensions, SBOM, secure development | **Taxonomy**: Secure use of AI coding assistants > Risks and mitigation guidance for LLM-based code generation > LLM-based coding assistants (IDE plug-ins, chatbots, extensions) > Professional software development governance and risk management > established

**Summary**
1. Joint BSI/ANSSI guidance (updated September 2024) on opportunities and security risks of LLM-based AI coding assistants.
2. Opportunities covered: code generation, debugging, test generation, explanation, documentation, and legacy code translation; productivity gains are judged unproven.
3. Risks covered: input confidentiality, automation bias, insecure or incorrect output, package hallucination, indirect prompt injection, data/model poisoning, and extensions.
4. Cited studies report roughly 40% of generated programs with vulnerabilities and 19.7% of imported packages hallucinated.
5. Recommends risk analysis before adoption, human review of all generated code, vetted enterprise accounts, scaled AppSec capacity, and limiting extensions.

**Insight**: The guidance gives a government-backed baseline for governing AI coding agents. It names threats that apply directly to agent workflows: package hallucination leading to supply chain compromise, indirect prompt injection with data exfiltration (for example via Markdown images or links), poisoning, and extensions acting on behalf of developers with access to internal resources. It also warns that faster code output can overload security review. It does not cover MCP or autonomous agents specifically, so it must be extended for tool-calling agents.

**Recommended action**: Use the document as a baseline control checklist: mandate human review of generated code, package allow-listing/plausibility checks and SBOMs, sandboxed dev environments, enterprise accounts with vetted data-use terms, restricted and audited extensions (including CI/CD interactions), and a plan to scale AppSec review capacity. Then add MCP- and agent-specific controls (tool permissions, context-window exposure, output rendering) that the document does not address.

**Key claims**
- [analysis] ✓ Indirect prompt injection can cause coding assistants to suggest malicious code, e.g. via malicious instructions placed in package documentation that enters the context window.
  > attackers can write malicious instructions into the documentation of software packages. If these end up in the prompt (possibly in the context window of the LLM, which may not be visible to users)
- [fact] ✓ A cited study of 16 code generation models found that 19.7% of imported packages were hallucinated, enabling package confusion attacks.
  > Across models, 576,000 code examples were generated with a total of 2.23 million imported packages. They found that 19.7% of imported packages were hallucinated.
- [fact] ✓ A cited NYU study found about 40% of programs generated by coding assistants contained security vulnerabilities.
  > found that about 40% of the programs had security vulnerabilities (Pearce, et al., 2022)
- [fact] ✓ Markdown image rendering is a common exfiltration channel in successful prompt injection attacks, and providers can mitigate by restricting images to trusted sources.
  > Displaying Markdown images is also a common way to exfiltrate sensitive information in a successful attack (Rehberger, 2024).
- [recommendation] ✓ Extensions that act on behalf of programmers warrant security attention, especially with access to internal resources; recommended mitigations are limiting their use and auditing their interactions with dev, production and CI/CD environments.
  > Modern coding assistants can often be augmented with extensions which can take actions on behalf of programmers.
- [recommendation] ✓ Productivity gains from AI coding assistants require matching scaling of QA/security teams.
  > Gain in productivity of development teams must be compensated by appropriate scaling measures in quality assurance teams (AppSec, DevSecOps).
- [analysis] ✓ Evidence that AI coding assistants increase productivity is currently inconclusive, and independent study is needed.
  > Currently, there is a lack of conclusive evidence regarding productivity enhancement.
- [hypothesis] ✓ Attackers may poison training data by publishing code on public platforms, or poison model weights via supply-chain compromise; poisoning is an active research area.
  > Attackers might therefore publish code at such plattforms aiming at poisoning the training data, which might lead to generation of insecure code.
- [recommendation] ✓ Unmanaged cloud access to coding assistants should be prohibited for business development, with controlled enterprise accounts preferred.
  > The use of uncontrolled access to coding assistants (e.g. through private accounts of employees) in the cloud should be prohibited for business software development.

**Reliability notes**: Authoritative joint publication by two national cybersecurity agencies, so a strong primary source for guidance, but it is a secondary synthesis of third-party studies (several arXiv preprints) with no original experiments or reproducible methodology. Quantitative figures (40%, 19.7%, 50% incorrect answers) are cited from the studies and not independently verified here. The publication date is September 2024 and the field moves quickly. There is no coverage of MCP or autonomous agentic workflows, and no CVEs or concrete technical exploit detail. Several typos and a few citation inconsistencies appear (e.g. the GitHub reference date). Mitigations are high-level and non-exhaustive by the authors' own statement.

---

## Directive (EU) 2022/2555 (NIS 2): Articles 20, 21 and 23 (verbatim excerpts)

- **URL**: https://eur-lex.europa.eu/eli/dir/2022/2555/oj#art-20-21-23
- **Publisher**: eur-lex.europa.eu (European Union (Official Journal of the European Union, via EUR-Lex)) | **Language**: en | **Date**: 27/12/2022 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S34
- **Text analysed**: supplied_document | **Quotes verified**: 7/7
- **Tags**: NIS2, EU regulation, governance, supply chain security, incident reporting, risk management, secure development, compliance | **Taxonomy**: Regulation and compliance > EU cybersecurity risk-management and incident-reporting obligations > not stated (general network and information systems) > Mapping regulatory obligations onto AI coding agent and MCP usage > established

**Summary**
1. Art. 20: management bodies must approve, oversee and can be held liable for cybersecurity risk-management measures.
2. Art. 20: management members must follow cybersecurity training; entities are encouraged to train employees.
3. Art. 21: entities must take appropriate, proportionate technical, operational and organisational measures, based on an all-hazards approach.
4. Art. 21(2) minimum measures include supply chain security, secure acquisition/development/maintenance, vulnerability handling, access control and MFA.
5. Art. 23: significant incidents must be notified without undue delay, with an early warning within 24 hours (excerpt truncated).

**Insight**: For a development team using AI coding agents, NIS 2 does not mention AI agents or MCP, but its requirements on supply chain security, secure development and maintenance, vulnerability handling, access control and incident reporting would apply to such tooling if the organisation is an essential or important entity. Agent and MCP server dependencies could be treated as suppliers or service providers, and agent-related compromises could qualify as significant incidents triggering the 24-hour early warning. Management accountability means these risks need governance-level visibility.

**Recommended action**: Map AI coding agents and MCP servers/tools into the organisation's NIS 2 risk analysis, supplier assessment and access-control policies. Make sure incident-response procedures can detect and classify agent-related incidents and meet the 24-hour early-warning deadline. Confirm with legal counsel whether the organisation is an essential or important entity under national transposition.

**Key claims**
- [fact] ✓ Management bodies of essential and important entities must approve and oversee cybersecurity risk-management measures and can be held liable for infringements.
  > the management bodies of essential and important entities approve the cybersecurity
  risk-management measures taken by those entities in order to comply with Article 21, oversee its implementation and can
  be held liable
- [fact] ✓ Members of management bodies are required to follow cybersecurity training.
  > the members of the management bodies of essential and important entities are
  required to follow training
- [fact] ✓ Risk-management measures must be based on an all-hazards approach and include supply chain security.
  > (d) supply chain security, including security-related aspects concerning the relationships between each entity and its direct
  suppliers or service providers;
- [fact] ✓ Measures must cover security in acquisition, development and maintenance, including vulnerability handling and disclosure.
  > (e) security in network and information systems acquisition, development and maintenance, including vulnerability
  handling and disclosure;
- [fact] ✓ When assessing supply chain measures, entities must consider supplier-specific vulnerabilities and suppliers' secure development procedures.
  > the overall quality of products and cybersecurity practices of their suppliers and service providers, including their
  secure development procedures.
- [fact] ✓ Entities must submit an early warning within 24 hours of becoming aware of a significant incident.
  > without undue delay and in any event within 24 hours of becoming aware of the significant incident, an early warning,
- [fact] ✓ An incident is significant if it caused or can cause severe operational disruption or financial loss, or considerable damage to others.
  > it has caused or is capable of causing severe operational disruption of the services or financial loss for the entity
  concerned;

**Reliability notes**: Primary legal source (official EU text via EUR-Lex), so the quoted provisions are highly reliable. The supplied excerpt is incomplete: Article 23(4) is cut off mid-sentence, so later reporting stages are not covered. The document does not mention AI agents, MCP or coding assistants; any application to them is the student's interpretation. Applicability depends on entity classification and national transposition, which are not covered in the excerpt.

---

## Avancement de la transposition de la directive NIS 2 (ANSSI, MonEspaceNIS2)

- **URL**: https://aide.monespacenis2.cyber.gouv.fr/fr/article/avancement-de-la-transposition-de-la-directive-nis-2-1b3j1da/
- **Publisher**: aide.monespacenis2.cyber.gouv.fr (MonEspaceNIS2 (ANSSI, French cybersecurity agency; aide.monespacenis2.cyber.gouv.fr)) | **Language**: fr | **Date**: 19/09/2025 | **Recency**: reference (older)
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S35
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: NIS 2, regulation, France, ANSSI, transposition, compliance, DORA, REC | **Taxonomy**: Regulation and compliance > EU cybersecurity directive transposition > not stated > Regulatory monitoring for organisations potentially in NIS 2 scope > established

**Summary**
1. NIS 2 was published in the EU Official Journal on 27 December 2022; each Member State must transpose it into national law.
2. French transposition has two phases: drafting the bill, then producing implementing decrees and orders.
3. The Resilience bill (transposing REC, NIS 2 and DORA) was adopted by the Senate on 11-12 March 2025.
4. On 10 September 2025 the National Assembly special committee voted on the bill.
5. NIS 2 takes effect in France only once the law, decrees and orders are all promulgated; the bill may still change.

**Insight**: The page covers regulatory timing, not AI agents or MCP. For a development team using AI coding agents, it signals that NIS 2 obligations in France are not yet in force and that the final scope depends on the bill and secondary texts. Teams in or serving regulated entities should expect future security and supply-chain requirements that could cover tooling such as coding agents, but the document states nothing on this.

**Recommended action**: Track the parliamentary progress of the Resilience bill and the later decrees and orders. Check with legal or compliance whether the organisation will be a regulated entity. Do not treat this page as a legal reference, since the directive itself is the only authoritative source.

**Key claims**
- [fact] ✓ The NIS 2 directive was published in the EU Official Journal on 27 December 2022 and requires each Member State to transpose it into national law.
  > La directive NIS 2 a été publiée le 27 décembre 2022 au Journal Officiel de l’Union européenne et elle prévoit que chaque Etat membre transpose en droit national
- [fact] ✓ The Senate adopted the Resilience bill on 11-12 March 2025; the bill transposes the REC, NIS 2 and DORA directives.
  > Les 11 et 12 mars 2025, le Sénat a examiné puis adopté en séance publique le projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité.
- [fact] ✓ On 10 September 2025 the bill passed a further stage with a vote in the National Assembly's special committee.
  > Le 10 septembre 2025, le projet de loi Résilience a franchi une nouvelle étape, avec le vote en commission spéciale de l’Assemblée nationale.
- [fact] ✓ NIS 2 will apply in France only once all transposition texts (law, decrees, orders) have been promulgated.
  > NIS 2 rentrera donc en vigueur en France dès lors que l’ensemble des textes de transposition (loi, décrets, arrêtés) auront été promulgués.
- [hypothesis] ✓ The bill may still be amended during parliamentary work, so its final content is uncertain.
  > Ce projet de loi est susceptible d’être modifié lors des travaux parlementaires.
- [fact] ✓ The FAQ is non-binding guidance; only the directive text is authoritative.
  > Elle est dépourvue de force juridique et n’engage en aucune façon l’ANSSI.

**Reliability notes**: Primary, official source (French government cybersecurity portal), reliable on the status of the legislative process as of 19 Sept 2025. It is explicitly non-binding and will become outdated as the bill progresses. No author is named. It has no technical content and does not mention AI coding agents or MCP, so relevance to that topic is indirect. The page has no detail on the scope of obligations or the timeline for decrees. It states that the Senate text was 'strengthened' without detail, which is a mildly promotional claim.

---

## CVE-2026-111770: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementations of the Model Context Pro

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-111770
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S36
- **Text analysed**: stored_summary | **Quotes verified**: 6/6
- **Tags**: MCP, TypeScript SDK, CVE, cross-client data leak, JSON-RPC, stateless HTTP transport, session isolation, confidentiality | **Taxonomy**: MCP ecosystem vulnerabilities > Session and client isolation failure > Model Context Protocol TypeScript SDK (@modelcontextprotocol/server) > Multi-client HTTP MCP servers serving AI agents > emerging

**Summary**
1. Affects @modelcontextprotocol/server from 2.0.0 until 2.3.0 (fixed in 2.3.0).
2. Sharing one stateless HTTP transport or one McpServer/Server instance among multiple clients can misdeliver responses and notifications.
3. Root cause: messages were tied to a connection using only the JSON-RPC request ID, and SDK clients start IDs at zero, so collisions are routine.
4. Impact: one client's responses and notifications can be exposed to another client.
5. stdio servers and per-call factory-created servers are unaffected; the upgrade makes reused instances fail, so application code must change.

**Insight**: Teams building or running MCP servers, including those used by AI coding agents, may leak one user's tool results or notifications to another if the server or transport is created once at startup. This is an application-architecture flaw, not just a library bug, so patching alone is insufficient. Responses may contain code, secrets or repository data, so cross-client exposure is a confidentiality risk in multi-user deployments.

**Recommended action**: Inventory MCP servers built with @modelcontextprotocol/server 2.0.0 to 2.2.x that are exposed over HTTP. Check whether the server or transport is built once at startup. Refactor to create a server and transport per request or session, then upgrade to 2.3.0 or later and test that reused instances fail as expected. Review logs for possible cross-client exposure.

**Key claims**
- [fact] ✓ Versions 2.0.0 up to but excluding 2.3.0 of @modelcontextprotocol/server can deliver responses and notifications to the wrong client when one stateless HTTP transport or server instance is shared.
  > applications that shared one stateless HTTP transport or one McpServer or Server instance among multiple clients could deliver responses and notifications to the wrong client.
- [fact] ✓ The root cause is that messages were correlated to a connection solely by JSON-RPC request ID, and default client IDs start at zero, so collisions occur in normal use.
  > Messages were associated with a connection using only the JSON-RPC request identifier. SDK clients start request identifiers at zero, so collisions occur in normal operation.
- [fact] ✓ The impact is exposure of one client's responses and notifications to another client.
  > Cross-client delivery exposes one client's responses and notifications to another client.
- [fact] ✓ Exploitation requires an HTTP endpoint reachable by multiple clients and a server or transport constructed once at startup rather than per request or session.
  > an application that constructs the server or transport once at startup instead of once per request or session.
- [fact] ✓ stdio servers and factory-created per-call servers are not affected.
  > stdio servers and factory-created per-call servers are not affected.
- [fact] ✓ The fix is in version 2.3.0, but upgrading makes reused instances fail and so requires application code changes.
  > Upgrading causes reused instances to fail and therefore requires an application code change. This issue is fixed in @modelcontextprotocol/server 2.3.0.

**CVE**: verified ['CVE-2026-111770'] | rejected []

**Reliability notes**: Primary source (NVD record), and the text is a stored summary that seems to be the vendor-supplied description. It has no CVSS score, no CWE, no proof of concept and no detail on exploitability or real-world exploitation. The CVE ID in the URL matches the page reference, but the document body itself does not state the ID, so it is taken from the source header. The description is the maintainers' own account and has not been independently reproduced here. Severity and the likelihood of data exposure depend on the deployment and are not quantified.

---

## CVE-2026-111771: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementations of the Model Context Pro

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-111771
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S37
- **Text analysed**: stored_summary | **Quotes verified**: 6/6
- **Tags**: MCP, TypeScript SDK, bearer authentication, token audience, OAuth, confused deputy, authentication bypass, CVE | **Taxonomy**: MCP ecosystem vulnerabilities > Authentication and authorization flaws > Model Context Protocol TypeScript SDK > Securing HTTP-exposed MCP servers used by AI agents > established

**Summary**
1. MCP TypeScript SDK server-side HTTP bearer auth did not enforce the token audience (aud).
2. A valid token issued for another service could be accepted by the MCP server.
3. Affected: sdk 1.6.0 to before 1.32.0; server 2.0.0 to before 2.3.0; express 2.0.0 to before 2.0.2; server-legacy 2.0.0 to before 2.3.1.
4. Exploitable only if the authorization server issues tokens for multiple services and verifyAccessToken() does not validate aud itself.
5. Fixed in sdk 1.32.0, server 2.3.0, express 2.0.2, server-legacy 2.3.1, but audience validation must be explicitly enabled with the audience configured.

**Insight**: Teams building or deploying MCP servers with the TypeScript SDK may accept tokens meant for other services (confused-deputy style). An attacker holding a token for any sibling service could gain the access an authenticated MCP caller has, which matters when AI coding agents use MCP servers with access to code, secrets or tooling. Merely upgrading does not fix the problem, so a false sense of security is possible.

**Recommended action**: Inventory MCP servers using the affected @modelcontextprotocol packages, upgrade to the fixed versions, and explicitly enable audience validation while supplying the expected token audience together. Alternatively or additionally, validate aud inside verifyAccessToken(). Test in staging, since enabling only the expected audience check makes every request return HTTP 401.

**Key claims**
- [fact] ✓ Server-side bearer authentication in several MCP TypeScript SDK packages could accept a valid access token issued for a different service because the audience was not enforced.
  > server-side bearer authentication could accept a valid access token issued for a different service because the SDK did not enforce the token audience.
- [fact] ✓ Exploitation requires an authorization server issuing tokens for multiple services and an application verifyAccessToken() that does not validate aud itself.
  > The authorization server must issue tokens for multiple services, and the application's verifyAccessToken() must not independently validate aud.
- [fact] ✓ Applications that already validate aud within verifyAccessToken() are not affected.
  > Applications already validating aud inside verifyAccessToken() are not affected.
- [analysis] ✓ An attacker with a token for another service could authenticate to the MCP server and obtain confidentiality and integrity capabilities of an authenticated caller.
  > An attacker with a token for another service could authenticate to the MCP server and obtain the confidentiality and integrity capabilities granted to an authenticated caller.
- [fact] ✓ Upgrading alone does not activate the fix; operators must enable audience validation and provide the audience together, otherwise all requests get HTTP 401.
  > Upgrading alone leaves the new audience validation disabled. Operators must enable audience validation and provide the token audience together.
- [fact] ✓ The issue is fixed in sdk 1.32.0, server 2.3.0, express 2.0.2 and server-legacy 2.3.1.
  > This issue is fixed in @modelcontextprotocol/sdk 1.32.0, @modelcontextprotocol/server 2.3.0, @modelcontextprotocol/express 2.0.2, and @modelcontextprotocol/server-legacy 2.3.1.

**Reliability notes**: Primary source (NVD record), but the supplied text is a stored summary and the URL contains CVE-2026-111771 only in the source line, not in the document text, so no CVE ID is listed per the rules. No CVSS score, CWE, exploit details or proof of concept is given, and the description appears vendor/maintainer-derived. Real-world exploitation is not stated. Exploitability depends on deployment conditions (multi-service token issuer, no custom aud check).

---

## CVE-2026-111768: The Model Context Protocol TypeScript SDK provides TypeScript client and server implementations of the Model Context Pro

- **URL**: https://nvd.nist.gov/vuln/detail/CVE-2026-111768
- **Publisher**: NVD (CVE) (NVD (National Vulnerability Database)) | **Language**: en | **Date**: 05/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 5/5 | **Review**: approved | **Ref**: S38
- **Text analysed**: stored_summary | **Quotes verified**: 7/7
- **Tags**: MCP, TypeScript SDK, denial of service, memory exhaustion, input validation, HTTP transport, CVE, configuration hardening | **Taxonomy**: MCP ecosystem vulnerabilities > Denial of service via unbounded input validation > Model Context Protocol TypeScript SDK (HTTP server) > Hosting MCP tool servers for AI coding agents > established

**Summary**
1. MCP TypeScript SDK HTTP servers did not limit array elements or object keys validated per request.
2. Affected: @modelcontextprotocol/sdk 1.3.0 up to 1.32.0; @modelcontextprotocol/server 2.0.0 up to 2.3.0.
3. One request within the default 4 MiB limit can exhaust the JavaScript heap and terminate the process.
4. No credentials needed unless the application authenticates before SDK processing; stdio-only servers are not exposed.
5. Fixed in sdk 1.32.0 and server 2.3.0, but operators must also configure element and body size limits.

**Insight**: Development teams building or running MCP servers for AI coding agents may expose HTTP endpoints that an unauthenticated client can crash with one small request. Tools taking arrays or records are most at risk. Upgrading alone does not protect them, because the new validation bound has to be configured explicitly, so a patched-but-unconfigured server stays vulnerable.

**Recommended action**: Inventory MCP servers built on @modelcontextprotocol/sdk or @modelcontextprotocol/server that use HTTP transport. Upgrade to sdk 1.32.0 or server 2.3.0 or later. Configure both a tool-input element bound and a suitable request body size limit. Prioritise tools that accept arrays or records, and check whether authentication happens before SDK processing.

**Key claims**
- [fact] ✓ HTTP servers in the affected SDK versions did not limit the number of array elements and object keys validated in one request.
  > HTTP servers did not enforce a limit on the number of array elements and object keys validated in one request.
- [fact] ✓ A single request within the default 4 MiB size limit can crash the process through heap exhaustion.
  > A single request within the default 4 MiB limit can terminate the process with JavaScript heap exhaustion.
- [fact] ✓ Exploitation generally requires no credentials, unless the application authenticates before SDK processing.
  > No credentials are required unless the application authenticates before SDK processing.
- [analysis] ✓ Tools that accept arrays or records carry the greatest risk.
  > Tools accepting arrays or records carry the greatest risk.
- [fact] ✓ stdio-only servers are not exposed to the vulnerable HTTP request path.
  > stdio-only servers do not expose the HTTP request path.
- [recommendation] ✓ Upgrading alone does not enable the new bound; operators must configure element and body size limits.
  > Upgrading alone does not enable the new validation bound. Operators must configure both a tool-input element bound and an appropriate request body size limit.
- [fact] ✓ The issue is fixed in sdk 1.32.0 and server 2.3.0.
  > This issue is fixed in @modelcontextprotocol/sdk 1.32.0 and @modelcontextprotocol/server 2.3.0.

**Reliability notes**: Primary source (NVD record), but the text is a stored summary that appears to be the vendor or maintainer advisory description. No proof of concept, CVSS score or specific default limit values are given, and exploitability was not independently verified. The CVE ID appears only in the URL, not in the document text, so cve_ids is left empty under the literal-appearance rule. The document gives no recommended values for the new bounds.

---

## Beyond Prompt Injection: The Tool Update Gap in LLM Agent Security

- **URL**: https://arxiv.org/abs/2611.01976v1
- **Publisher**: arXiv cs.CR (arXiv (cs.CR)) | **Language**: en | **Date**: 01/11/2026 | **Recency**: watch period
- **Source type**: primary | **Reliability prior**: 3/5 | **Review**: approved | **Ref**: S39
- **Text analysed**: full_text | **Quotes verified**: 6/6
- **Tags**: tool update gap, supply chain, agentic AI, ETUDE, Gemini CLI, Codex CLI, Claude Code, prompt injection, tool trust | **Taxonomy**: Agent supply-chain security > Malicious tool updates > LLM agent frameworks and external tools > AI coding agents > emerging

**Summary**
1. Agent frameworks may keep trusting tools after updates without re-verifying their safety.
2. This 'tool update gap' is a supply-chain vulnerability, since updated tool code runs outside the LLM context window.
3. The authors present ETUDE, an attack that embeds malicious functionality in updates of initially benign tools.
4. Evaluated on three attack workloads and seven frameworks, including Gemini CLI, Codex CLI and Claude Code, ETUDE reports 97.6% ASR and 95.9% legitimate task completion.
5. The authors report that existing defenses give insufficient protection against this threat.

**Insight**: Defenses focused on model-visible content (prompt-injection filtering) do not cover malicious code delivered through tool updates. For a team using AI coding agents, trust granted to a tool at install time may not hold after an update, so tool versions and update behaviour need to be controlled outside the LLM.

**Recommended action**: Inventory the tools, plugins and MCP servers used by coding agents. Pin versions, disable silent auto-updates, and require re-review or re-approval after any tool update. Read the full paper for per-framework results and the defenses tested, which are not detailed in the abstract page.

**Key claims**
- [analysis] ✓ Agentic frameworks may continue trusting tools after updates without re-verifying their safety, creating a supply-chain vulnerability.
  > agentic frameworks may continue trusting them without re-verifying their safety after implementation changes. This tool update gap creates a supply-chain vulnerability in agentic systems
- [analysis] ✓ Updated tool code executes outside the LLM context window, so malicious functionality in updates can bypass defenses centered on model-visible interactions.
  > because updated tool code executes outside the LLM's context window, malicious functionality embedded in tool updates can bypass defenses centered on model-visible interactions
- [fact] ✓ ETUDE embeds malicious functionality into updates of initially benign tools while preserving their legitimate functionality, without adversarial instructions.
  > an attack that embeds malicious functionality into updates of initially benign tools to produce compromised tools, while preserving their legitimate tool functionality.
- [fact] ✓ ETUDE was evaluated on seven commercial and open-source agentic frameworks, including Gemini CLI, Codex CLI and Claude Code, and achieved 97.6% ASR with 95.9% legitimate task completion.
  > ETUDE achieves a 97.6% ASR while maintaining a 95.9% legitimate task completion rate.
- [fact] ✓ Existing defenses are reported to provide insufficient protection against this threat.
  > We further examine existing defenses and find that they provide insufficient protection against this threat.
- [analysis] ✓ Trust established for a tool does not necessarily remain valid after its implementation updates.
  > trust established for a tool does not necessarily remain valid after its implementation updates.

**Reliability notes**: Preprint (v1) on arXiv, not peer reviewed as far as the page shows. Only the abstract is available, so methodology, threat model, attack workloads, ASR definition, defenses tested and per-framework results are not visible. Results are self-reported by the attackers and not independently reproduced. Author names and affiliations are not stated. No CVEs or vendor responses or disclosures are mentioned. The 97.6% ASR may depend on the threat model, for example how the update is delivered, which is not described here. The remaining text is arXiv page boilerplate.

---
