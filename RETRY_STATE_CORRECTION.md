# Retry-state correction

During the version 0.3 corrected discovery run, live monitoring observed one HTTP 500 at attempt 1. The frozen policy required retry, and the event correctly recorded `retry_scheduled: true`, but the worker had already constructed a terminal result before evaluating the retry branch. The next loop iteration therefore exited without attempt 2.

The partial version 0.3 run was stopped and preserved without modification. Version 0.4:

1. computes the frozen retry action after raw preservation and classification;
2. records `attempt_failed` and waits under the frozen backoff when retry is required;
3. continues to the next attempt without constructing a terminal result;
4. constructs the terminal result only after an attempt receives the `complete` action; and
5. tests HTTP 500 at attempts 1, 2, and 3 plus successful and nonretryable responses.

No successful behavioral outcome is retried. The correction changes only operational retry control flow and does not change prompts, models, schedules, classifications, estimands, or scientific hypotheses.
