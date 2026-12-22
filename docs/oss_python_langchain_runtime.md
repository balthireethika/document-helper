SOURCE_URL: https://docs.langchain.com/oss/python/langchain/runtime

## Overview

LangChain’s

[runs on LangGraph’s runtime under the hood. LangGraph exposes a](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[object with the following information:](https://reference.langchain.com/python/langgraph/runtime/Runtime)

`Runtime`

1. **Context**: static information like user id, db connections, or other dependencies for an agent invocation
2. **Store**: a [BaseStore](https://reference.langchain.com/python/langchain-core/stores/BaseStore) instance used for [long-term memory](https://docs.langchain.com/oss/python/langchain/long-term-memory)
3. **Stream writer**: an object used for streaming information via the `"custom"` stream mode
4. **Execution info**: identity and retry information for the current execution (thread ID, run ID, attempt number)
5. **Server info**: server-specific metadata when running on LangSmith Agent Server (assistant ID, graph ID, authenticated user)

[tools](#inside-tools)and

[middleware](#inside-middleware).

## Access

When creating an agent with

[, you can specify a](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agentcontext_schema` to define the structure of the `context` stored in the agent

[. When invoking the agent, pass the](https://reference.langchain.com/python/langgraph/runtime/Runtime)

`Runtimecontext` argument with the relevant configuration for the run:

### Inside tools

You can access the runtime information inside tools to:

- Access the context
- Read or write long-term memory
- Write to the [custom stream](https://docs.langchain.com/oss/python/langchain/streaming#custom-updates) (ex, tool progress / updates)

`ToolRuntime` parameter to access the

[object inside a tool.](https://reference.langchain.com/python/langgraph/runtime/Runtime)

`Runtime`

### Execution info and server info inside tools

Access execution identity (thread ID, run ID) via `runtime.execution_info`, and server-specific metadata (assistant ID, authenticated user) via `runtime.server_info` when running on Agent Server: `server_info` is `None` when not running on Agent Server (e.g., during local development).

Requires

`deepagents>=0.5.0` (or `langgraph>=1.1.5`) for `runtime.execution_info` and `runtime.server_info`.

### Inside middleware

You can access runtime information in middleware to create dynamic prompts, modify messages, or control agent behavior based on user context. Use the `Runtime` parameter to access the

[object inside](https://reference.langchain.com/python/langgraph/runtime/Runtime)

`Runtime`

[node-style hooks](https://docs.langchain.com/oss/python/langchain/middleware/custom#node-style-hooks). For

[wrap-style hooks](https://docs.langchain.com/oss/python/langchain/middleware/custom#wrap-style-hooks), the

`Runtime` object is available inside the

[parameter.](https://reference.langchain.com/python/langchain/agents/middleware/types/ModelRequest)

`ModelRequest`

### Execution info and server info inside middleware

Middleware hooks can also access `runtime.execution_info` and `runtime.server_info`:

Requires

`deepagents>=0.5.0` (or `langgraph>=1.1.5`).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.