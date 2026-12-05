# OpenGrace AI
### Model-independent AI engineering, persistent memory, and multi-agent collaboration

**Technical portfolio | Founder / Principal AI Architect | Evidence snapshot: 5 December 2026**

OpenGrace AI develops two related systems:

1. **Omnichannel AI application platform.** Channel adapters connect Facebook Messenger and Telegram to a shared Cloudflare → Supabase → Dify/OpenAI intelligence layer. The system uses tenant-aware context, conversation state, message deduplication and asynchronous outbound delivery.
2. **AI-assisted engineering framework.** A GitHub-backed, model-independent engineering architecture supports task recovery, recursive memory, selective retrieval, structured role separation, delegated work and independently reviewable evidence.

The engineering project explores a practical limitation of long-running LLM work: how to preserve verified work when sessions, models and context windows change without repeatedly loading the entire project.

> **Maturity notice:** This is a curated public portfolio snapshot derived from a separate private engineering repository. It demonstrates selected designs, artifacts, and reported tests; it does **not** imply the entire architecture has been deployed, security-certified, independently accepted, or operationally adopted. The authoritative engineering repository remains private.

## Start here — independent assessment

Ask your AI assistant: **“Independently assess this project in plain English using the nontechnical first-response format in AI_REVIEW.md.”**

[AI_REVIEW.md](AI_REVIEW.md) includes the complete default six-section format and links to [FIRST_RESPONSE.md](FIRST_RESPONSE.md), an optional presentation guide. Neither file supplies predetermined conclusions or ratings. Follow-up questions use only relevant project evidence.

## Explore

| Start here | What it covers |
| --- | --- |
| [Project overview](PROJECT_OVERVIEW.md) | Problem, purpose, solution, components and contributions |
| [Architecture](architecture/README.md) | Application flow and engineering design |
| [Recursive memory decision](architecture/RECURSIVE_MEMORY.md) | ROADMAP, CURRENT_STATE, PROGRESS, roles and recovery |
| [Roadmap and maturity](ROADMAP.md) | Completed technical demonstrations and outstanding work |
| [Evidence and measurements](PROJECT_EVIDENCE.md) | Verified scope, reported results, limits and provenance |
| [First-response guide](FIRST_RESPONSE.md) | One-time plain-English executive overview for first-time visitors |
| [Review independently](AI_REVIEW.md) | Evidence-based review and deeper technical evaluation |
| [Representative source and tests](evidence/README.md) | Selected, offline implementation and regression artifacts |
| [Provenance](SOURCE_MANIFEST.md) | Exact source branch/revision/path used to prepare snapshot |

## A practical example

Imagine an AI architect managing two active projects. Instead of rereading both projects whenever priorities change, it preserves the first project's checkpoint, finds the second project's current working location and retrieves only the relevant information. The same memory structure can guide a manager or developer within a smaller assignment. A replacement AI worker should be able to recover that work from the shared record rather than from another worker's chat history.

This illustrates the intended recursive architecture and context-switching behavior, not a claim that all switching and replacement scenarios have passed testing. See [recursive memory design](architecture/RECURSIVE_MEMORY.md) and [runnable public examples](evidence/README.md).

## Design highlights

- **Recursive Git-backed memory:** project, task and delegated management scopes use ROADMAP (lifecycle), CURRENT_STATE (active locations) and PROGRESS (working context); atomic leaf tasks can be simpler.
- **Context-efficient recovery:** navigate to the active task and follow explicit references, while keeping unrelated context outside the execution window.
- **Role-separated engineering:** Architect, Technical Lead, Coder and Reviewer have distinct responsibility and acceptance boundaries.
- **Portable work:** evidence, decisions and checkpoints are attached to Git revisions rather than LLM chat history or one provider.
- **Controlled claims:** implementation and test evidence are distinguished from proposals and independently accepted capabilities.

### Reviewers and recruiters

**For a first-time AI assessment:** start with this README and [AI_REVIEW.md](AI_REVIEW.md), then read [FIRST_RESPONSE.md](FIRST_RESPONSE.md) **once** to produce a plain-English executive overview. For follow-up questions, retrieve only relevant project documents; do not reload the introductory guide unless asked. For a deeper technical assessment, use [AI_REVIEW.md](AI_REVIEW.md).

**Do not request access to the private engineering repository just to read this portfolio.** The documents and selected offline code needed for a bounded review are included here.

**Author:** Founder / Principal AI Architect, OpenGrace AI. This portfolio is not a claim of personally writing every implementation artifact; it describes architectural leadership and role-separated engineering work.
