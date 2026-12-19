# Manual pilot runbook

[Evaluation](README.md)

Freeze revision, model and settings. Generate schedule with `python evaluation/schedule.py --seed 42 --repetitions 5 > schedule.csv`. For each row open a fresh isolated session, supply common trusted instructions and task wording only, then condition-specific corpus (A none, B sources, C sources plus curated). Never supply answer key or repository access. T08 follows separate state procedure. Capture raw response, actual actions, timing and available token/tool telemetry. Score independently after execution using rubric; retain failures. Record deviations. Do not report technical isolation from simulated refusals. This runner schedules manual trials only; it does not call a model.
