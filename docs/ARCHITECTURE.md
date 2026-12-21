# Architecture

## Modular monolith

One backend codebase provides the FastAPI API and Celery workers as separate processes. The Next.js App Router frontend calls the API and uses Cytoscape.js for bounded graph views when that feature is built. Add modules as their use cases arrive.

| Module | Responsibility |
| --- | --- |
| Identity and access | Membership, repository grants, and request/worker authorization |
| Sources | GitHub transport, normalized source revisions, delivery ledger, and replay |
| Knowledge | Decisions, evidence, typed assertions, review, and temporal corrections |
| Search and graph | Tenant-authorized retrieval, historical reads, and Neo4j projection |

Route handlers validate input with Pydantic and call application services. Services own transaction boundaries and call typed storage and integration interfaces. Queue tasks use the same application services with a revalidated execution context. Start with direct calls between modules and add interfaces around external dependencies.

## Storage and consistency

PostgreSQL owns tenants, grants, source revisions, evidence, claims, and outbox records. pgvector keeps model-versioned embeddings alongside chunks and their authorization metadata. Start with an exact, scope-filtered similarity query and measure before introducing approximate indexing. Use PostgreSQL full-text search for lexical retrieval.

Neo4j holds a rebuildable projection of accepted claims for traversals. This adds a store to operate and introduces projection lag. Retaining canonical writes in one database avoids distributed transactions and permits replay. The UI can expose projection freshness, and graph reads recheck current access and canonical claim visibility before returning results. Bound traversal depth, result count, and runtime.

Redis is the Celery broker. A task carries identifiers and retrieves current state from PostgreSQL. Write the domain change and outbox record in one transaction. A dispatcher retries publication, and consumers commit idempotent effects by stable keys. Keep a per-claim revision watermark in the projection so late retries cannot resurrect deleted or superseded state. Reconcile stalled dispatch and projection rows from PostgreSQL.

## Proposed ingestion flow

1. Verify GitHub deliveries and persist a delivery ledger entry keyed by tenant, installation, and provider delivery ID. Acknowledge once the delivery and its outbox record are durable. Backfill through a resumable cursor.
2. Normalize source identity by provider, repository, source type and stable upstream identity. Persist revisions by immutable version where available, otherwise by deterministic content digest. Preserve observed time and distinct mutable revision metadata where needed.
3. Submit bounded text to a provider-independent extraction interface. Validate structured candidate claims, explicit timestamps and evidence locators. Record extraction provenance and deduplicate work on source revision plus extraction configuration version.
4. Apply ontology and evidence rules and route ambiguous candidates through review. Persist accepted claim versions and projection work atomically.

Celery delivery is at least once in the planned design. Use uniqueness constraints and transactional upserts at durable boundaries. Distinguish transient failures from invalid data and track terminal failures for operator replay. Re-check installation and repository authorization on replay.

## Operations

Local Compose runs PostgreSQL, Neo4j and Redis. Hosted topology, backups, secret management, worker limits and CI are later deliverables. Add GitHub Actions for lockfile-based installs, tests, type checks, frontend builds, and dependency review in week 2. Keep metrics for job lag, retries, projection drift, and model usage.
