# Knowledge graph ontology

Every entity and assertion is tenant-scoped. Use stable application IDs and map GitHub identities by provider and immutable upstream identifier when available. Keep human-readable names mutable. Resolve ambiguous identities as candidates for review.

| Concept | Meaning | Scope |
| --- | --- | --- |
| Repository | A selected GitHub repository | MVP |
| Source and SourceRevision | Logical PR, issue, or document and an immutable observed version | MVP |
| Evidence | Exact passage in one source revision | MVP |
| Decision | A stable identity for an architectural choice with a title and versioned rationale and status | MVP |
| Topic | A reviewed search label | MVP |
| Service, Team, Incident | Catalogue component, ownership group, and operational event | Later |

| Predicate | Direction | Scope |
| --- | --- | --- |
| DISCUSSED_IN | Decision → Source | MVP |
| APPLIES_TO | Decision → Repository | MVP |
| TAGGED_WITH | Decision → Topic | MVP |
| SUPERSEDES | New Decision → Prior Decision | MVP |
| DEPENDS_ON | Service → Service | Later |
| OWNED_BY | Service → Team | Later |
| AFFECTED | Incident → Service | Later |

Represent an assertion as a versioned subject, predicate, and object tuple with linked evidence and provenance. Store mutable decision details using the same versioning and evidence rules. Use explicit decision states such as proposed, accepted, rejected, and superseded. A merged PR alone does not establish acceptance of every decision discussed in it.

## Evidence and time

Record source repository, immutable revision ID or digest, passage locator, retained excerpt or digest, canonical link, and observed timestamp. Files can cite commit SHA, path, and line span. For mutable PR or issue text, use a stable object link plus the retained, access-controlled revision and passage offsets. Store extractor and prompt/schema version, run ID, and review outcome. Every accepted claim version needs at least one supporting passage. An unsupported model candidate stays outside the accepted graph.

Track two UTC intervals with inclusive starts and exclusive ends. Valid time describes when the claim held in the organisation. Recorded time describes when OrgMemory held that version of the claim. A null end is open. An unknown effective start is explicit and excluded from dated queries unless the user requests undated claims. A dated query selects versions containing both the effective time and the knowledge cutoff. Corrections close the recorded interval and append versions with the corrected valid interval. Preserve prior versions unless retention or deletion requires removing them.

Synthetic example. An invented Orchard Ledger ADR states that the team adopted queue-based exports on 10 March 2026. OrgMemory first records the decision on 14 March. A query for what held on 12 March can include the decision when queried with a knowledge cutoff of 15 March, but excludes it with a cutoff of 13 March. If a June ADR replaces it, close the previous decision's accepted interval at the new effective date and add a cited SUPERSEDES assertion.
