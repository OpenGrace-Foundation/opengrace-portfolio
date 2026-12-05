# Recursive AI engineering memory — public design synopsis

**Decision date:** 2026-12-03. **Decision status:** Owner accepted architectural direction; implementation and operational adoption pending. The description reflects the later 2026-12-04 terminology reconciliation: management levels use ROADMAP, not a separate Lead lifecycle PLAN.

## Three memory layers

| Record | Responsibility | Usual retrieval |
| --- | --- | --- |
| ROADMAP | Stable objectives, dependencies, priorities, acceptance criteria and lifecycle history | Planning, state changes, or when active index cannot resolve a task |
| CURRENT_STATE | Short-term active tasks and verified working locations only | Switch to a different active objective |
| PROGRESS | Current working memory: execution position, completed/in-progress/pending steps, decisions, blockers, evidence and next action | Resume current task |

An inactive objective is removed from CURRENT_STATE but retained in ROADMAP and historical evidence. Switching focus does not mean a formal pause.

## Recursive management

A management scope may have its own ROADMAP, CURRENT_STATE and PROGRESS. The same pattern can be repeated for children; depth does not define the role. An Architect may directly own nested objectives, while delegated Lead-managed work receives its own scope. A simple/atomic Coder task may require only assignment, PROGRESS and report.

```text
Project: ROADMAP / CURRENT_STATE / PROGRESS
  └── Active task: ROADMAP / CURRENT_STATE / PROGRESS
      └── Delegated Lead scope: ROADMAP / CURRENT_STATE / PROGRESS
          └── Coder work order: assignment / PROGRESS / report
```

## Context recovery

Resume the selected execution path, following explicit PROGRESS pointers toward a scoped leaf. When changing active focus, use CURRENT_STATE to find the target. Consult ROADMAP for lifecycle, prerequisites, registration, inactive tasks or missing locations. Recover current authority and mandatory requirements separately. Do not scan siblings or retrieve all historical evidence by default.

Use exact Git revisions for immutable evidence and reconcile head changes before continuing. A reference or a passed unit test never grants execution authority.

## Example transition

- While objective P2 remains active, its verified checkpoint stays preserved.
- To work on already-active P4, find its location in CURRENT_STATE and retrieve its PROGRESS.
- Update selected focus only after verifying the target. Neither objective needs to be paused.
- Completing a task requires evidence and applicable acceptance; only then update the lifecycle and remove the active location.

## Design and tested implementation are not the same

The original design specifies thirteen recovery scenarios, including missing context, task switching, pause/resume, role boundaries, cancellation, requirement changes and publication consistency. They have **not all been independently verified**.

The included offline implementation demonstrates bounded F07 explicit collection references, immediate/on-demand expansion, pinned Git reads, and negative tests for malformed/escaping/cyclic references. It does not implement the complete recursive worker controller or an active general-purpose resolver. See [representative source](../evidence/README.md).
