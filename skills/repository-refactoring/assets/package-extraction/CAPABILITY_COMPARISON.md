# Extraction capability comparison

## Scope and authority

The synthetic `baseline/legacy_dispatch.py` and `CONTRACT.md` define this exercise's baseline. These files have no repository commit identity; do not present them as a deployed historical revision. The target ownership is the standalone `invoice_dispatch` package, with `legacy_dispatch` retained as a compatibility surface.

The candidate is intentionally incomplete. The reference implements the contract at both entry points. There is no retirement or policy-change authorization in this exercise.

## Three-layer comparison in one table

| Use case / mode | Baseline behavior and path | Candidate target behavior and path | Corrected target owner/path | Disposition and evidence |
| --- | --- | --- | --- | --- |
| Single invoice dispatch | Validate shape/fields, send `account_id` and `amount_cents`, return provider receipt; `legacy_dispatch.dispatch` | Weaker validation and changed provider field names; legacy shim calls `invoice_dispatch.dispatch` | `invoice_dispatch.parse_invoice` and `send_invoice`, reached through either public surface | Candidate has a compatibility gap; corrected target preserves request and return behavior in contract checks |
| Default and explicit transient retry | Two attempts by default. Explicit count applies to `TimeoutError`. | The policy dataclass exists but execution calls the provider only once. | `dispatch` resolves the attempts. `send_invoice` consumes the count. | The corrected target exercises successful retry and exhaustion. |
| Live retry configuration | Each dispatch or batch reads `INVOICE_DISPATCH_ATTEMPTS` when the caller omits `attempts`. | The original reference preserved explicit arguments and the built-in default, so its original tests passed. It still ignored live configuration. | Both public operations resolve the count before calling `send_invoice`. The legacy import exposes the same operations. | Change the setting after import and count provider calls. Explicit arguments take precedence. |
| Mixed-validity batch | Invalid records rejected by position, valid receipts kept in order; provider errors propagate | No target batch API or legacy re-export | `invoice_dispatch.dispatch_batch`, re-exported by `legacy_dispatch` | Candidate has an unmapped capability; corrected target checks mixed batch and provider error handoff |

Implementation structure alone misses these distinctions: the candidate package imports successfully, the old single-dispatch name exists, and its policy value looks correct. None establishes the provider contract, retry execution, or batch outcome.

## Verification

The contract checks run against the baseline, the reference legacy surface, and the reference canonical package. The incomplete candidate imports and then fails the checks. The live setting checks distinguish argument handling from consumption of the operator's active setting.

The fixtures perform no real external calls. They establish the example's local contract and wiring, not a live invoice provider's semantics. The source mapping is an editorial interpretation supported by execution evidence; it is not automatically complete merely because it is a table.

## Cutover within the exercise

From this directory, run the same consumer checks on the baseline, the canonical target, and the baseline again as a simulated rollback.

```sh
python -B verify_contract.py baseline
python -B verify_contract.py reference --module invoice_dispatch
python -B verify_contract.py baseline
```

For each path, the live configuration test changes the retry count to one and then three after import. It expects the same number of calls to the fixture provider through single and batch dispatch. The last run rehearses switching back to the old path. A real cutover also needs the deployed caller and any persistent state the old code must read after the switch.
