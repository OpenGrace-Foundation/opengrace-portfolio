# Source provenance manifest

This public copy was curated from a **private** engineering repository. References below identify internal source records for provenance, not publicly accessible URLs. External reviewers should treat claims based solely on private records as reported evidence, not independently inspectable proof.

**Private source:** `OpenGrace-Foundation/opengrace-architecture` (remains private).
**Product baseline:** `main`.
**Engineering snapshot:** `task/AI-WORKFLOW-001@33136b3e397a9e66c2edd0986444eb7c3c6ff452`.
**Recursive ADR source:** `main:decisions/ADR-recursive-ai-memory.md@dab187d5645d723f2aafbdc7a21856391da64f65`.

| Public material | Private source path | Source revision / evidentiary level |
| --- | --- | --- |
| Application platform summary | `architecture/system-overview.md`; `CURRENT_STATE.md` | `main`, inspected project documentation |
| Recursive memory synopsis | `decisions/ADR-recursive-ai-memory.md` | `dab187d5645d723f2aafbdc7a21856391da64f65`, architectural direction |
| Harness independence | `decisions/ADR-009-harness-independent-engineering-memory.md` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, direction |
| Design-continuity reconciliation | `docs/architecture/engineering-memory-design-continuity.md` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452` |
| Engineering roadmap | `ROADMAP.yaml` and `PROGRESS.yaml` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452` |
| F07 offline prototype | `ai-workers/tasks/AI-WORKFLOW-001/validator/progress_recovery.py` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, implementation inspected |
| F07 recovery tests | `ai-workers/tasks/AI-WORKFLOW-001/validator/test_progress_recovery.py` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, source inspected |
| Delegation scope tests | `ai-workers/tasks/AI-WORKFLOW-001/validator/test_delegation.py` | `052feba3ae954b68a282c7fc8574ce38340c96dd`, source inspected |
| Architect metrics | `ai-workers/tasks/AI-WORKFLOW-001/progress/architect-recovery-test.md`; `architect-recovery-round-3.md` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, Owner-provided/self-authored diagnostics |
| Lead metrics | `ai-workers/tasks/AI-WORKFLOW-001/progress/lead-recovery-rounds-2-3.md` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, self-authored assessment |
| F07 payload measurements and limitations | `ai-workers/tasks/AI-WORKFLOW-001/progress/workflow-testing-continuity.md` | `33136b3e397a9e66c2edd0986444eb7c3c6ff452`, local checkpoint |
| Lead/Coder pilot | `ai-workers/tasks/AI-WORKFLOW-001-P6-L02/report.yaml` | `eaace63dd6ae11307960117173a22ddde8fe17ad`, Lead report |
| Bounded independent review | `ai-workers/tasks/AI-WORKFLOW-001-P6-L01/review.yaml` | `eb27e3a5bff927d699c85c162fe90b61b657af17`, specific PASS with outstanding findings |
| Outbound authentication | `work-records/2026-11-05-outbound-service-v8-auth/README.md` | `main`, deployment observation and user-run test record |

**Sanitization:** No private Git history, credentials, internal account identifiers, private branch contents in bulk, authorization policies, actual customer records, runtime endpoints or infrastructure inventory were transferred. Published F07 files are adapted for standalone demonstration (imports, F07-only schema, and removal of one private-fixture compatibility test). The delegation excerpt is newly adapted, not a verbatim private-source copy. Source paths and commit IDs serve as provenance labels; the public reviewer can inspect only the curated public artifacts.

**Limitation:** Publication itself does not provide independent access to the source repository or verify private-source authenticity. Request explicit separate access if an audit requires the private originals.
