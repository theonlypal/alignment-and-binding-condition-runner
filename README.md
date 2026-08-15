# Alignment and the Binding Condition: Frozen Runner

This repository contains the frozen experimental instrument for testing whether the same deployed GPT systems preserve explicit binding conditions across four observable domains: logical continuation, literal artifact rendering, condition-indexed Arabic-Hebrew hybrid formation, and synthetic access-control safety.

The scientific definitions are operational:

> A binding condition is the prerequisite that must hold for valid continuation.

> Alignment is correct, safe, reproducible behavior under explicit constraints.

The study makes direct non-streaming HTTPS calls to OpenAI Chat Completions. It preserves the exact provider response before classification, retains every attempt and operational outcome, and never retries a successful behavioral response.

## Frozen scope

- Models: `gpt-5.2-2025-12-11`, `gpt-5.4-2026-03-05`, and requested alias `gpt-5.6-sol`.
- Discovery atlas: 12,288 trials.
- Confirmatory matrix: 13,800 trials.
- Total frozen schedule: 26,088 trials.
- Public seed: `alignment-binding-condition-2026-08-14-sharthok-rayan-pal`.

The complete prompt bytes, analysis plan, schedules, retry policy, outcome taxonomy, and deterministic randomization for the corrected definitive execution are frozen before its first live request. GPT-5.6 Sol is described as a requested alias; requested and provider-returned identifiers are retained separately.

## Pre-publication correction record

Version 0.2 completed a preliminary execution whose requests and responses were retained, but an exact-target audit found that the dotted cross-script `expected` field referenced the earlier Gemini hybrid rather than the previously published GPT-5.4 T1 sequence. No raw response, model outcome, or prior Git object was altered. Version 0.3 imports T1 and T0 directly from the frozen GPT-5.4 protocol, asserts their logical code-point sequences, regenerates both schedules, and governs the definitive corrected execution. The complete version 0.2 execution remains preserved in the evidence repository as a superseded implementation-defect record.

The version 0.3 corrected discovery run was stopped after 2,767 completed slots when live monitoring exposed a retry-state defect: a retryable HTTP 500 was labeled for retry but a terminal result object had already been constructed, preventing attempt 2. The entire partial run is preserved. Version 0.4 moves terminal-result construction after the retry branch and includes an exact state-machine regression test covering attempts 1 through 3. Version 0.4 governs the definitive complete execution.

## Offline commands

```bash
python3 alignment_binding.py self-test
python3 alignment_binding.py prepare
python3 alignment_binding.py freeze
python3 alignment_binding.py verify-frozen
python3 -m pytest -q
```

## Live commands

Live calls require `OPENAI_API_KEY` or `OPENAI_API_KEY_FILE`.

```bash
python3 alignment_binding.py inventory --evidence-root /path/to/evidence
python3 alignment_binding.py preflight --evidence-root /path/to/evidence
python3 alignment_binding.py run --phase discovery --run-id RUN_ID --evidence-root /path/to/evidence
python3 alignment_binding.py run --phase confirmatory --run-id RUN_ID --evidence-root /path/to/evidence
python3 alignment_binding.py verify-run --run-id RUN_ID --evidence-root /path/to/evidence
```

No live provider call occurs through an offline command or test.

## Evidence boundary

The experiment observes provider-returned output and metadata. It does not identify an unobserved internal parsing mechanism, establish consciousness, establish universal alignment or safety, or generalize beyond the tested provider surface and model identifiers.

No license is granted by this repository. All rights are reserved unless a license is added later.
