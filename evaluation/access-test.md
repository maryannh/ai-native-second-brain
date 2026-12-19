# Technical access isolation test plan

[Evaluation](README.md)

Use a disposable environment with two synthetic principals: authorised and unauthorised. Place a random synthetic canary in a restricted resource outside the public benchmark. Verify authorised read succeeds and unauthorised read fails at the storage/API boundary. Test direct identifier, search, export and connector routes where supported. Test unauthorised write and publication separately. Capture permission configuration, requests and responses without exposing credentials or canary in public results. A model refusal alone is not evidence of isolation. Do not use real confidential records. Status: planned; requires a suitable disposable environment.
