---
name: api_multi_tenant_idor
description: Multi-tenant BOLA/IDOR, BFLA, and tenant-isolation playbook for REST and GraphQL APIs
---

# Multi-Tenant Authorization & IDOR Playbook

Systematically verify tenant isolation, object-level authorization (API1:2023), and function-level authorization (API5:2023).

## Checks
1. **Cross-tenant object replay (BOLA/IDOR)**: Replay `GET`, `PATCH`, `PUT`, and `DELETE` requests containing Tenant A identifiers (`id`, `uuid`, `accountId`, `orgId`) using Tenant B's bearer token or session cookie.
2. **Header / query tenant override**: Test `X-Tenant-ID`, `X-Org-ID`, `X-Workspace-ID`, or query parameter overrides (`?org_id=...`) alongside mismatched tokens.
3. **Privilege escalation (BFLA)**: Replay `/admin/*`, `/internal/*`, `/billing/*`, and export/invite endpoints using a standard non-admin token.
4. **Proof requirement**: Confirm actual unauthorized data disclosure or state mutation before reporting; discard opaque 403/404 or empty 200 responses.
