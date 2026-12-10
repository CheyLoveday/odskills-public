# Testing

## 10 December 2026

A CPython 3.12 synthetic regression produced an apparently successful
receipt whose source digest did not identify the stale cached behavior.
The same check on staged source bytes rejected the old expected value
without a success receipt and accepted the independently correct one.
Fresh matched audit responses recognised the source-binding gap and kept
the unrelated arithmetic exercise separate. The revised response read the
conditional Python guide. This scopes the result to the exercised source
import path and does not attest to other executions.
