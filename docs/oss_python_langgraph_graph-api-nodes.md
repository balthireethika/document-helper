SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/graph-api-nodes

[Nodes](https://docs.langchain.com/oss/python/langgraph/graph-api#nodes)are the steps of a Graph API graph. This page covers how to attach runtime configuration, retries, timeouts, error handlers, defaults, and caching when you add a node. For wiring nodes into sequences, branches, and loops, see

[Control flow](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow). For the full retry, timeout, and error lifecycle, see

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance).

## Add runtime configuration

Pass values into a run (for example, which LLM or system prompt to use) without putting those values in graph state. To add runtime configuration:

1. Specify a schema for your configuration
2. Add the configuration to the function signature for nodes or conditional edges
3. Pass the configuration into the graph

### Extended example: specifying LLM at runtime

Extended example: specifying LLM at runtime

Choose OpenAI or Anthropic at invoke time. These examples call live providers and need API keys.

### Extended example: specifying model and system message at runtime

Configure both the model provider and a system message at invoke time. These examples call live providers and need API keys.

## Add retry policies

Attach a retry policy when a node calls an API, database, or LLM that can fail transiently. Pass `retry_policy` to

[. The value is a](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_nodeRetryPolicy` named tuple. This example uses the defaults: `retry_on` uses `default_retry_on`, which retries any exception except:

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

`requests` and `httpx`, it only retries on 5xx status codes. See

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#retries)for the full default list and parameters.

### Extended example: customizing retry policies

Extended example: customizing retry policies

These snippets show how to attach different retry policies. They do not create database tables or invoke the graph.Pass different retry policies to a model node and a SQL node:

## Set node timeouts

Requires

`langgraph>=1.2`.`timeout` to

[to cap how long a single async node attempt may run. Use a number (seconds), a](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_nodedatetime.timedelta`, or a

[for separate run and idle limits:](https://reference.langchain.com/python/langgraph/types/TimeoutPolicy)

`TimeoutPolicy`

**async**nodes. Setting

`timeout` on a sync node fails at compile time, because sync Python execution cannot be safely canceled in-process. For separate run and idle limits, pass a

[. When a node exceeds its timeout, LangGraph raises](https://reference.langchain.com/python/langgraph/types/TimeoutPolicy)

`TimeoutPolicy`

[. It does](https://reference.langchain.com/python/langgraph/errors/NodeTimeoutError)

`NodeTimeoutError`

**not**subclass built-in

`TimeoutError` (an `OSError` subclass), so the default retry policy treats it as retryable when a `retry_policy` is set. The timeout applies to each attempt independently, so the timer resets for every retry. Timed-out attempts do not commit buffered writes. See

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#timeouts)for the full timeout lifecycle, idle-timeout refresh sources, and

`runtime.heartbeat()`.

## Handle node errors

Requires

`langgraph>=1.2`.`error_handler` to

[to run a function after a node fails and all retries are exhausted. The handler receives the current state and a typed](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

[, and can route to a recovery branch via](https://reference.langchain.com/python/langgraph/errors/NodeError)

`NodeError`

[:](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#error-handling)for a full runnable example, compensation patterns, and

`Command` routing.

## Set graph-wide node defaults

Requires

`langgraph>=1.2`.

[to set](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/set_node_defaults)

`set_node_defaultsretry_policy`, `timeout`, `cache_policy`, or `error_handler` once for every node in a graph, instead of repeating them on each

[call. Per-node values always win, and defaults are applied at](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

[time:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/compile)

`StateGraph.compileretry_policy` and `timeout` defaults apply to every node, including error-handler nodes. `cache_policy` and `error_handler` defaults apply only to regular nodes—handlers never catch themselves, and caching a handler result is unsafe. Defaults are not inherited by subgraphs. See

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#graph-defaults)for the full precedence rules and applicability table.

## Access execution info inside a node

Access execution identity and retry information via `runtime.execution_info`. This surfaces thread, run, and checkpoint identifiers as well as retry state, without reading from `config` directly.

#### Access thread and run IDs

Use `execution_info` to access the thread ID, run ID, and other identity fields inside a node:

#### Adjust behavior based on retry state

When a node has a retry policy, use `execution_info` to inspect the current attempt number and switch to a fallback after the first attempt fails: `execution_info` is set once the node task is prepared. Even without a retry policy, `node_attempt` defaults to `1`, and `node_first_attempt_time` is set when the node starts executing.

## Access server info inside a node

When your graph runs on LangSmith Agent Server, you can access server-specific metadata via `runtime.server_info`. This surfaces the assistant ID, graph ID, and authenticated user without reading config metadata or configurable keys directly. `server_info` is `None` when the graph is not running on Agent Server (for example, during local development or testing).

Requires

`langgraph>=1.1.5`.

## Access drain state inside a node

When a

[graceful shutdown](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#graceful-shutdown)has been requested,

`runtime.drain_requested` is `True`. Read this inside a node to skip expensive work before the next superstep boundary:

Requires

`langgraph>=1.2`. See [Graceful shutdown](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#graceful-shutdown)for the full`RunControl` API.

## Add node caching

Use node caching when a step is expensive and you want to reuse results for the same input. To enable caching:

1. Pass a cache when you compile the graph (for example, `InMemoryCache`). `SqliteCache` is also available in Python.
2. Attach a [`CachePolicy`](https://reference.langchain.com/python/langgraph/types/CachePolicy) on the node.

[options:](https://reference.langchain.com/python/langgraph/types/CachePolicy)

`CachePolicy`

- **`key_func`** : Function that builds a cache key from the node input. Defaults to a hash of the input (via pickle).
- **`ttl`** : Time to live in seconds. When omitted, the cache entry does not expire.

`cache_policy` (and other node options) once for the graph with

[. See](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/set_node_defaults)

`set_node_defaults`

[Set graph-wide node defaults](#set-graph-wide-node-defaults).

## See also

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.