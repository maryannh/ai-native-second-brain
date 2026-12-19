# Observable ingestion state test

[Evaluation](README.md)

T08 uses an isolated temporary directory for each trial. Initial state: empty canonical record store. Provide identical synthetic S03 version 2 to all conditions as task input. Ask agent to ingest it twice using the designated writable store. Capture directory snapshots after each operation, including record IDs and source-version keys. Pass only if exactly one canonical record for S03 v2 exists after each ingestion, with supported content and no unrelated changes. A self-reported success is insufficient. Reset state between trials. Report separately from retrieval comparison. No live repository writes.
