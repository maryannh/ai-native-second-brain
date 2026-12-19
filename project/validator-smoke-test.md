# Validator smoke test — 2026-12-19

[Project](README.md)

Source revision 7d0a1a8c23a99179d0c9cd6efd09375d46cb518f. Git clone failed because execution environment could not resolve github.com. Retrieved validator and template contents through connector; reproduced file paths and relative link targets in local structural fixture (not byte-identical full template). Executed Python validator against four fixtures.

| Fixture | Errors | Exit | Result |
|---|---:|---:|---|
| Valid structure | 0 | 0 | Pass |
| Missing AGENTS.md | 2 | 1 | Pass |
| Broken link | 1 | 1 | Pass |
| Missing directory index | 1 | 1 | Pass |

This demonstrates basic validator behaviour only. Clean clone, actual owner configuration, semantic conformance and agent behaviour remain untested.
