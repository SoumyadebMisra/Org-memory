# Product requirements

## GitHub Decision Memory

Engineering decisions get scattered across PR discussions, issues, and documentation. Engineers need to reconstruct why a change was made, what it superseded, and where the original reasoning lives. The initial buyer hypothesis is an engineering leader who wants to reduce repeated investigation during onboarding, handovers, and architecture reviews.

A tenant admin selects repositories from an approved GitHub App installation. Engineers search accepted decisions, open a decision timeline, inspect related entities, and follow citations to the source. The first release supports PRs, issues, ADR files and allowlisted Markdown documentation. ADRs are classified documents. Approved paths, repository selection, and history windows limit scope.

## Release acceptance

- A synthetic fixture containing all four source types produces a decision with inspectable supporting evidence. A citation identifies the exact source version and passage. GitHub links respect upstream permissions.
- An engineer can search by topic or repository, open a decision and its evidence, and inspect its supersession history at a chosen date.
- Delivery retries and overlapping webhook/backfill windows produce one source revision per stable identity. Unsupported or ambiguous candidates can be reviewed without becoming accepted facts.
- Two-tenant and same-tenant restricted-repository tests cover search, graph expansion, detail views, citations, and jobs.
- An admin can see sync status, revoke a repository, and request data deletion. Revocation closes reads immediately through the authorization boundary while deletion runs asynchronously.

## Pilot measures

Measure time to find a cited answer on a fixed synthetic task set. Record reviewed-claim precision, citation passage accuracy, ingestion lag, and model spend per processed source revision. Establish baselines in week 8 and agree thresholds before the pilot. Track per-tenant usage to inform pricing and service limits.

Service ownership, dependency reasoning, incidents, other connectors, autonomous agents, and billing are later product increments. The MVP UI focuses on search, decision detail, timelines, and bounded graph exploration.
