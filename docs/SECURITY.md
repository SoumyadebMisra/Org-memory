# Security requirements

These controls are release criteria for later milestones. The foundation uses local credentials, loopback-published infrastructure ports, and synthetic examples.

## Tenant and repository authorization

Derive tenant scope from the authenticated identity and active membership. A user-supplied tenant or repository ID is only a selector. Support tenant admins and engineers, and require repository grants for content access. An installation's access alone does not grant access to every tenant user. Apply current authorization even to historical reads.

Use composite tenant keys and tenant-safe foreign keys in PostgreSQL. Use row-level security as defense in depth with transaction-local tenant context and application roles that cannot bypass it. Include tenant and repository scope in lexical and vector search, caches, audit views and job lookups. Use tenant-constrained parameterized Cypher and authorize every projected path and returned claim against current canonical permissions. Cross-repository claims require access to all contributing repositories until an explicitly validated finer-grained visibility model exists. Deny access on missing scope.

## GitHub and model boundaries

Use a least-privilege, read-only GitHub App on selected repositories. Verify webhook HMAC-SHA256 over the raw body with constant-time comparison before parsing or dispatch, enforce size limits, deduplicate deliveries, and resolve installation and repository scope server-side. Use short-lived installation tokens and secret storage in hosted environments.

Treat PRs, issues and documents as untrusted input. The extractor has no tool access and its output cannot alter permissions or execute commands. Validate structured outputs, evidence, and size limits. Require an approved provider and retention policy before sending real tenant text to a model. Avoid raw content, prompts, credentials and tokens in logs.

## Lifecycle and release checks

Encrypt transport and hosted storage, restrict service access, and audit membership, repository grants, review changes, and deletion. Define content and backup retention before a pilot. Revocations deny reads immediately. Deletion jobs remove source text, derived claims, embeddings, graph projections and caches, and track expiration of backups under the retention policy. Recovery must reapply deletion and revocation records before reopening reads.

Release tests cover forged deliveries, duplicate events, cross-tenant and restricted-repository access, prompt injection handling, stale projections after revocation, and deletion across stores. No public deployment, purchases, or private organisational connections without explicit approval.

References. [OWASP multi-tenant security](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) and [GitHub webhook delivery validation](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries).
