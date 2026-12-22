SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/graph-api

[state](#state),

[nodes](#nodes), and

[edges](#edges).

[and](#send)

`Send`

[control how the graph runs work:](#command)

`CommandSend` dynamically invokes nodes for fan-out, and `Command` updates state while routing to the next node (including resume after an interrupt). Use the Graph API when you want explicit shared state and a visual control flow. For step-by-step decisions while building, see the

[Build checklist for the Graph API](https://docs.langchain.com/oss/python/langgraph/use-graph-api). For a guided walkthrough, see

[Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api).

## Graphs

LangGraph models agent workflows as graphs built from three parts:

1. [`State`](#state): A shared snapshot of the application. Usually a typed schema.
2. [`Nodes`](#nodes): Functions that read state, do work, and return updates.
3. [`Edges`](#edges): Fixed or conditional transitions that determine the next node.

### Super-steps

LangGraph runs graphs with

[message passing](https://en.wikipedia.org/wiki/Message_passing), in the style of Google’s

[Pregel](https://research.google/pubs/pregel-a-system-for-large-scale-graph-processing/)system. Execution advances in discrete

**super-steps**:

- Nodes that run in parallel share one super-step.
- Nodes that run in sequence use separate super-steps.
- A node becomes active when it receives input on an incoming edge.
- After a super-step, nodes with no pending messages become inactive.
- The run ends when every node is inactive and no messages remain in transit.

### StateGraph

[is the main graph builder. Parameterize it with your state schema.](https://reference.langchain.com/python/langgraph/graph/state/StateGraph)

`StateGraph`

### Compiling your graph

Build a graph by defining

[state](#state), adding

[nodes](#nodes)and

[edges](#edges), then compiling. Compilation checks the graph structure. It is also where you attach runtime options such as

[checkpointers](https://docs.langchain.com/oss/python/langgraph/persistence)and breakpoints. Compilation checks that the graph has an entry point from

`START` and that every edge starts and ends at a node that exists. It does not flag a node that no edge reaches, because a node can also be invoked at runtime with

[. Such a node compiles without a warning and runs only when something sends to it. You must compile the graph before you invoke or stream it. This is the smallest end-to-end example:](#send)

`Send`

## State

State is the shared data that nodes read and update. LangGraph stores that data in

**channels**: named slots in the state schema (the keys of your state object). Each channel holds a value and defines how updates merge into it. Most channels use last-write-wins. Channels with a

[reducer](#reducers)combine values instead, for example by appending to a list. State has two parts:

- A [schema](#schema) that declares the channels in the graph
- Optional [reducers](#reducers) that control how updates merge into each channel

[, a](https://docs.python.org/3/library/typing.html#typing.TypedDict)

`TypedDict`

[(for defaults), or a Pydantic](https://docs.python.org/3/library/dataclasses.html)

`dataclass`

[when you need validation. Prefer](https://docs.langchain.com/oss/python/langgraph/graph-api-state#use-pydantic-models-for-graph-state)

`BaseModelTypedDict` or `dataclass` for performance.

[state schemas must be](https://docs.langchain.com/oss/python/langchain/agents)

`create_agentTypedDict`. Pydantic models are not supported.

### Schema

By default, the graph input and output schemas match the full state. You can narrow them when some keys are internal only. See

[Define input and output schemas](https://docs.langchain.com/oss/python/langgraph/graph-api-state#define-input-and-output-schemas).

#### Multiple schemas

Most graphs share one state schema. Use multiple schemas when you need either of the following:

- Private channels that internal nodes share, but that are not part of graph input or output
- Explicit input and output schemas that are subsets of the full internal state

`invoke` accepts and returns. They do not hide channels from

[streaming](https://docs.langchain.com/oss/python/langgraph/streaming)by default. See

[Private channels and streaming](https://docs.langchain.com/oss/python/langgraph/graph-api-state#private-channels-and-streaming). For examples, see

[Define input and output schemas](https://docs.langchain.com/oss/python/langgraph/graph-api-state#define-input-and-output-schemas)and

[Pass private state between nodes](https://docs.langchain.com/oss/python/langgraph/graph-api-state#pass-private-state-between-nodes).

### Reducers

Reducers control how node updates merge into state. Each key has its own reducer. With no reducer, updates overwrite the previous value.

#### Reducer arguments

A reducer is a binary function:

- **Left**: The current value in state for that key
- **Right**: The update returned by a node for that key

`Annotated`:

#### Default reducer

The default reducer replaces the left value with the right. Nodes return partial updates, not the full state. For example, start with `{"foo": 1, "bar": ["hi"]}`. An update of `{"foo": 2}` yields `{"foo": 2, "bar": ["hi"]}`. A later `{"bar": ["bye"]}` yields `{"foo": 2, "bar": ["bye"]}`.

#### Custom reducers

Use a custom reducer to combine values, such as appending to a list. `foo` overwrites. `bar` appends with `operator.add`. From `{"foo": 1, "bar": ["hi"]}`, an update of `{"bar": ["bye"]}` becomes `{"foo": 1, "bar": ["hi", "bye"]}`.

#### Overwrite

To bypass a merging reducer and replace a value (including clearing it), use

[. See](https://reference.langchain.com/python/langgraph/types/)

`Overwrite`

[Bypass reducers with Overwrite](https://docs.langchain.com/oss/python/langgraph/graph-api-state#bypass-reducers-with-overwrite).

#### Resetting a reducer field

With a merging reducer, returning an empty value keeps prior data. That matters for error buffers or retry counters that must clear between attempts. See

[Resetting a reducer field](https://docs.langchain.com/oss/python/langgraph/graph-api-state#resetting-a-reducer-field)and

[Bypass reducers with Overwrite](https://docs.langchain.com/oss/python/langgraph/graph-api-state#bypass-reducers-with-overwrite).

### Working with messages in graph state

#### Why use messages?

Chat models take a list of messages as input. LangChain’s

[chat model interface](https://docs.langchain.com/oss/python/langchain/models)accepts message objects such as

[and](https://reference.langchain.com/python/langchain-core/messages/human/HumanMessage)

`HumanMessage`

[. See the](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)

`AIMessage`

[Messages conceptual guide](https://docs.langchain.com/oss/python/langchain/messages).

#### Using messages in your graph

Store conversation history as a list of messages in state, with a reducer that appends new messages and updates existing ones by ID. Use

[on a](https://reference.langchain.com/python/langgraph/graph/message/add_messages)

`add_messagesmessages` key. Plain `operator.add` only appends, so it cannot update an existing message in place during human-in-the-loop edits.

#### Serialization

Message reducers also deserialize common wire formats into LangChain message objects. `state["messages"][-1].content`. See

[LangChain serialization](https://docs.langchain.com/oss/python/langchain/messages#serialization).

#### MessagesState

`MessagesState` is a prebuilt state with a single `messages` key that uses

[. Subclass it to add fields:](https://reference.langchain.com/python/langgraph/graph/message/add_messages)

`add_messages`

## Nodes

Nodes are sync or async functions that implement a step of the graph. A node can accept:

1. `state`: The graph [state](#state)
2. `config`: A [`RunnableConfig`](https://reference.langchain.com/python/langchain-core/runnables/config/RunnableConfig) with values such as `thread_id` and `tags`
3. `runtime`: A `Runtime` object with [runtime context](#runtime-context), `store`, `stream_writer`, `execution_info`, and related helpers

[:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_node)

`add_node`

[so they gain batching, async support, and](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda)

`RunnableLambda`

[tracing](https://docs.langchain.com/langsmith/observability). If you omit a node name, LangGraph uses the function name.

### Re-execution and idempotency

With a

[checkpointer](https://docs.langchain.com/oss/python/langgraph/persistence), LangGraph saves checkpoints at

[super-step](#super-steps)boundaries, not mid-function inside a node. After an

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)or

[retry](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#retries), the affected node runs again from the start of its function. Side effects before the pause run again. Design node logic so re-execution is safe. Prefer idempotency keys, upserts, or read-before-write checks. For durable keys and external side effects under retries, see

[Retry boundaries and idempotency](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#retry-boundaries-and-idempotency). For effects around

`interrupt()`, see

[Side effects called before](https://docs.langchain.com/oss/python/langgraph/interrupts#side-effects-called-before-interrupt-must-be-idempotent). You can add or remove nodes and edges without breaking resume for existing threads. Resumed runs use saved state and the graph you compile now. If a node calls

`interrupt` must be idempotent

[tasks](https://docs.langchain.com/oss/python/langgraph/functional-api#task)or

[, stricter](https://reference.langchain.com/python/langgraph/types/interrupt)

`interrupt`

[determinism](https://docs.langchain.com/oss/python/langgraph/functional-api#determinism)rules apply on resume. Completed task results are restored from the checkpointer. Changing task or interrupt order before the resume point can mismatch cached values. See

[Idempotency](https://docs.langchain.com/oss/python/langgraph/functional-api#idempotency).

### Choose the unit of work

A

[node](#nodes)is a checkpoint and retry boundary. It is also where the graph can take a different path. Deterministic work such as parsing, retrieval, or a fixed tool chain does not need its own node unless you want that boundary. Ask whether the step decides what happens next, or executes something already decided. Then pick the primitive that matches the recovery behavior you need:

[Retry boundaries and idempotency](https://docs.langchain.com/oss/python/langgraph/fault-tolerance#retry-boundaries-and-idempotency). For task retries and timeouts, see

[Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance).

### Using tasks in nodes

When one node runs several operations that should checkpoint independently, wrap each operation in a

[task](https://docs.langchain.com/oss/python/langgraph/functional-api#task)instead of splitting the work across nodes. With a checkpointer, completed task results are saved, so a resumed thread can skip finished work inside the node. For patterns and examples, see

[Tasks](https://docs.langchain.com/oss/python/langgraph/functional-api#task)and

[Common pitfalls](https://docs.langchain.com/oss/python/langgraph/functional-api#common-pitfalls).

### `START` node

[is the virtual entry that delivers user input into the graph. Use it to mark which nodes run first.](https://reference.langchain.com/python/langgraph/constants/START)

`START`

### `END` node

`END` marks a terminal edge. Use it when a path should stop.

### Node caching

LangGraph can cache node (and task) results by input. Pass a cache when you compile the graph, and attach a

[on the node. For options, end-to-end examples, and graph-wide defaults, see](https://reference.langchain.com/python/langgraph/types/CachePolicy)

`CachePolicy`

[Add node caching](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes#add-node-caching).

## Edges

Edges decide where control goes next:

- **Normal edges**: Always go from one node to the next
- **Conditional edges**: Call a function to determine the next node(s)
- **Entry point**: First node after user input (`START` → node)
- **Conditional entry point**: Route from `START` with a function

### Normal edges

If you always want to go from node A to node B, use

[:](https://reference.langchain.com/python/langgraph/pregel/_draw/add_edge)

`add_edge`

### Conditional edges

If you want to optionally route to one or more nodes (or terminate), use

[. Pass the source node and a routing function to call after that node runs:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_conditional_edges)

`add_conditional_edgesEND`, a list of names (fan-out), or

[objects for map-reduce. See](https://reference.langchain.com/python/langgraph/types/Send)

`Send`

[Build sequences, branches, and loops](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow).

### Entry point

The entry point is the first node (or nodes) that run when the graph starts. Add an edge from the virtual

[node to the first node to execute:](https://reference.langchain.com/python/langgraph/constants/START)

`START`

### Conditional entry point

A conditional entry point lets you start at different nodes depending on custom logic. Use

[from](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_conditional_edges)

`add_conditional_edges`

[:](https://reference.langchain.com/python/langgraph/constants/START)

`START`

## `Send`

Use

[when you need to run the same node once per item, each with its own input, and the number of items is only known at runtime. That shape is often called map-reduce or orchestrator-worker: one node produces a list, workers process each item in parallel, then a later node reads the combined results. Normal edges cannot do this. They choose which nodes run next, but every chosen node still receives the shared graph state, and the topology is fixed when you build the graph. Return one or more](https://reference.langchain.com/python/langgraph/types/Send)

`SendSend` objects from a conditional edge. Each `Send` names a target node and passes a custom argument as that invocation’s input. LangGraph runs those invocations in parallel. When workers write to shared state keys,

[reducers](#reducers)merge their updates, for example by concatenating lists. The first argument to

`Send` is the target node name. The second is the state (or partial state) for that invocation.

[Use Send for map-reduce](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#use-send-for-map-reduce).

## `Command`

Use

[when a single step must both update state and choose what runs next. Normally those jobs are separate: a node returns state updates, and](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[edges](#edges)(or

[conditional edges](#conditional-edges)) decide the next node. Return

`Command` from a node when the next hop depends on work you just did in that same function. `Command` also covers two other cases that plain returns and edges do not: resume a run after an

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts), and update or route from inside a

[tool](#return-from-tools). For routing alone, prefer conditional edges. Reach for

`Command` when you need the update and the route together (or one of the interrupt / tool cases above). `Command` accepts:

- **`update`** : State updates (like a normal node return)
- **`goto`** : Next node(s) (like a conditional edge)
- **`graph`** : Parent graph target when navigating from a [subgraph](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)
- **`resume`** : Value used to resume after an [interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)

`Command` in three places:

- [**Return from nodes**](#return-from-nodes): `update`, `goto`, and `graph`
- [**Input to `invoke` or `stream`**](#input-to-invoke-or-stream): `resume` after an interrupt
- [**Return from tools**](#return-from-tools): Updates and routing from inside a tool

### Return from nodes

#### `update` and `goto`

Return

[to update state and route in one step:](https://reference.langchain.com/python/langgraph/types/Command)

`CommandCommand[Literal["my_other_node"]]`. That tells LangGraph which edges to render. Use

[when you need both an update and a route. For routing alone, prefer](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[conditional edges](#conditional-edges). See

[Combine control flow and state updates with Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#combine-control-flow-and-state-updates-with-command).

#### `graph`

From a

[subgraph](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)node, navigate to a node in the parent graph with

`Command.PARENT`:

[reducer](#reducers)for that key in the parent. See

[Navigate to a node in a parent graph](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#navigate-to-a-node-in-a-parent-graph).

### Input to `invoke` or `stream`

#### `resume`

Use `Command(resume=...)` after an

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts). The value becomes the return value of the paused

`interrupt()` call:

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)for full patterns.

### Return from tools

Return

[from tools to update state and route after the tool finishes.](https://reference.langchain.com/python/langgraph/types/Command)

`Commandgoto` from a tool adds a dynamic edge. Static edges on the calling node still run, so do not mix both. See

[Use inside tools](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#use-inside-tools).

## Graph migrations

You can change a graph’s nodes, edges, and state schema even when a

[checkpointer](https://docs.langchain.com/oss/python/langgraph/persistence)already stores thread state. What is safe depends on whether the thread has finished or is paused.

**Topology (nodes and edges)**

- Finished threads (not interrupted): you can add, remove, or rename nodes and edges freely.
- Interrupted threads: you can change edges and add nodes. Do not rename or remove a node the thread is about to enter. On resume, LangGraph looks up that node by name, and a missing name fails the run.

**State schema**

- Adding or removing keys is backwards and forwards compatible.
- Renaming a key drops the saved value for that key in existing threads.
- Incompatible type changes on an existing key (for example, narrowing or requiring a field that old checkpoints omit) can break older thread state.

[Business compatibility](https://docs.langchain.com/oss/python/langgraph/backward-compatibility#business-compatibility).

## Runtime context

Runtime context passes dependencies into nodes without putting them in graph state (for example, model name or a database handle).

[Add runtime configuration](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes#add-runtime-configuration).

### Recursion limit

The recursion limit caps how many

[super-steps](#super-steps)one run may execute. When the limit is exceeded, LangGraph raises

`GraphRecursionError`. Starting in version 1.1.4, the default is 10,007 super-steps. Between 1.0.6 and 1.1.3, the default is 10,000 steps. Override it with the `LANGGRAPH_DEFAULT_RECURSION_LIMIT` environment variable, or pass `recursion_limit` as a top-level config key (not under `configurable`). For recipes (catching the error, reading `langgraph_step`, and Python `RemainingSteps`), see

[Impose a recursion limit](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow#impose-a-recursion-limit)and

[Access and handle the recursion counter](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow#access-and-handle-the-recursion-counter).

## Learn more

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.