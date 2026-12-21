# Working on OrgMemory

Start with the product requirements, architecture, roadmap, and progress checklist in `docs/`. Confirm the active milestone before writing code.

For each milestone, explain the problem and relevant engineering concepts, present the design and trade-offs, and break the work into small tasks. Agree on which business logic the maintainer will implement. Leave those tasks to the maintainer unless they explicitly delegate them. Review their implementation when requested and keep `docs/PROGRESS.md` current with completed work, verification, and open items.

Keep type and module boundaries explicit. Prefer focused Pytest tests that capture important invariants, especially duplicate deliveries, historical corrections, evidence access, and cross-tenant denial. Use Pydantic to validate external data. All accepted claims require evidence. Tenant and repository authorization must apply to every data access path.

Use synthetic data and independently created examples only. Never use employer information, source code, documentation, or infrastructure. Obtain explicit approval before public deployment, purchasing services, or connecting private organisational repositories.

The foundation milestone covers documents, local infrastructure, and minimal application entry points. GitHub ingestion, LLM extraction, and graph construction belong to later milestones.
