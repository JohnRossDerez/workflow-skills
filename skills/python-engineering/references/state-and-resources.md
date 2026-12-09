# State, resources, and persisted outcomes

Read this for collection-building examples or changes affecting checkpoint recovery, owned clients/models, lifecycle, or artifact publication.

## Make the lifecycle visible

Identify the source of truth and the states the consumer can actually encounter. Distinguish fresh, partially completed, completed, invalid, and unavailable state only where those distinctions change behavior. Represent mutually exclusive outcomes explicitly instead of allowing a pile of optional fields to encode contradictory states.

Trace acquisition, restoration, use, export/publication, and cleanup at the composition boundary. Keep the resource that owns mutable state identifiable. A step counter or completion marker is not a substitute for loading the state it describes.

Use a context manager or explicit `try/finally` when the API supports it. Release owned resources on normal and exceptional paths without discarding the original failure. Caller-owned resources should follow the ownership contract rather than being closed unexpectedly.

## Build collections without copying accumulated state

When constructing an ID lookup, repeated copies of a growing dictionary do unnecessary work and obscure local ownership:

```python
# Copies every accumulated entry on each iteration.
by_id = {}
for customer in customers:
    by_id = {**by_id, customer.id: customer}

# Builds a fresh dictionary; duplicate IDs still keep the last customer.
by_id = {customer.id: customer for customer in customers}
```

Both forms retain references to the same customer objects. For multi-step construction, assign into a fresh local dictionary in an ordinary loop. Keep copies when earlier snapshots must remain independent; neither form makes mutable customer objects independent. The growing-accumulator decision adapts [anti-slop's accumulator-copy rule](https://github.com/dmmulroy/anti-slop#no-reduce-accumulator-copy).

## Define recovery and publication semantics

Settle which checkpoint/result is authoritative, what happens when it is absent, and whether success means computation finished or a consumer-visible artifact was published. Follow existing library semantics unless the task authorizes a change.

Specify reuse identity where expensive effects are involved. A record identifier may be insufficient if the prompt, model, preprocessing, or configuration changes the meaning of a result. Do not invent an identity scheme or silently invalidate historical artifacts without a contract.

When consumers require complete artifacts, write to an appropriate temporary destination and publish using the storage system's supported atomic operation or explicit completion protocol. Filesystem replacement is not a universal transaction across files or remote stores. Verify failure behavior at the relevant boundary and preserve an earlier valid result when the contract requires it.

### Checkpoint export example

If a public signature could put resource ownership on either side of the call, sketch both contracts. Walk one successful call and one failure after acquisition through each. Compare the state and cleanup responsibilities the caller must track.

In [run_export](../assets/checkpoint-export/workflow.py), compare `run_export(checkpoint, output, target_step, acquire)` with an API that accepts a caller-owned, already-restored model. The first keeps restoration and closure inside the operation. The second makes the caller responsible for both. Check what each would publish from a completed checkpoint and who would close the model after a failed replacement. The example's docstring also assigns serialization of writers to the caller.

Run `python -m unittest -v test_workflow.py` from the example directory. The tests read the written state, simulate a failed file replacement, and check that cleanup preserves the last valid output. The broken variant shows how a successful export can still contain the wrong weights.

## Keep verification connected

Exercise the path from selected state through the actual orchestrator to the consumed artifact. Observe state values or artifact identity, not merely a skipped method call. Check release after failures that can occur after acquisition.

Use realistic boundary substitutes for bounded CPU checks, and separately identify real-runtime behavior still needing a canary. The goal is a few strong observations of the risky transitions, not a test for every method.
