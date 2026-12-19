# Architecture v0.1

[Methodology](README.md)

## Purpose and boundaries
Provide persistent operational context across sessions, tools and agents. A knowledge repository is not inherently a system of record, task manager, document archive or autonomous decision-maker. The owner defines its scope and authoritative systems.

## Five layers
1. Source: original records, people and live systems. Identify owner, access and authority.
2. Evidence: source references, versions, dates, review status and unresolved contradictions.
3. Knowledge: concise canonical records, subject indexes and links.
4. Agent operations: trusted instructions, permitted actions, reusable procedures and escalation rules.
5. Application: task-specific retrieval, analysis, drafts and authorised actions.

Layers describe responsibilities, not mandatory folders or services. Markdown and Git are a reference implementation, not requirements.

## Navigation
Start at root index, consult scoped instructions, select relevant subject indexes, then retrieve records and verify sources where needed. Maintain local indexes for substantive directories; generated and infrastructure directories may be exempt. Avoid duplicate canonical records. Use stable identifiers where paths change frequently.

## Operational state
Store durable procedures and historical decisions in the knowledge layer. Retrieve live balances, bookings, task status and official records from their designated systems. Label snapshots with an as-of date. Never infer current state from an undated snapshot.

## Minimum deployment
One repository, root index, agent instructions, source register, gap register, subject records and revision history. Add search, graphs or connectors only when measured retrieval needs justify them.
