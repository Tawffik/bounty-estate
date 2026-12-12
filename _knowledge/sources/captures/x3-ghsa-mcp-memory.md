fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X3)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] mcp-memory-service: OAuth read-only clients can write and delete memories through MCP tools/call · CVE-2026-49291 · GitHub Advisory Database · GitHub — github.com (2026-05-25)
https://github.com/advisories/ghsa-2r68-g678-7qr3

mcp-memory-service: OAuth read-only clients can write and delete memories through MCP tools/call · CVE-2026-49291 · GitHub Advisory Database · GitHub

## mcp-memory-service: OAuth read-only clients can write and delete memories through MCP tools/call 

 Published 

May 25, 2026

 mcp-memory-service (pip) 

## Affected versions

<= 10.65.1

## Patched versions

10.65.3

## Summary

The HTTP MCP JSON-RPC endpoint at `/mcp` requires only OAuth `read` scope for all requests, then dispatches `tools/call` directly to handlers that include mutating tools. A read-only OAuth client can call `store_memory` and `delete_memory` through MCP even though the corresponding REST endpoints require `write` scope.

## Technical Details

`src/mcp_memory_service/web/api/mcp.py` declares `mcp_endpoint` with `user: AuthenticationResult = Depends(require_read_access)`. For `tools/call`, it extracts the requested tool name and arguments, then calls `handle_tool_call(storage, tool_name, arguments)` without passing the authenticated user or checking a per-tool required scope.

The MCP tool registry includes both read tools and write tools. In the same handler file, `store_memory` creates a `Memory` object and calls `storage.store(...)`, while `delete_memory` calls `storage.delete(content_hash)`. These operations are reachable with only the `read` scope.

The REST endpoint demonstrates the intended boundary: `POST /api/memories` uses `Depends(require_write_access)` and rejects a read-only token with 403 `insufficient_scope`.

## Reproduction

1. Enable OAuth and disable anonymous access.
2. Generate a valid OAuth JWT with only `scope: read`.
3. Confirm the REST write endpoint rejects it:

```
POST /api/memories
Authorization: Bearer <read-only-token>
Content-Type: application/json

{"content":"rest denied control"}
```

Expected and observed: HTTP 403 with `Required scope 'write' not granted`.

4. Send the same read-only token to the MCP endpoint:

```
POST /mcp
Authorization: Bearer <read-only-token>
Content-Type: application/json

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "store_memory",
    "arguments": {
      "content": "mcp read scope stored this",
      "tags": ["poc"]
    }
  }
}
```

Observed: HTTP 200 JSON-RPC success and the storage `store` sink is reached.

5. A read-only token can also call `delete_memory` through MCP if it knows a content hash:

```
POST /mcp
Authorization: Bearer <read-only-token>
Content-Type: application/json

{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "delete_memory",
    "arguments": {"content_hash": "<known_hash>"}
  }
}
```

Observed: HTTP 200 JSON-RPC success and the storage `delete` sink is reached.

## Impact

A client intended to be read-only can inject or delete memories through the MCP API. This can corrupt the memory database, influence future agent context, and destroy stored user memories without the OAuth `write` scope required by the REST API.

## Affected Versions

Confirmed present on current main commit `c99a922477df41f75a44db11182ae48a57311910` and latest release tag `v10.65.0` (`4eb4a62665589f9dd9f8c393afa32de434b4098a`).

## Suggested Fix

Enforce authorization per MCP tool at `tools/call` time. Require `write` for `store_memory` and `delete_memory`, keep `read` only for read-only tools, and add regression tests proving direct `tools/call` to mutating tools is rejected before the handler reaches storage when the caller has only `read` scope.

### References

- GHSA-2r68-g678-7qr3
- https://nvd.nist.gov/vuln/detail/CVE-2026-49291
- https://pypi.org/project/mcp-memory-service/10.65.3
- https://web.archive.org/web/20260508112116/https://github.com/doobidoo/mcp-memory-service

![@doobidoo](https://avatars.githubusercontent.com/u/5000709?s=40&v=4) doobidoo published to doobidoo/mcp-memory-service 

May 25, 2026

 Published by the National Vulnerability Database

Jun 19, 2026

 Published to the GitHub Advisory Database 

Jun 26, 2026

Jun 26, 2026

 Last updated 

Jun 26, 2026

### Severity

 High 

 This score calculates overall vulnerability severity from 0 to 10 and is based on the Common Vulnerability Scoring System (CVSS). 

#### CVSS v3 base metrics

 Attack vector 

Network

 Attack complexity 

Low

 Privileges required 

 User interaction 

 Scope 

Unchanged

 Confidentiality 

 Attack vector: More severe the more the remote (logically and physically) an attacker can be in order to exploit the vulnerability. 

 Attack complexity: More severe for the least complex attacks. 

 Privileges required: More severe if no privileges are required. 

 User interaction: More severe when no user interaction is required. 

 Scope: More severe when a scope change occurs, e.g. one vulnerable component impacts resources in components beyond its security scope. 

 Confidentiality: More severe when loss of data confidentiality is highest, measuring the level of data access available to an unauthorized user. 

 Integrity: More severe when loss of data integrity is the highest, measuring the consequence of data modification possible by an unauthorized user. 

 Availability: More severe when the loss of impacted component availability is highest. 

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:H

0.488%

 This score estimates the probability of this vulnerability being exploited within the next 30 days. Data provided by FIRST. 

(43rd percentile)

### Weaknesses

 Weakness CWE-862 

#### Missing Authorization

 The product does not perform an authorization check when an actor attempts to access a resource or perform an action. Learn more on MITRE.

 doobidoo/mcp-memory-service 

- ![@DavidCarliez](https://avatars.githubusercontent.com/u/271374756?s=40&v=4) DavidCarliez Reporter
