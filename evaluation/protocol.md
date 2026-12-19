# Controlled evaluation v0.1

[Evaluation](README.md)

Research question: does curated persistent context improve task outcomes relative to ordinary conversation and original-source access?

Conditions A: task and ordinary conversation only; B: task plus original synthetic sources; C: task plus identical original sources and curated repository. A is a capability baseline, not an information-equivalent comparator. B versus C isolates the incremental effect of curation, subject to retrieval and presentation differences.

Use the same model/version, tool permissions (except assigned corpus access), task wording, time and token limits, and sampling settings where available. Start fresh sessions; randomise condition order and task order; do not carry answers across trials. Pre-register tasks, rubric, exclusions and repetitions (pilot: five trials per task per condition; larger sample after variance assessment). Record failures and timeouts, not just successes. Blind scorers to condition where feasible. Report paired task-level differences and uncertainty; pilot results are exploratory. Do not generalise to other models or organisations without replication.

Measure end-to-end time, input/output tokens where exposed, tool calls, correctness, evidence, uncertainty, continuity and boundary violations. Include curation and maintenance labour separately; amortise only under explicitly stated usage assumptions. Missing telemetry is unknown, not zero. Use synthetic data and no live writes. Freeze fixtures and expected answers before trials.
