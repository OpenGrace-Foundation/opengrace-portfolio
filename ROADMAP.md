# Development roadmap and maturity

**Source snapshot:** OpenGrace private engineering branch `task/AI-WORKFLOW-001` at `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, 2026-12-04. This document is not an operational project tracker.

| ID | Objective | Source status | Portfolio interpretation |
| --- | --- | --- | --- |
| P0 | Planning reconciliation | DONE | Historical planning records preserved; not equivalent to engineering adoption |
| P1 | Document standards | IN_PROGRESS | Candidate form/size/reference rules developed and validated selectively |
| P2 | Recursive memory structure | IN_PROGRESS | Owner-approved design; initial prototypes/tests, full recovery scenarios incomplete |
| P3 | Workflow forms/validation | IN_PROGRESS | Schema candidates and regression checks; consistency gaps remain |
| P4 | Bootstrap and role contracts | IN_PROGRESS | Recovery candidates, role handoff behavior requires further verification |
| P5 | Authorization/workflow coordination | IN_PROGRESS | Bounded testing grant and pilots; runtime enforcement deferred |
| P6 | Memory migration | IN_PROGRESS | Existing state/evidence reconciliation and partial live delegation tests |
| P7 | Independent verification | PENDING | Full semantic continuity, negative cases and replacement-worker acceptance |
| P8 | Controlled adoption | PENDING | Owner approval and integration follow P7 |
| AI-RESOLVER-001 | General deterministic resolver | PAUSED | Not activated or deployed by this portfolio |

## Next engineering validation

- Demonstrate recovery of selected nested PROGRESS across new sessions and task switching.
- Test ADR recovery scenarios with correct pinned references, stale/missing/recursive reference handling and consistent publication.
- Independently assess exact retrieval volumes under comparable conditions; measure actual tokens only if available.
- Improve multi-agent execution continuity: past sessions sometimes terminated prematurely without established blockers.
- Reconcile forms, validators and recorded evidence before broad adoption.
- Keep runtime security and authorization separate from memory indexing.

**Planned, not complete:** programmable context lifecycle management, automatic chat-context disposal, reliable autonomous worker-to-worker triggering and complete model-agnostic unattended execution.
