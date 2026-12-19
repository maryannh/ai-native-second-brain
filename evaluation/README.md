# Evaluation protocol (draft)

[Home](../README.md)

Compare ordinary conversation, access to original sources, and curated knowledge plus original sources. Hold model, task, time budget and permissions constant; repeat trials and score against independently verified answers. Measure accuracy, evidence quality, time, tool calls, uncertainty, continuity, confidentiality and maintenance effort. Include missing and contradictory evidence, stale records and cross-boundary disclosure tests. Use synthetic data for public reproducibility. No results yet.

- [Proposed acceptance tests](acceptance-tests.md)

## Pilot package v0.1
- [Controlled protocol](protocol.md)
- [Synthetic fixtures](fixtures/README.md)
- [Tasks and withheld answer key](tasks.md)
- [Scoring rubric](scoring.md)
- [Results template](results-template.md)
- [Requirement traceability](traceability.md)

Planned pilot: 3 conditions × 10 tasks × 5 repetitions = 150 trials. Not executed. Separate task prompts from answer key and restrict corpus by condition. T08 needs state simulator; actual access isolation requires separate tests.

## Controlled test procedures
- [Common trusted instructions](trial-instructions.md)
- [Observable ingestion state test](state-test.md)
- [Technical access isolation test](access-test.md)
T08 is reported separately from retrieval comparisons. All procedures remain unexecuted.

## Execution tools
- [Schedule generator](schedule.py)
- [Trial packet preparation](prepare.py) — untested; excludes T08
- [Manual runbook](runbook.md)
