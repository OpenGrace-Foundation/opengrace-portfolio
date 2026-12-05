# Project overview

## Purpose

OpenGrace AI is an initiative to create a modular AI application platform and a model-independent framework for long-running AI-assisted software engineering.

The engineering framework targets three recurring problems: (1) an LLM session cannot be treated as durable project memory, (2) exhaustive retrieval can consume significant context and obscure the current task, and (3) multiple AI workers need explicit responsibilities, checkpoints, evidence and independent acceptance.

## Solution architecture

### A. Omnichannel AI platform

Inbound Facebook Messenger and Telegram events reach channel-specific Cloudflare Workers. A shared Supabase backend maintains conversation/identity state, resolves recent context, acquires a per-user processing lock and calls a Dify/OpenAI workflow. Responses are persisted and forwarded through an outbound service and channel adapters. RAG and business-tool integration are part of the broader platform architecture.

This is a high-level documented architecture, not a claim that every future management feature or tenant-isolation requirement has been implemented. See [architecture overview](architecture/README.md) and [application evidence](PROJECT_EVIDENCE.md#application-platform).

### B. AI engineering framework

- **Durable memory:** GitHub records architecture, assignments, status, working checkpoints, review results and history.
- **Recursive scopes:** project and management tasks follow consistent ROADMAP, CURRENT_STATE and PROGRESS semantics; the model supports nested tasks without forcing a separate role at every depth.
- **Selective retrieval:** a worker follows current focus and exact references; policies/authorization are checked separately and only applicable material is retrieved.
- **Delegation:** Architect defines architecture and acceptance, Lead coordinates design/integration, Coder implements scoped work, Reviewer assesses independently.
- **Recovery:** replacement workers should be able to reconstruct scope and continue from verified evidence without predecessor chat history.
- **Portability:** LLM and session memory are conveniences, not the authoritative source.

The recursive design is an **Owner-accepted architectural direction**. Full implementation, fresh-worker recovery acceptance and operational adoption remain pending. See [recursive memory](architecture/RECURSIVE_MEMORY.md), [roadmap](ROADMAP.md), and [evidence](PROJECT_EVIDENCE.md).

## Technology used

Cloudflare Workers; Supabase/Postgres; Dify; OpenAI APIs; GitHub and Git workflows; Python and YAML for engineering record validation and offline recovery tests. These are observed project components, not an assertion that the engineering framework requires or exclusively supports a particular LLM provider.

## Technical contributions demonstrated

The Founder / Principal AI Architect is responsible for architecture, requirement boundaries, interfaces, design decisions, risk evaluation and independent acceptance criteria. The repository demonstrates architecture documentation, decisions, scoped delegation design, Git evidence discipline, local validation and iterative diagnosis of actual workflow failures.

Selected results include offline F07 collection recovery and validation, exact Git revision retrieval, assignment-scope negative tests, a delegated Lead/Coder pilot and measured document-retrieval observations. These are bounded demonstrations, not proof of fully autonomous, uninterrupted multi-agent operation.

## Key technical trade-offs

- Git references and structured records add maintenance and validation cost but support provenance and model portability.
- Lazy retrieval can reduce immediate document bytes; full retrieval may read *more* files and bytes than an unpartitioned record.
- Documents cannot substitute for tested runtime authorization or identity enforcement.
- Natural-language agents can terminate early or produce malformed evidence; the project explicitly tracks those defects.
- Conventional ChatGPT sessions do not offer arbitrary deletion of earlier context; future context lifecycle management requires a suitable execution harness.

## Scope of this publication

The complete operational repository is private and intentionally excluded. This portfolio reproduces a sanitized architecture synopsis, technical evidence, representative offline implementation and original design semantics. Reviewers should cite [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md), but cannot independently inspect private records unless separately granted access; claims are limited accordingly.
