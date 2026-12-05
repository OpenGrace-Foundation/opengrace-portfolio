# Architecture

## Application message path

```mermaid
flowchart LR
    C[Facebook / Telegram] --> W[Cloudflare channel adapter]
    W --> S[Supabase chat backend]
    S --> D[Dify / LLM / RAG and tools]
    D --> S
    S --> O[Supabase outbound service]
    O --> W
    W --> C
```

The backend manages customer context, limited recent conversation history, message deduplication, a runtime lock and outbound delivery. Trust boundaries include channel authentication, trusted tenant mapping, backend caller authentication, application-scoped database access and authorization at RAG/tool boundaries.

This is a **documented functional view**, not a network or security certification. Some advanced tenant controls, management tools and complete end-to-end regressions are unfinished.

## Engineering memory and workflow

```mermaid
flowchart TD
    A[Project PROGRESS: selected task] --> B[Task PROGRESS: selected objective]
    B --> D[Delegated management PROGRESS: selected work]
    D --> L[Leaf PROGRESS: checkpoint / next step]
    A -. "location on focus change" .-> C[CURRENT_STATE: active locations]
    C -. "missing or inactive" .-> R[ROADMAP: lifecycle and dependencies]
    L --> E[Git evidence and reports]
    E --> V[Independent review / acceptance]
```

ROADMAP owns lifecycle, CURRENT_STATE points to active work, and PROGRESS carries current execution context. Exact paths and revisions provide provenance. An explicit dependency resolver is separate from task navigation and from execution authorization. See [recursive design](RECURSIVE_MEMORY.md).

## Responsibilities

| Role | Architectural responsibility |
| --- | --- |
| Architect | Scope, architecture, interfaces, requirements, risks and acceptance criteria |
| Lead | Detailed design, task coordination, Coder oversight and integration checks |
| Coder | Authorized implementation, unit tests, checkpoint and delivery evidence |
| Reviewer | Independent review within granted scope |

Parent assigns; assignee owns its working record; reviewer owns review; completion and adoption are distinct from implementation.

## Integration and maturity

The application platform has documented live message-processing observations and specific authentication tests. Engineering-memory prototypes and delegated test workflows have local evidence. Generalized autonomous dispatch, runtime authorization enforcement, complete context reinitialization, cross-harness acceptance and full adoption are not demonstrated here.
