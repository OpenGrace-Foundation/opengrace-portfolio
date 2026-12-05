# Project evidence — scoped findings and limitations

**Method:** The founder's private engineering repository was inspected at immutable versions. This public portfolio contains summarized, sanitized observations and selected offline source/tests. A public reviewer can inspect *these artifacts*, but cannot independently corroborate private commit contents without source repository access. Source revision and original path are listed in [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md).

## Engineering memory and retrieval

### Reported Architect recovery experiments — December 3

| Measure | Fresh recovery | Same-session continued recovery | Changed-context recovery |
| --- | ---: | ---: | ---: |
| New documents | 10 | 0 | 5 |
| New UTF-8 document bytes | 22,354 | 0 | 10,240 |
| Git HEAD checks | 2 | 2 | 2 |

Fresh and continued comparison used an Owner-supplied diagnostic report; the continuing session reused earlier context. Changed-context recovery reported changed root and working PROGRESS revisions. **Important:** different retrieval scopes and cache conditions prevent claiming a controlled token-cost or latency reduction. These numbers represent reported document payloads, not model tokens; fresh-session independence was not verified.

### Reported Technical Lead recovery rounds

| Measure | Earlier broad recovery (R1) | Focused recovery (R2) | Unchanged reuse (R3) |
| --- | ---: | ---: | ---: |
| New documents | 13 | 2 | 0 |
| New UTF-8 bytes | 37,771 | 3,609 | 0 |
| GitHub requests | 14 | 3 | 1 |

R2 was an **unassigned diagnostic** that recovered Lead bootstrap and contract, not a fully authorized assignment. Scope differed from R1. Reported zero new document reads in R3 does not mean zero model-context tokens.

### F07 partition / lazy retrieval — local technical test

A candidate offline Python reader accepts inline, file and same-name folder collection references for F07 working-memory records. It selects IMMEDIATE collections for recovery and defers ON_DEMAND collections. Reported local before/after payload measurements:

| Retrieval mode | UTF-8 document bytes | File reads |
| --- | ---: | ---: |
| Original root, unpartitioned | 3,953 | 1 |
| Partitioned root + immediate collection | 3,154 | 2 |
| Partitioned, all collections | 4,117 | 5, plus one listing |

The initial selective read uses approximately **20% fewer document bytes** in this specific case. Full expansion is *more expensive* than the original. These are not network requests or LLM token measurements. The initial local implementation reported 18 tests passed across its complete candidate test suite, including seven focused partition-recovery tests. Full replacement-worker recovery remains pending.

## Delegation and role-separated delivery — limited pilot

One bounded Architect → Lead → Coder workflow produced assignment/report/checkpoint artifacts, offline scope-subset validation, Coder negative tests and Lead integration evidence. A published Lead report records **11 passed tests, 0 failed**; an Architect rerun also reported 11/11. The candidate tests evaluate offline delegation records; they do not constitute runtime authentication or enforced tool permissions.

A separate Lead assignment received an independent review with a **PASS verdict for its defined bounded review criteria**, while retaining open findings O02/O07/O08, unverified technical identity/runtime enforcement and no P7/P8 acceptance. Another final delegated workflow has technical evidence but its independent Reviewer completion was still pending at the source snapshot.

**Observed limitation:** Architect, Lead and Coder sessions terminated prematurely without verified blockers, requiring Owner intervention. This is a recorded continuity failure, not evidence of reliable unattended operation.

## Application platform

The private system overview documents a Facebook/Telegram → Cloudflare → Supabase → Dify → Supabase → Cloudflare message path. An earlier implementation-status snapshot reports completed message responses and tenant-aware state. Receiver-authentication remediation for the Supabase outbound service v8 was documented and user-tested: missing and invalid keys yielded HTTP 401, and an authorized delivery path completed. This evidence is narrowly scoped; it does not establish complete tenant isolation, production certification or full RAG/business-tool readiness.

## Assessment

**Supported strengths:** coherent architecture separation; durable Git evidence model; explicit lifecycle/navigation/execution layers; transparent failure reporting; measurable document retrieval; real test-oriented iteration.

**Unresolved:** controlled comparisons of actual model token and latency costs; all thirteen recursive recovery scenarios; replacement worker independence; uninterrupted multi-agent continuation; form/schema consistency; runtime identity/authorization; complete migration/independent acceptance; final Owner adoption.

## What evidence this portfolio can actually prove

- Readers may inspect original design semantics and selected offline Python tests included under `evidence/`.
- A reader can reproduce the published recovery tests using generated local fixtures and the declared dependencies, without private repository access. The adapted delegation demonstration is also runnable. See [public test instructions](evidence/README.md). Broader historical private suites cannot be reproduced from this snapshot alone.
- Private-source execution outcomes remain **reported and source-referenced**, not independently auditable from this portfolio alone.
- No claim of certified security, general autonomous AI execution, or measured inference-cost savings is made.
