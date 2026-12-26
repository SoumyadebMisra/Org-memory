# Project progress

## Week 1 · Foundation

- [x] Inspect initial repository.
- [x] Document MVP requirements, architecture, security, ontology and roadmap.
- [x] Add local infrastructure configuration and application entry points.
- [x] Validate Compose configuration, loopback bindings, and documentation links.
- [x] Verify the FastAPI liveness endpoint responds over HTTP.
- [x] Build and type-check the Next.js frontend. Verified with `npm run typecheck` and `npm run build -- --webpack`. Turbopack could not bind its worker port in the verification environment.

- [x] Verify PostgreSQL, Neo4j, and Redis reach healthy status with `docker compose up --wait`. Used `POSTGRES_PORT=15432` because port 5432 was already in use.
- [ ] Review foundation design together before starting week 2.

### Codex Cloud development

- [x] Add a lockfile-based setup script and document the Cloud configuration and preview commands.
- [x] Verify dependency installation, the webpack build, type-checking, and both HTTP entry points in a clean local checkout.
- [ ] Publish the private Codex Cloud environment and verify both apps in a new Cloud task.

## Upcoming milestones

- [ ] Week 2 · Tenant authorization, migrations and CI.
- [ ] Weeks 3–5 · Source revisions, delivery ledger and resumable backfill.
- [ ] Weeks 6–8 · Provider interface, evidence validation, temporal review and evaluation.
- [ ] Weeks 9–10 · Graph projection, search and decision UI.
- [ ] Weeks 11–12 · Operational verification and pilot decision.

## Phase 2 · Company documents and access

- [x] Add company memberships, operator-issued bearer credentials, and an initial PostgreSQL migration.
- [x] Add company document creation, listing, reading, and replacement. Add read and replacement endpoints for the manually maintained company graph.
- [x] Cover role permissions, company isolation, credential rotation, expiration, and revocation with PostgreSQL-backed tests.
- [ ] Add repository grants for future GitHub sources, pgvector enablement, and CI.
