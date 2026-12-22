SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/fault-tolerance

- [**Retries**](#retries): automatically re-run failed attempts based on exception type and backoff settings
- [**Timeouts**](#timeouts): cap how long a single attempt may run
- [**Error handling**](#error-handling): run a recovery function after all retries are exhausted

[to configure these mechanisms once for all nodes instead of repeating them on every](#graph-defaults)

`set_node_defaultsadd_node` call. These compose in a fixed order: when a node attempt raises any exception (including

[from a timeout), the retry policy decides whether to retry. Only after retries are exhausted does the error handler run. For stopping a run cleanly at a superstep boundary and resuming later, see](https://reference.langchain.com/python/langgraph/errors/NodeTimeoutError)

`NodeTimeoutError`

[Graceful shutdown](#graceful-shutdown).

Per-node timeouts and node-level error handlers require

`langgraph>=1.2`.

## Retries

A retry policy automatically re-runs a failed node attempt based on exception type and backoff settings. Pass `retry_policy=` to

[:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

### Default behavior

By default, `retry_on` uses `default_retry_on`, which retries on

**any**exception except the following (and their subclasses):

- `ValueError`
- `TypeError`
- `ArithmeticError`
- `ImportError`
- `LookupError`
- `NameError`
- `SyntaxError`
- `RuntimeError`
- `ReferenceError`
- `StopIteration`
- `StopAsyncIteration`
- `OSError`

`requests` and `httpx`, it only retries on 5xx status codes.

[is retryable by default.](https://reference.langchain.com/python/langgraph/errors/NodeTimeoutError)

`NodeTimeoutError`

### Parameters

### Custom retry logic

Pass a callable or exception type to `retry_on`. Import `default_retry_on` to extend the default behavior:

### Inspect retry state

Use execution info inside a node to inspect the current attempt number. This is useful for switching to a fallback when the primary call keeps failing: `execution_info` exposes the following fields: `execution_info` is available even without a retry policy—`node_attempt` defaults to `1`.

## Retry boundaries and idempotency

A

[retry](#retries)re-runs the entire node function from the start. That gives

**at-least-once**semantics for node execution: when a policy matches, LangGraph invokes the node again. It does not make external side effects happen exactly once.

[Checkpoints](https://docs.langchain.com/oss/python/langgraph/checkpointers)are written at

[super-step](https://docs.langchain.com/oss/python/langgraph/graph-api#graphs)boundaries, not mid-function. Graph writes from a failed attempt are discarded. Side effects during the node (payments, emails, external writes) are outside that boundary. Application code must make those effects idempotent. The same re-execution model applies after an

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)or a crash resume. See

[Re-execution and idempotency](https://docs.langchain.com/oss/python/langgraph/graph-api#re-execution-and-idempotency). To checkpoint work inside a node so resume can skip completed units, wrap each unit in a

[task](https://docs.langchain.com/oss/python/langgraph/graph-api#using-tasks-in-nodes).

### Protect side effects with an idempotency key

Send a stable idempotency key with the side effect so the provider can deduplicate retries. The key must already be durable

**before**the side effect runs. Do not generate it inside the same node and rely on the return value:

`K1` was never checkpointed. A retry starts from the last committed state and generates a different key.

**Derive the key from state that is already durable**, or persist it in a separate step that completes before the side effect:

[sync durability](https://docs.langchain.com/oss/python/langgraph/checkpointers#durability-modes)for that pattern.

1. **The key is reproducible from durable state.** A retry or a resume in a fresh process reconstructs the same key.
2. **The external service honors the key.** Check the provider’s documentation before relying on it.

### Treat a missing acknowledgement as unknown

If the provider commits and the acknowledgement is lost, the graph has no local record even though the side effect may have happened. A later attempt with the same key avoids blind duplication when the provider deduplicates, but the outcome is still unknown. Treat missing local state as unknown, not as proof the effect did not happen. Query the provider for the operation’s status before compensating or continuing. For side effects that cannot be made idempotent at the API level, move them out of retryable nodes. For example, run them from an

[error handler](#error-handling)after retries are exhausted, or from a separate worker that deduplicates by task ID.

## Timeouts

Requires

`langgraph>=1.2`.`timeout=` parameter on

[caps how long a single node attempt may run. Pass a number (seconds), a](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_nodetimedelta`, or a

[for separate run and idle limits:](https://reference.langchain.com/python/langgraph/types/TimeoutPolicy)

`TimeoutPolicy`

### Run timeout

`run_timeout` is a hard wall-clock cap on a single attempt. It is never refreshed, regardless of node activity:

[, clears any writes from the failed attempt, and lets the retry policy decide whether to retry.](https://reference.langchain.com/python/langgraph/errors/NodeTimeoutError)

`NodeTimeoutError`

### Idle timeout

`idle_timeout` is a progress-resetting cap. It fires only when the node stops making observable progress for the specified duration—unlike `run_timeout`, the clock resets whenever the node produces a progress signal: `run_timeout` and `idle_timeout` together. Whichever fires first cancels the attempt.

#### Progress signals

Under the default `refresh_on="auto"`, the idle clock resets on any of the following:

- State writes via `CONFIG_KEY_SEND`
- Stream output (yielded async stream chunks)
- Child-task scheduling
- Runtime stream-writer calls
- Any LangChain callback event from the node or its descendants (LLM tokens, tool calls, chain start/end, etc.)

#### Heartbeat mode

Set `refresh_on="heartbeat"` to narrow the refresh source to explicit `runtime.heartbeat()` calls only. This is useful when you want a strict idle definition that isn’t reset by chatty subordinates:

#### Manual heartbeats

For long-running work that doesn’t naturally emit progress signals, call `runtime.heartbeat()` to manually reset the idle clock: `runtime.heartbeat()` is a no-op outside an idle-timed attempt, so you can call it unconditionally.

### NodeTimeoutError

When a timeout fires, LangGraph raises

[with structured context about which limit was hit:](https://reference.langchain.com/python/langgraph/errors/NodeTimeoutError)

`NodeTimeoutErrorNodeTimeoutError` is retryable by default. Combining `timeout` with a retry policy works out of the box—the timeout clock resets on each new attempt, and writes from a timed-out attempt are cleared before the next retry:

### Dynamic timeouts with Send

When using

[to dispatch nodes dynamically (for example, in map-reduce patterns), you can pass a timeout directly on the](https://reference.langchain.com/python/langgraph/types/Send)

`SendSend` to override the target node’s static timeout for that specific push: `Send`, the target node’s timeout (set at

[time) applies. This lets you set a default timeout on the node and tighten it for individual calls.](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

## Error handling

Requires

`langgraph>=1.2`.

[. This is useful for compensation flows (Saga patterns) where you want to recover gracefully rather than abort the entire graph. Pass](https://reference.langchain.com/python/langgraph/types/Command)

`Commanderror_handler=` to

[:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

### NodeError

Error handlers receive failure context through a typed `error: NodeError` parameter, injected by type annotation (the same pattern as `runtime: Runtime`):

[is a frozen dataclass with two fields:](https://reference.langchain.com/python/langgraph/errors/NodeError)

`NodeErrorerror: NodeError` parameter is opt-in. Handlers that don’t need failure context can use simpler signatures like `(state)` or `(state, runtime)`.

### Route with Command

Error handlers can return a

[to update state and route to a specific node, enabling Saga / compensation patterns:](https://reference.langchain.com/python/langgraph/types/Command)

`Commandcharge_payment` retries on `ConnectionError` up to 3 times. If retries are exhausted (or the error isn’t a `ConnectionError`), the handler compensates by updating state and routing to `finalize` instead of aborting the graph.

### Resume-safe failures

Failure provenance is checkpointed. If the graph is interrupted or the process crashes after a node fails but before the handler completes, the handler sees the same

`NodeError` context when the graph resumes from its checkpoint.

### Behavior with `interrupt()`

### Subgraph failures

If a node wraps a subgraph and the subgraph raises an unhandled exception, that exception surfaces to the parent node. If the parent node has an error handler, the handler fires with the subgraph’s exception in `error.error`.

## Recovery strategies

Retries and error handlers cover automatic re-attempts and compensation after exhaustion. Two other common patterns live in your node logic:

### LLM-recoverable errors

When a tool call or parse fails in a way the model can correct, catch that error in the node, write it into state, and route back to the agent so the LLM can adjust: `error_handler`. The node handles a known failure mode and keeps the run alive.

### Unexpected errors

Do not catch failures you cannot handle. Without a matching retry policy or error handler, the exception bubbles up and fails the run so you can fix the bug:

## Graph defaults

Requires

`langgraph>=1.2`.`retry_policy=`, `error_handler=`, `timeout=`, or `cache_policy=` on every `add_node` call, use

[to configure graph-wide defaults in one place:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/set_node_defaults)

`set_node_defaultsstep_a` and `step_b` now share the same retry policy, error handler, and timeout without any duplication.

### Precedence

Per-node values passed directly to `add_node()` always override the defaults set by `set_node_defaults()`. Defaults are resolved at `compile()` time, so you can call `set_node_defaults()` before or after `add_node()` in any order:

### Default error handler

The `error_handler` default is particularly valuable when every graph run maps to an external process (for example a background job row) and any unhandled node failure should mark that process as failed, without repeating `error_handler=` on every `add_node`. Per-node handlers still take precedence when a step needs its own logic: `fetch_data` fails after retries, `mark_process_failed` runs. If `charge_payment` fails after retries, `refund_payment` runs instead because the per-node handler overrides the default. The handler accepts the same `(state, error: NodeError)` signature described in

[Error handling](#error-handling). It also accepts

`RunnableConfig` as an optional third argument if you need access to config values such as `thread_id`:

### Applicability matrix

Not all defaults apply to all node types. Error-handler nodes (those registered via `add_node(error_handler=...)`) are excluded from certain defaults to prevent unsafe behavior:

### Scope

Defaults set on a parent graph are

**not**inherited by subgraphs. Each graph maintains its own defaults.

## Graceful shutdown

Cooperative shutdown lets you stop an in-flight graph run after the current superstep completes and save a resumable checkpoint. This is useful for handling SIGTERM signals or any external supervisor that needs to reclaim resources without losing work.

Requires

`langgraph>=1.2`.

[and pass it as](https://reference.langchain.com/python/langgraph/runtime/RunControl)

`RunControlcontrol=` to `invoke` or `stream`. Call `request_drain()` from any thread to signal that the run should stop:

### Semantics

Drain is cooperative and operates between supersteps, never preempting work that is already running:

### Resume after drain

Resume a drained run with `invoke(None, config)` using the same `thread_id`:

### Read drain state inside a node

Access drain state through the `runtime` parameter to adjust node behavior before the superstep boundary is reached:

### SIGTERM hook pattern

The recommended pattern for handling process shutdown: `request_drain()` does not cancel running asyncio tasks or kill threads. For a hard upper bound, pair drain with a graceful timeout and task cancellation.

## Limitations

- **Timeouts are async-only**: sync nodes with a `timeout` are rejected at compile time.
- **One handler per node**: each node can have at most one `error_handler`.
- **Handler failures bubble up**: if the error handler itself raises, that exception propagates as if the node had no handler.
- **`set_node_defaults` is not inherited by subgraphs**: each graph manages its own defaults independently.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.