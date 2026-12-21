# Twelve-week roadmap

At the start of each week, walk through the problem, concept and trade-offs. Confirm the maintainer-owned task, agree on an exit check, and record results in the [progress checklist](PROGRESS.md). Use synthetic fixtures throughout development.

| Week | Problem and engineering concept | Small tasks and exit check | Maintainer-owned practice |
| --- | --- | --- | --- |
| 1 | Establish scope and reproducible local boundaries | Write requirements and ADR-level design notes, add local services, scaffold API and web app, lock dependencies | Review scope and trade-offs |
| 2 | Enforce tenant and repository isolation | Enable pgvector by migration, add GitHub Actions, build membership and grant checks | Implement the authorization predicate and denial tests |
| 3 | Model sources that change over time | Define typed source identity and revisions, create synthetic fixtures, test edited content and duplicates | Implement normalized revision identity |
| 4 | Receive deliveries safely | Design durable delivery ledger and outbox, add webhook validation, test duplicate and invalid deliveries locally | Implement ledger idempotency |
| 5 | Fill history and recover interruptions | Add resumable backfill and queue retries, test overlapping backfill and deliveries | Implement cursor checkpointing |
| 6 | Extract bounded candidate knowledge | Define model interface and typed output, build fake provider, validate evidence anchors | Implement evidence passage validation |
| 7 | Preserve corrections and rationale | Add review and versioned facts, implement valid/recorded time queries, test late corrections | Implement the temporal update rules |
| 8 | Measure extraction quality | Label synthetic claims and citations, record baseline quality and processing cost | Define review rubric and adjudicate failures |
| 9 | Traverse related decisions | Build reversible Neo4j projection, add replay and bounded query tests | Implement the projection mapping |
| 10 | Find and inspect decisions | Combine lexical/vector retrieval, add detail and timeline, wire Cytoscape.js exploration | Implement evidence-aware retrieval ranking |
| 11 | Operate and recover safely | Exercise revoke/delete flows, restore a synthetic backup, measure lag and resource use | Implement deletion reconciliation |
| 12 | Validate pilot readiness | Run scenario tests and usability sessions on fixtures, review unit economics and approval gates | Lead acceptance review and pilot decision |
