# Preflight correction record

The first six live preflight calls on 2026-08-14 all returned HTTP 200, but runner version 1.0.0 correctly rejected them because structural inspection did not complete. The exact undecoded response bodies were preserved. OpenAI had applied `Content-Encoding: gzip`; version 1.0.0 attempted to parse those compressed wire bytes directly as UTF-8 JSON.

No discovery or confirmatory schedule slot had been executed. Version 1.0.1 fixes the recorder before experimental execution by:

- retaining the exact undecoded HTTP wire body and its SHA-256;
- content-decoding a separate HTTP entity representation for UTF-8 and JSON inspection;
- recording Base64, hexadecimal bytes, byte counts, and SHA-256 for both representations;
- explicitly requesting `Accept-Encoding: identity` while still supporting and testing `gzip` and `deflate` decoding;
- independently reconstructing both representations during run verification; and
- adding a compressed-wire regression fixture.

The failed preflight records remain preserved in the evidence repository. The original `v0.1-pre-execution-frozen` tag is not rewritten. Version 1.0.1 is frozen and tagged separately before any scheduled experimental request.
