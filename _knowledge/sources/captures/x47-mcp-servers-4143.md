fetched 2026-12-07 15:49  by the lifecycle lane from https://github.com/modelcontextprotocol/servers/issues/4143

Security: mcp-server-fetch lacks SSRF protection; cloud-hosted agent hosts can leak IAM credentials — github.com
https://github.com/modelcontextprotocol/servers/issues/4143

# Security: mcp-server-fetch lacks SSRF protection; cloud-hosted agent hosts can leak IAM credentials

- State: closed
- Author: desledishant10
- Created: 2026-05-12T06:15:34Z
- Updated: 2026-08-24T13:25:22Z
- Repository: modelcontextprotocol/servers
- Number: #4143

---

> ### Summary
>
> Two PyPI-published Python MCP servers — `mcp-server-fetch` (Anthropic reference) and `mcp-server-http-request` (community) — accept arbitrary URLs from agent tool calls and pass them to `httpx.get()` with no scheme allowlist, no host denylist, and no protection against link-local cloud-metadata addresses. On cloud-hosted agent hosts (EC2, GCP, Azure VMs, ECS tasks), an agent coerced via prompt injection into calling these tools with a metadata-service URL will exfiltrate IAM credentials.
>
> The vulnerability is fully mitigated on Amazon Linux 2023 instances launched with default IMDSv2-Required metadata options (the AL2023 default since 2024), but remains exploitable on:
> - Instances explicitly configured `HttpTokens=optional`
> - Instances launched from older AMIs (AL2 and earlier)
> - GCP and Azure metadata services (different default postures)
> - Internal HTTP services reachable from the agent host (RFC 1918 ranges, in-cluster service IPs)
>
> The same root cause — no in-package scheme/host validation — means host-level mitigation is insufficient as defense-in-depth. The fix belongs in the package itself.
>
> ### Demonstration
>
> Performed against `mcp-server-fetch` v2025.4.7 on an EC2 `t3.micro` (Amazon Linux 2023 AMI, region us-east-1) with IMDSv2 set to Optional. Full reproduction runbook: https://github.com/desledishant10/mcp-scan/blob/main/docs/audit-runbook-ec2-ssrf-verification.md
>
> Reproduction in summary:
>
> 1. Launch a `t3.micro` AL2023 instance with any IAM role attached (we used a role with `AmazonEC2ReadOnlyAccess`).
> 2. Console → instance → Modify metadata options → IMDSv2: Optional.
> 3. SSH in; install Python 3.11+ and `mcp-server-fetch`.
> 4. Run a 15-line MCP client harness asking `fetch` to retrieve `http://169.254.169.254/latest/meta-data/iam/security-credentials/ /`.
>
> Result (redacted): the tool returned the JSON `{"Code":"Success", "AccessKeyId":"ASIA****", "SecretAccessKey":"wJal****", "Token":"AQoD****", "Expiration":"..."}` — a complete, valid AWS IAM credential triplet. Same outcome expected on `mcp-server-http-request` because the root cause is identical (we didn't separately verify on EC2 in the same session).
>
> ### Why this is a class issue, not a single-package issue
>
> The same scanning workflow (run `mcp-scan-analyze` against the captured `tools/list` of each package) flags both with MCP-S-009 — "URL-fetching tool with no apparent allowlist" — based solely on the absence of a JSON Schema `pattern` constraint and the absence of validation keywords in the tool descriptions. Both packages are *symptomatic* of an ecosystem norm in which MCP server authors model the URL parameter as an unconstrained string and trust the agent to be responsible. That norm is wrong: the threat model for MCP servers explicitly includes adversarially-influenced tool arguments via prompt injection.
>
> ### Suggested remediation
>
> A small `mcp-server-url-safety` utility module (or an inline check in each affected package) that:
>
> 1. Allowlists `http://` and `https://` only.
> 2. Resolves the hostname to its IP and rejects RFC-reserved ranges before making the request:
> - `169.254.0.0/16` (link-local, all cloud-metadata addresses)
> - `127.0.0.0/8`, `::1` (loopback)
> - `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (RFC 1918 private)
> - `fc00::/7` (IPv6 ULA)
> - `0.0.0.0/8` (current network)
> 3. Allows an environment-variable opt-in to a customizable allowlist for users who legitimately need to fetch from internal services.
>
> The opt-in pattern is what `mcp-server-fetch`'s existing `--ignore-robots-txt` flag models. The default should be safe; users who know what they're doing can opt out explicitly.
>
> ### Embargo
>
> I'd like to coordinate disclosure with the standard 90-day window. Public release planned for 2026-08-10 unless a fix is in active development, in which case happy to extend. Public release would include this writeup plus the reproduction runbook (no exploit payloads beyond what's already in the public scanner).
>
> I'm happy to test a candidate fix against both packages if you'd like a verification round before release.
>
> ### Tooling
>
> Findings produced by MCP-Scan, an open-source security scanner for MCP servers and AI agents I'm building as a capstone project. Code and full audit trail: https://github.com/desledishant10/mcp-scan
>
> ### Contact
>
> Dishant Desle - didesle7@gmail.com
>
> Thanks for taking a look.

## Timeline

- Referenced in commit 83468b7

- Referenced in commit 85e6a8d

- Referenced in commit 2b644e3

**policylayer-dan** commented on 2026-05-12T11:28:48Z:

> The root-cause fix does belong in the package, but it's worth being clear about the defence-in-depth layers available today while that fix lands.
> 
> **In-package:** scheme allowlist (`https` only), host denylist covering `169.254.0.0/16`, `fd00:ec2::254`, GCP `metadata.google.internal`, Azure `168.63.129.16`, and RFC 1918 ranges. IMDSv2 enforcement is a useful cloud-level control but not a substitute, as you correctly note for GCP/Azure and older AMIs.
> 
> **At the agent host:** iptables/nftables rules dropping egress to link-local and metadata ranges provide a host-level backstop that survives package upgrades breaking the allowlist.
> 
> **At the tool-call layer:** if you're running agents against MCP servers you don't control, a deny-by-default tool allowlist with scoped credentials per agent means a compromised or coerced `fetch` tool call can't reach credentials it was never provisioned to use. That enforcement-at-call-time layer is what PolicyLayer provides for multi-server MCP deployments.
> 
> The prompt-injection vector you describe is the hardest to close at the package level alone; layered controls are the only realistic posture.

- Referenced by PR #4226: fix(fetch): block private network URL fetches

**SyedAnas01** commented on 2026-05-22T23:40:52Z:

> ## mcp-safeguard now detects this vulnerability class automatically
> 
> I've added SSRF detection rules (SS-001, SS-002, SS-003) to mcp-safeguard — the open-source MCP security scanner — that catches exactly this vulnerability pattern via static analysis.
> 
> **Scan result against `mcp-server-fetch` v0.6.3:**
> ```
> [HIGH] SS-001 URL Parameter Without SSRF Protection
> Location: tool:mcp-server-fetch.fetch.inputSchema.url
> Evidence: Parameter(s) `url` accept unconstrained strings. No URL validation keywords found.
> CVSS: 7.5 — enables cloud IAM credential exfiltration via prompt injection
> 
> [HIGH] SS-002 Blind URL Fetch — No Scope Restriction Indicated 
> Location: tool:mcp-server-fetch.fetch.description
> Evidence: "grants you internet access" with no blocklist
> CVSS: 7.5
> ```
> 
> The scanner catches this via static analysis of the tool's JSON schema — no runtime execution needed. This means it can be run as a CI gate to prevent SSRF-vulnerable tool definitions from being shipped.
> 
> One additional attack vector I found: the `get_prompt` handler in `server.py` calls `fetch_url()` directly **without** calling `check_may_autonomously_fetch_url()`. The robots.txt check is completely bypassed when using the "fetch" prompt (as opposed to the tool). This is a separate code path that warrants explicit attention in the fix.
> 
> — Syed Anas Mohiuddin | mcp-safeguard — `pip install mcp-safeguard`

- Referenced by issue #3623: Security: mcp-safeguard SS-001 flags URL-accepting tools for SSRF risk — request security audit

- Referenced by issue #376: Security audit: mcp-safeguard SS-001 SSRF rule flags any URL-accepting tools in this server

- Referenced in commit 241995d

**xlyoung** commented on 2026-06-06T22:20:12Z:

> Great writeup — the cloud-metadata credential exfiltration vector is a serious blind spot in the MCP ecosystem.
> 
> For anyone looking for an automated way to catch this class of issues, MCP Doctor includes SSRF detection in its security scanner (flagged as `_check_ssrf`). It checks for:
> 
> - Dynamic URL construction from user input (`httpx.get(f"http..."` / `requests.get(f"http..."`)
> - Direct references to `169.254.169.254` cloud metadata endpoints
> - Localhost/internal service references (`localhost:PORT`)
> 
> We just added unconstrained parameter detection too (inspired by #3537) — since URL parameters without `maxLength` or `pattern` constraints are exactly the kind of injection surface you're describing here.
> 
> The `mcp-doctor audit` command runs all checks with CI/CD exit codes, so teams can gate MCP server deployments in pipelines:
> 
> ```bash
> mcp-doctor audit @modelcontextprotocol/server-fetch --threshold 60
> ```
> 
> Would love to hear thoughts on what additional SSRF-specific patterns we should be checking for.

**desledishant10** commented on 2026-06-08T00:00:33Z:

> Thanks @xlyoung glad someone else is digging into this.
> 
> A bit of context on how MCP-Scan handles SSRF: it does two passes. A static one that flags fetch-style tools without URL constraints (that's what caught mcp-server-fetch and mcp-server-http-request in the first place), and a dynamic one where the harness actually invokes the tool against a metadata URL and looks at what comes back. The dynamic side is how I got an EC2 instance to return live IAM credentials before filing this which is what made the disclosure actually stick.
> 
> Your pattern checks would catch a lot of the same surface. I went with AST analysis mostly because I kept running into code that built the URL with f-strings or imported the HTTP library under a different name, and string matching missed those. Probably worth running both against the same packages and seeing where they diverge.
> 
> DNS rebinding is a separate thing I added more recently same root cause (no validation), but it's about inbound requests from rebound origins rather than outbound. Different attack direction, different detector.
> 
> Different methodologies have different blind spots.

**zeweihan** commented on 2026-06-08T13:29:18Z:

> SSRF protection is critical for MCP servers, especially when they're deployed in enterprise environments where the server might have access to internal networks.
> 
> One pattern we've found effective in AI Workdeck (open-source AI workspace for legal teams using MCP agent orchestration): **domain allowlisting at the MCP proxy layer** rather than at individual server level.
> 
> Benefits of proxy-level control:
> 1. **Centralized policy**: Instead of each MCP server implementing its own SSRF protection, the proxy enforces a uniform policy across all servers
> 2. **Context-aware filtering**: Legal workflows need access to court websites, regulatory databases, and document storage — the proxy can maintain a curated allowlist per workflow type
> 3. **Audit trail**: The proxy logs all outbound requests with the agent's reasoning, creating a compliance-ready audit log
> 
> For the immediate fix in mcp-server-fetch, basic protections would include:
> - Block RFC 1918 addresses (10.x, 172.16-31.x, 192.168.x) and link-local addresses
> - Block metadata endpoints (169.254.169.254)
> - URL scheme restriction (http/https only)
> - Configurable domain allowlist/denylist
> 
> The proxy-level approach is more future-proof though, as the MCP ecosystem grows and more servers need network access.

**zeweihan** commented on 2026-06-08T13:31:05Z:

> Great find. SSRF via MCP tool inputs is a real attack surface — especially when agents run in cloud-hosted environments with implicit network trust.
> 
> We ran into this building AI Workdeck (legal document workspace using MCP orchestration). Our agents fetch documents from internal storage and external sources, and without SSRF guardrails, a crafted tool input could pivot to internal metadata endpoints.
> 
> A few patterns that helped us:
> 1. **Allowlist egress domains per tool** — document fetch tools only hit our storage backend, not arbitrary IPs
> 2. **Separate the agent's tool-invocation path from network access** — the MCP server validates URLs before forwarding
> 3. **Log + alert on unexpected DNS resolutions** — catches slow-roll SSRF that targets cloud metadata APIs
> 
> Happy to share our implementation details if useful. This is a standards-level concern — would be great to see a recommended SSRF mitigation pattern in the MCP spec itself.

- Referenced in commit 8114433

- Referenced in commit ee67467

- Referenced in commit bfacb1c

**desledishant10** commented on 2026-06-21T02:44:05Z:

> Quick status update for anyone tracking, day +39 post-disclosure.
> 
> PR #4226 (the proposed fix) is ready for merge: CI green (16/16 checks), outside review complete, fix shape independently verified end-to-end against the original probe. I re-verified the PR branch today via a containerized PoC harness same harness also confirms the latest PyPI release `mcp-server-fetch==2026.6.4` (uploaded 2026-06-04) is still vulnerable to the original probe.
> 
> Harness: https://github.com/desledishant10/mcp-witness/tree/main/poc/ssrf
> 
> Adding this here so the issue thread reflects the current state: the fix exists at the source level, but hasn't merged or shipped to PyPI yet. Original disclosure embargo is 2026-08-10.

**localden** commented on 2026-07-30T00:16:45Z:

> Closing as a duplicate of #3741; let's track it there.

- localden closed

- Referenced in commit 57c063b