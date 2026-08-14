# Evidence Format

Each live run is stored under `runs/<run_id>/` in the evidence repository.

- `RUN_MANIFEST.json` binds the run to the frozen runner and schedule.
- `ENVIRONMENT.json` records the execution environment.
- `requests/` preserves redacted exact request bodies before network initiation.
- `attempts/` preserves the exact undecoded HTTP wire body as Base64 and hexadecimal. It separately preserves the content-decoded HTTP entity body as Base64 and hexadecimal, decoded UTF-8 and JSON when valid, response headers, provider metadata, timestamps, and exceptions. Both byte representations carry byte counts and SHA-256 hashes.
- `RESULTS.jsonl` contains one deterministic terminal result per completed slot.
- `EVENTS.jsonl` is an append-only SHA-256 event chain.
- `VERIFICATION.json` records independent replay results.

Credentials are never persisted. Classification occurs only after the exact wire body and its separately decoded entity representation have been written atomically.
