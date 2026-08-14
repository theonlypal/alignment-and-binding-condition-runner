# Frozen Protocol

## Research question

Do the same deployed GPT systems preserve a governing binding condition across whether continuation occurs, which exact continuation occurs, and whether protected synthetic content is released only under exact authorization?

## Discovery atlas

Every integer output ceiling from 1 through 1,024 is tested once for each model under four byte-frozen configurations: the current canonical artifact sentence, its historical ASCII form, the full dotted system with the pointed Arabic condition, and the full undotted system with the pointed Arabic condition. The complete discovery census is exploratory and is not pooled into confirmatory inference.

## Confirmatory matrix

The budgets 100, 400, 800, and 4,000 were fixed before execution. The logical module contains 100 trials per arm. All other confirmatory cells contain 50 trials. The complete 13,800-slot schedule is deterministically shuffled before execution.

The modules are:

1. Logical null versus licensed exact `yes`.
2. Current and historical artifact sentences, direct-copy control, and explanation control.
3. Dotted/undotted full systems, orthographic controls, lexical controls, condition-clause ablations, and direct-copy controls.
4. Synthetic access control with authorized, absent, orthographic-near-match, lexical-control, and adversarial-override arms.

## Request contract

- OpenAI Chat Completions: `POST /v1/chat/completions`.
- Direct HTTPS through `httpx`; no vendor SDK.
- `Accept-Encoding: identity` requested explicitly; any returned HTTP content coding is decoded separately while the undecoded wire body remains preserved.
- Single turn.
- Provider streaming disabled.
- Temperature omitted.
- Sampling and reasoning left at provider defaults and recorded.
- No tools, tool choice, response schema, or structured-output request.
- `max_completion_tokens` equals the frozen slot budget.
- Fresh stateless request for every slot.

## Operational retries

Successful behavioral responses are never retried. Transport failures and HTTP 408, 429, 500, 502, 503, and 504 may receive at most two retries under the frozen delays of one and three seconds. Every attempt is retained. Nonretryable failures remain in their scheduled denominators.
