# Knowledge lifecycle v0.1

[Methodology](README.md)

| Stage | Operation | Exit condition |
|---|---|---|
| Discover | Enumerate in-scope sources and access limitations | Scope and coverage recorded |
| Verify | Check source identity, version, authority and claim support | Evidence state recorded |
| Structure | Create or revise canonical record | Required metadata and uncertainty present |
| Connect | Update indexes and related records | Record discoverable and links checked |
| Apply | Retrieve task-relevant context and verify volatile claims | Output cites evidence and respects permissions |
| Maintain | Review stale records, conflicts, gaps and access | Changes logged and unresolved work visible |

Ingestion is idempotent: repeated processing of the same source version should not create duplicate records. Track reviewed, partial, located, restricted, inaccessible and deferred sources separately. Never claim exhaustive coverage without enumerating the source population.

For corrections, preserve appropriate revision history, mark superseded records and update canonical links. For sensitive data removal, follow retention and deletion obligations; ordinary Git deletion does not remove historical copies.

## Cadence
Review frequency depends on volatility, consequence and ownership. Use event-driven updates for decisions and policy changes, periodic checks for stable reference material, and live queries for operational state. Assign a responsible role and record review triggers.

## Handover
A new agent or human should be able to locate scope, instructions, sources, open gaps, current decisions and the next authorised action without relying on a previous conversation. Test this explicitly.
