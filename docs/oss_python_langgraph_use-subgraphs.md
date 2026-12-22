SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/use-subgraphs

[graph](https://docs.langchain.com/oss/python/langgraph/graph-api#graphs)that is used as a

[node](https://docs.langchain.com/oss/python/langgraph/graph-api#nodes)in another graph. Subgraphs are useful for:

- Building [multi-agent systems](https://docs.langchain.com/oss/python/langchain/multi-agent)
- Reusing a set of nodes in multiple graphs
- Distributing development: when you want different teams to work on different parts of the graph independently, you can define each part as a subgraph, and as long as the subgraph interface (the input and output schemas) is respected, the parent graph can be built without knowing any details of the subgraph

## Setup

## Define subgraph communication

When adding subgraphs, you need to define how the parent graph and the subgraph communicate:

### Call a subgraph inside a node

When the parent graph and subgraph have

**different state schemas**(no shared keys), invoke the subgraph inside a node function. This is common when you want to keep a private message history for each agent in a

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)system. The node function transforms the parent state to the subgraph state before invoking the subgraph, and transforms the results back to the parent state before returning.

### Full example: different state schemas

Full example: different state schemas

### Full example: different state schemas (two levels of subgraphs)

This is an example with two levels of subgraphs: parent -&gt; child -&gt; grandchild.

### Add a subgraph as a node

When the parent graph and subgraph

**share state keys**, you can pass a compiled subgraph directly to

`add_node`. No wrapper function is needed—the subgraph reads from and writes to the parent’s state channels automatically. For example, in

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)systems, the agents often communicate over a shared

[messages](https://docs.langchain.com/oss/python/langgraph/graph-api#why-use-messages)key.

![SQL agent graph](https://mintcdn.com/langchain-5e9cc07a/ybiAaBfoBvFquMDz/oss/images/subgraph.png?fit=max&auto=format&n=ybiAaBfoBvFquMDz&q=85&s=c280df5c968cd4237b0b5d03823d8946)

1. Define the subgraph workflow (`subgraph_builder` in the example below) and compile it
2. Pass compiled subgraph to the [`add_node`](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node) method when defining the parent graph workflow

## Subgraph persistence

When you use a subgraph, you need to decide what happens to its internal data between calls. Consider a customer support bot that delegates to specialist subagents: should the “billing expert” subagent remember the customer’s earlier questions, or start fresh each time it’s called? The `checkpointer` parameter on `.compile()` controls subgraph persistence:

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)systems where subagents handle independent requests. Use per-thread when a subagent needs multi-turn conversation memory (for example, a research assistant that builds context over several exchanges).

The parent graph must be compiled with a checkpointer for subgraph persistence features (interrupts, state inspection, per-thread memory) to work. See

[persistence](https://docs.langchain.com/oss/python/langgraph/persistence).

The examples below use LangChain’s

[, which is a common way to build agents.](https://reference.langchain.com/python/langchain/agents/factory/create_agent)`create_agentcreate_agent` produces a [LangGraph graph](https://docs.langchain.com/oss/python/langgraph/graph-api)under the hood, so all subgraph persistence concepts apply directly. If you’re building with raw LangGraph`StateGraph`, the same patterns and configuration options apply—see the [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)for details.

### Stateful

Stateful subgraphs inherit the parent graph’s checkpointer, which enables

[interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts),

[persistence](https://docs.langchain.com/oss/python/langgraph/persistence), and state inspection. The two stateful modes differ in how long state is retained.

#### Per-invocation (default)

Use per-invocation persistence when each call to the subgraph is independent and the subagent doesn’t need to remember anything from previous calls. This is the most common pattern, especially for

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)systems where subagents handle one-off requests like “look up this customer’s order” or “summarize this document.” Omit

`checkpointer` or set it to `None`. Each call starts fresh, but within a single call the subgraph inherits the parent’s checkpointer and can use `interrupt()` to pause and resume. The following examples use two subagents (fruit expert, veggie expert) wrapped as tools for an outer agent:

- Interrupts
- Multi-turn
- Multiple subgraph calls

Each invocation can use

`interrupt()` to pause and resume. Add `interrupt()` to a tool function to require user approval before proceeding:

## View example trace

Open a public LangSmith run for this example.

#### Per-thread

Use per-thread persistence when a subagent needs to remember previous interactions. For example, a research assistant that builds up context over several exchanges, or a coding assistant that tracks what files it has already edited. The subagent’s conversation history and data accumulate across calls on the same thread. Each call picks up where the last one left off. Compile with `checkpointer=True` to enable this behavior. The following examples use a fruit expert subagent compiled with `checkpointer=True`:

- Interrupts
- Multi-turn
- Multiple subgraph calls

Per-thread subagents support

`interrupt()` just like per-invocation. Add `interrupt()` to a tool function to require user approval:

## View example trace

Open a public LangSmith run for this example.

### Stateless

Use this when you want to run a subagent like a plain function call with no checkpointing overhead. The subgraph cannot pause/resume and does not benefit from

[durable execution](https://docs.langchain.com/oss/python/langgraph/persistence). Compile with

`checkpointer=False`.

### Checkpointer reference

Control subgraph persistence with the `checkpointer` parameter on `.compile()`:

- **Interrupts (HITL)**: The subgraph can use [interrupt()](https://docs.langchain.com/oss/python/langgraph/interrupts) to pause execution and wait for user input, then resume where it left off.
- **Multi-turn memory**: The subgraph retains its state across multiple invocations within the same [thread](https://docs.langchain.com/oss/python/langgraph/checkpointers#threads). Each call picks up where the last one left off rather than starting fresh.
- **Multiple calls (different subgraphs)**: Multiple different subgraph instances can be invoked within a single node without checkpoint namespace conflicts.
- **Multiple calls (same subgraph)**: The same subgraph instance can be invoked multiple times within a single node. With stateful persistence, these calls write to the same checkpoint namespace and conflict—use per-invocation persistence instead.
- **State inspection**: The subgraph’s state is available via `get_state(config, subgraphs=True)` for debugging and monitoring.

## View subgraph state

When you enable

[persistence](https://docs.langchain.com/oss/python/langgraph/persistence), you can inspect the subgraph state using the subgraphs option. With

[stateless](#stateless)checkpointing (

`checkpointer=False`), no subgraph checkpoints are saved, so subgraph state is not available.

Viewing subgraph state requires that LangGraph can

**statically discover**the subgraph—i.e., it is[added as a node](#add-a-subgraph-as-a-node)or[called inside a node](#call-a-subgraph-inside-a-node). It does not work when a subgraph is called inside a[tool](https://docs.langchain.com/oss/python/langchain/tools)function or other indirection (e.g., the[subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents)pattern). Interrupts still propagate to the top-level graph regardless of nesting.

- Per-invocation
- Per-thread

Returns subgraph state for the

**current invocation only**. Each invocation starts fresh.

## Stream subgraph outputs

To include outputs from subgraphs in the streamed outputs, set the `subgraphs` option in the `stream` method of the parent graph. This streams outputs from both the parent graph and any subgraphs.

- v2 (LangGraph 1.1 or later)
- v1 (default)

With

`version="v2"`, subgraph events use the same `StreamPart` format. The `ns` field identifies the source graph:

### Stream from subgraphs

Stream from subgraphs

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.