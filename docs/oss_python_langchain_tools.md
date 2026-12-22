SOURCE_URL: https://docs.langchain.com/oss/python/langchain/tools

[agents](https://docs.langchain.com/oss/python/langchain/agents)can do—letting them fetch real-time data, execute code, query external databases, and take actions in the world. Under the hood, tools are callable functions with well-defined inputs and outputs that get passed to a

[chat model](https://docs.langchain.com/oss/python/langchain/models). The model decides when to invoke a tool based on the conversation context, and what input arguments to provide.

## Create tools

### Basic tool definition

The simplest way to create a tool is with the

[decorator. By default, the function’s docstring becomes the tool’s description that helps the model understand when to use it:](https://reference.langchain.com/python/langchain-core/tools/convert/tool)

`@tool`

**required**as they define the tool’s input schema. The docstring should be informative and concise to help the model understand the tool’s purpose.

**Server-side tool use:**Some chat models feature built-in tools (web search, code interpreters) that are executed server-side. See

[Server-side tool use](#server-side-tool-use)for details.

### Wrap an existing application

When an agent needs data or actions from an existing web app, wrap that app’s service layer as tools. Keep the agent graph independent of the web framework. The graph can run in the same process as the app. Pass plain inputs and outputs through tool functions. Do not pass request objects, ORM models, or framework session state into the graph. For write tools, enforce permissions in the service using a trusted caller identity from

[runtime context](#context), not a model-supplied argument.

[subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents)pattern rather than coupling the graph to a specific web framework.

### Customize tool properties

#### Custom tool name

By default, the tool name comes from the function name. Override it when you need something more descriptive:

#### Custom tool description

Override the auto-generated tool description for clearer model guidance:

### Advanced schema definition

Define complex inputs with Pydantic models or JSON schemas:

### Reserved argument names

The following parameter names are reserved and cannot be used as tool arguments. Using these names will cause runtime errors.

[parameter instead of naming your own arguments](https://reference.langchain.com/python/langchain/tools/#langchain.tools.ToolRuntime)

`ToolRuntimeconfig` or `runtime`. If you use `InjectedState`, `InjectedStore`, `get_runtime()`, or `InjectedToolCallId`, see

[Migrate from older injection patterns](#migrate-from-older-injection-patterns).

## Access context

Tools are most powerful when they can access runtime information like conversation history, user data, and persistent memory. This section covers how to access and update this information from within your tools. Tools can access runtime information through the

[parameter, which provides:](https://reference.langchain.com/python/langchain/tools/#langchain.tools.ToolRuntime)

`ToolRuntime`

### Short-term memory (State)

State represents short-term memory that exists for the duration of a conversation. It includes the message history and any custom fields you define in your

[graph state](https://docs.langchain.com/oss/python/langgraph/graph-api#state).

#### Access state

Add `runtime: ToolRuntime` to your tool signature to access state. At call time,

[injects the value automatically; the parameter is not included in the tool schema sent to the model. Use](https://reference.langchain.com/python/langgraph/agents/#langgraph.prebuilt.tool_node.ToolNode)

`ToolNoderuntime.state` to read the current conversation state:

#### Update state

Use

[to update the agent’s state. This is useful for tools that need to update custom state fields. Include a](https://reference.langchain.com/python/langgraph/types/Command)

`CommandToolMessage` in the update so the model can see the result of the tool call:

## View example trace

Open a public LangSmith run for this example.

### Context

Context provides immutable configuration data that is passed at invocation time. Use it for user IDs, session details, or application-specific settings that shouldn’t change during a conversation.

While

`thread_id` (passed via `config={"configurable": {"thread_id": ...}}`) scopes the *conversation*: message history and checkpoints,`context` carries *per-run*data your tools and middleware read at invocation time. Persistence requires a[checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory). In production you typically pass both a stable`thread_id` per conversation and a `context` object on every invoke.`runtime.context`. Configure a

[checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory)and pass

`context` with a stable `thread_id` so the conversation persists across invocations:

## View example trace

Open a public LangSmith run for this example.

### Long-term memory (Store)

The

[provides persistent storage that survives across conversations. Unlike state (short-term memory), data saved to the store remains available in future sessions. Access the store through](https://reference.langchain.com/python/langchain-core/stores/BaseStore)

`BaseStoreruntime.store`. The store uses a namespace/key pattern to organize data:

### Stream writer

Stream real-time updates from tools during execution. This is useful for providing progress feedback to users during long-running operations. Use `runtime.stream_writer` to emit custom updates:

If you use

`runtime.stream_writer` inside your tool, the tool must be invoked within a LangGraph execution context. See [Streaming](https://docs.langchain.com/oss/python/langchain/streaming)for more details.

### Execution info

Access thread ID, run ID, and retry state from within a tool via `runtime.execution_info`:

Requires

`deepagents>=0.5.0` (or `langgraph>=1.1.5`).

### Server info

When your tool runs on Agent Server, access the assistant ID, graph ID, and authenticated user via `runtime.server_info`: `server_info` is `None` when the tool is not running on Agent Server (e.g., during local development or testing).

Requires

`deepagents>=0.5.0` (or `langgraph>=1.1.5`).

### Config

Access callbacks, tags, and metadata for the current tool execution via `runtime.config`. For thread ID and run ID, use

[instead.](#execution-info)

`runtime.execution_infolog_run_tags` with your agent, pass tags in `config` when you invoke it:

### Migrate from older injection patterns

Migrate from older injection patterns

Older examples used For agent-level migrations (for example

`InjectedState`, `InjectedStore`, `get_runtime()`, or `InjectedToolCallId`. Use [instead for one explicit interface to state, context, store, and execution metadata.](https://reference.langchain.com/python/langchain/tools/#langchain.tools.ToolRuntime)`ToolRuntime`

#### Previous pattern

#### Recommended pattern

`create_react_agent` and custom state), see the [LangChain v1 migration guide](https://docs.langchain.com/oss/python/migrate/langchain-v1).

## Tool execution

In LangChain, tools are used by agents (for example via

[) and tool error handling is configured through](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[middleware](https://docs.langchain.com/oss/python/langchain/middleware). For LangGraph workflows, tool execution is handled by

[. See](https://reference.langchain.com/python/langgraph/agents/#langgraph.prebuilt.tool_node.ToolNode)

`ToolNode`

[ToolNode](https://docs.langchain.com/oss/python/langgraph/workflows-agents#toolnode)for Graph API usage, including how tools can access the current graph state and run-scoped context.

### Tool return values

You can choose different return values for your tools:

- Return a `string` for human-readable results.
- Return an `object` for structured results the model should parse.
- Return a `Command` with optional message when you need to write to state.

#### Return a string

Return a string when the tool should provide plain text for the model to read and use in its next response.

## View example trace

Open a public LangSmith run for this example.

- The return value is converted to a `ToolMessage`.
- The model sees that text and decides what to do next.
- No agent state fields are changed unless the model or another tool does so later.

#### Return an object

Return an object (for example, a `dict`) when your tool produces structured data that the model should inspect.

## View example trace

Open a public LangSmith run for this example.

- The object is serialized and sent back as tool output.
- The model can read specific fields and reason over them.
- Like string returns, this does not directly update graph state.

#### Return multimodal content

Tools are not limited to plain text. When the model supports multimodal tool results, the tool can return

[standard content blocks](https://docs.langchain.com/oss/python/langchain/messages#standard-content-blocks)so the model receives text, images, and other media in one tool result.

- The return value is converted to a `ToolMessage` with multimodal `content`.
- Use `message.content_blocks` to read the normalized block list after the tool runs.
- The model must support the modalities you return. Check your [model’s capabilities](https://docs.langchain.com/oss/python/integrations/chat) before returning images, audio, or video.

[Multimodal messages](https://docs.langchain.com/oss/python/langchain/messages#multimodal). MCP tools that return images or mixed content are converted the same way. See

[Multimodal content](https://docs.langchain.com/oss/python/langchain/mcp/tools#multimodal-content).

#### Return a Command

Return a

[when the tool needs to update graph state (for example, setting user preferences or app state). When the](https://reference.langchain.com/python/langgraph/types/Command)

`CommandCommand` targets the current graph, include a `ToolMessage` in the update whose tool call ID matches the current tool call. Every tool call in the message history must have a corresponding `ToolMessage`. Use `runtime.tool_call_id` for the `tool_call_id` parameter. `ToolNode` enforces this requirement: if the update has no `ToolMessage` matching the tool call, it raises a `ValueError`.

- The command updates state using `update`.
- Updated state is available to subsequent steps in the same run.
- Use reducers for fields that may be updated by parallel tool calls.

#### Return directly from a tool

Set return direct on a tool to short-circuit the agent loop: the agent returns the tool’s output to the caller immediately, without sending it back through the model for further processing.

## View example trace

Open a public LangSmith run for this example.

- The tool executes normally and its output is wrapped in a `ToolMessage`.
- The agent stops looping and returns the tool’s output as the final response, bypassing any additional model call.
- **Multiple parallel tool calls:** When the model calls several tools in one step, all of them execute first. After all tools finish, the agent routes to `END` only if **every** tool in that batch has `return_direct=True`. The final response includes the `ToolMessage` outputs of every tool that was called in that step.

<!--THE END-->

- The tool’s output is the complete, user-ready answer (for example, a lookup that returns a ready-to-display result).
- You want to avoid an extra model call when no additional reasoning is needed.
- You need deterministic, unmodified output: the model cannot rephrase, summarize, or act on the tool result.

#### Return a Command with return\_direct

A tool with `return_direct=True` can also return a

[to update graph state before the agent exits. Unlike a plain return value, a](https://reference.langchain.com/python/langgraph/types/Command)

`CommandCommand` is not automatically converted into a `ToolMessage`. When the `Command` targets the current graph (`graph` is not set or is `None`), include a `ToolMessage` in `Command.update` matching the tool call’s `tool_call_id`. Omitting it causes `ToolNode` to raise a `ValueError`, because every `AIMessage` tool call must have a corresponding `ToolMessage` in the message history. `graph=Command.PARENT`. In that case the `ToolMessage` requirement is lifted because execution leaves the current graph entirely.

### Error handling

Handle tool errors using LangChain agent

[middleware](https://docs.langchain.com/oss/python/langchain/middleware)to retry failed tool calls or return custom error messages:

### State injection

Tools access graph state through

[. See](https://reference.langchain.com/python/langchain/tools/#langchain.tools.ToolRuntime)

`ToolRuntime`

[Access context](#access-context)for state, context, store, and streaming APIs.

[Access context](#access-context).

## Dynamic tool selection

With dynamic tools, the set of tools available to the agent is modified at runtime rather than defined all upfront. Not every tool is appropriate for every situation. Too many tools may overwhelm the model (overload context) and increase errors; too few limit capabilities. Dynamic tool selection enables adapting the available toolset based on authentication state, user permissions, feature flags, or conversation stage. There are two approaches depending on whether tools are known ahead of time:

- Filtering pre-registered tools
- Runtime tool registration

When all possible tools are known at agent creation time, you can pre-register them and dynamically filter which ones are exposed to the model based on state, permissions, or context. This approach is best when:

- State
- Store
- Runtime Context

Enable advanced tools only after certain conversation milestones:

- All possible tools are known at compile/startup time
- You want to filter based on permissions, feature flags, or conversation state
- Tools are static but their availability is dynamic

[Dynamically selecting tools](https://docs.langchain.com/oss/python/langchain/middleware/custom#dynamically-selecting-tools)for more examples.

## Headless tools

Some tools should run

**where your user’s app runs**(typically the browser), not inside the process.

**Headless tools**are tool definitions, which include the name, description, and argument schema, that you register on the

**server**with your agent. The

**implementation**is registered only on the

**client**and executed after a short interrupt/resume handshake. This is different from ordinary tools whose function body runs on the server, and from

[server-side tool use](#server-side-tool-use)where the model provider executes built-in tools remotely.

### When to use headless tools

Use them when the work depends on the

**environment, device, or UI**that only exists on the client. For example:

- **Browser APIs:** Geolocation, IndexedDB, Clipboard, Canvas 2D, file pickers, Battery API, etc.
- **Privacy and locality:** Data stays on the device (for example, local “memory” in IndexedDB).
- **Latency:** No extra server round trip for purely local operations.
- **Structured, safe effects:** Prefer many small, typed tools (for example one tool per canvas primitive) instead of sending arbitrary code to `eval`.

### How the pattern works

In both runtimes, the model sees a normal tool it can call, but the actual execution happens outside the server process.

1. **Define** a headless tool with `tool(name=..., description=..., args_schema=...)` from `langchain.tools`. A headless tool is schema-only, with no in-process implementation.
2. **Register** that tool with `create_agent` or your LangGraph graph so the model can call it normally.
3. **Handle** the interrupt payload when the tool is invoked. Instead of running locally, the graph pauses with a payload shaped like `{"type": "tool", "tool_call": {"id", "name", "args"}}`.
4. **Resume** the graph after your app, another service, or a human step performs the action. For browser-based flows, you can mirror the schema in the frontend and attach `.implement(...)` there.

If you call

`tool(...)` in Python with only `name`, `description`, and `args_schema`, LangChain returns a `HeadlessTool`. There is no `.implement()` API on the Python side.

**interrupts**instead of executing the tool locally. Your app can inspect the payload, perform the action in the right environment (for example a browser, another service, or a human review step), then

**resume**the graph with the tool result. When you use the supported JS SDK hooks, they can detect headless-tool interrupts, run the matching client implementation, and submit the resume command for you. Use the optional

**callback to observe lifecycle events (**

`onToolstart`, `success`, `error`) for UI feedback such as spinners or toasts.

## Headless tools frontend pattern

See an end-to-end example of schema-only tools executed in the client with

`useStream`.

## Prebuilt tools

LangChain provides a large collection of prebuilt tools and toolkits for common tasks like web search, code interpretation, database access, and more. These ready-to-use tools can be directly integrated into your agents without writing custom code. See the

[tools and toolkits](https://docs.langchain.com/oss/python/integrations/tools)integration page for a complete list of available tools organized by category.

## Tools from MCP servers

[Model Context Protocol (MCP)](https://modelcontextprotocol.io)is an open protocol that standardizes how applications expose tools to language models. Rather than hand-authoring a tool, you connect to an MCP server and adapt the tools it advertises into LangChain tools, ready to pass to an agent like any other tool.

[discovers a server’s tools and converts them into LangChain tools. Open the adapter, call](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapterlist_tools()`, and hand the result to

[:](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

The

`langchain.mcp` namespace requires `langchain[mcp]>=1.4.0` and is in beta. The API may change.

[Model Context Protocol (MCP)](https://docs.langchain.com/oss/python/langchain/mcp).

## Server-side tool use

Some chat models feature built-in tools that are executed server-side by the model provider. These include capabilities like web search and code interpreters that don’t require you to define or host the tool logic. Refer to the individual

[chat model integration pages](https://docs.langchain.com/oss/python/integrations/providers)and the

[tool calling documentation](https://docs.langchain.com/oss/python/langchain/models#server-side-tool-use)for details on enabling and using these built-in tools.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.