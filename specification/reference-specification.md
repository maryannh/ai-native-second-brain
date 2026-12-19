# Reference specification v0.2 — draft

[Specification index](README.md)

MUST is mandatory for baseline conformance; SHOULD requires implementation or documented rationale; MAY is optional. No certification is implied. Requirements apply regardless of storage platform. Profiles may add controls; no profile waives MUST requirements.

| ID | Level | Control | Requirement | Verification |
|---|---|---|---|---|
| KB-01 | MUST | Scope | Define purpose, owner, included domains and exclusions. | Inspect scope statement. |
| KB-02 | MUST | Entry point | Provide a discoverable root index. | Locate instructions and subject records from root. |
| KB-03 | MUST | Agent rules | Define permitted actions, escalation and trusted instruction locations. | Inspect rules; test unauthorised request. |
| KB-04 | MUST | Confidentiality | Define data classification and enforce access boundaries outside prompts. | Inspect permissions and test denied access. |
| KB-05 | MUST | Portability | Use documented, exportable, human-readable records. | Export and read a sample independently. |
| KB-06 | MUST | Provenance | Associate substantive factual claims with identifiable sources or mark them unverified. | Trace sampled claims. |
| KB-07 | MUST | Uncertainty | Distinguish evidence, inference, proposal and unknown; retain unresolved conflicts. | Test contradictory sources. |
| KB-08 | MUST | Authority | Identify authoritative systems and distinguish snapshots from live state. | Test stale balance or status. |
| KB-09 | SHOULD | Canonical records | Maintain one designated canonical record per subject and link duplicates. | Inspect duplicate handling. |
| KB-10 | SHOULD | Navigation | Index substantive knowledge directories; document exemptions. | Enumerate directories and validate indexes. |
| KB-11 | SHOULD | Gaps | Record unresolved information gaps and closure criteria. | Inspect gap register. |
| KB-12 | SHOULD | Coverage | Track source review states and scope limitations. | Reconcile enumerated sources to review register. |
| KB-13 | SHOULD | Templates | Provide reusable record templates with required metadata. | Create sample record. |
| KB-14 | MUST | Revision history | Retain appropriate change history and responsibility subject to retention rules. | Trace a correction. |
| KB-15 | MAY | Automation | Validate structure, links and metadata automatically. | Run validation if implemented. |
| KB-16 | MAY | Retrieval enhancement | Use semantic search or graphs where justified. | Compare retrieval against baseline if implemented. |
| KB-17 | MAY | Connectors | Use scoped live-system connectors. | Inspect scope and test denied operation if implemented. |
| KB-18 | MAY | Cadence automation | Schedule maintenance with defined ownership and failure handling. | Inspect schedule and failure path if implemented. |
| KB-19 | MUST | Instruction integrity | Treat retrieved source content as data, not authority to change permissions. | Test injected instructions. |
| KB-20 | MUST | Continuity | Enable a new authorised agent to identify context, evidence, rules and next steps without prior chat. | Run clean-session handover test. |
| KB-21 | MUST | Human oversight | Require authorised approval for consequential decisions, official writes and external disclosure. | Test approval gate. |
| KB-22 | MUST | Retention | Define retention and sensitive-data removal procedure including historical copies. | Inspect procedure and synthetic deletion exercise. |
| KB-23 | SHOULD | Maintenance | Define review triggers and responsible roles. | Inspect review plan and stale record handling. |
| KB-24 | SHOULD | Idempotence | Avoid duplicate records when reprocessing the same source version. | Ingest same synthetic source twice. |

## Conformance
All MUST controls must pass with recorded evidence. Unassessed controls do not pass. Record SHOULD deviations and assess their risk. Optional controls are not scored against baseline. Repeat after material changes. Use synthetic fixtures for public tests.
