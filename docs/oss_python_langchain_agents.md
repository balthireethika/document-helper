SOURCE_URL: https://docs.langchain.com/oss/python/langchain/agents

**Agent = Model + Harness**The job of a harness: get the model the right context at the right time for the given task.

[is a highly configurable harness. At its simplest, you can create one with:](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agentmodel=`, `tools=`, and `system_prompt=` parameters. For more advanced capabilities, extend the harness with

[middleware](#configure-the-harness).

## Core components

### Model

Pass a model identifier string (`"provider:model"`) or an initialized model instance to select the model for your agent. See

[Models](https://docs.langchain.com/oss/python/langchain/models)for parameters, provider setup, and dynamic model selection.

### Tools

To provide the agent with tools, pass any Python callable, LangChain tool, or tool dict. See

[Tools](https://docs.langchain.com/oss/python/langchain/tools)for tool definition, context access, and dynamic tool selection.

### System prompt

Shape how the agent approaches tasks. The system prompt parameter accepts a string or `SystemMessage`. For dynamic prompts at runtime, use

[middleware](https://docs.langchain.com/oss/python/langchain/middleware).

### Structured output

Return a validated schema from the agent using `response_format=`. See

[Structured output](https://docs.langchain.com/oss/python/langchain/structured-output)for strategies and examples.

### Agent state

Every agent manages its execution context through

[, a typed dictionary that holds the current conversation history and any custom fields your tools and middleware need. The built-in field is:](https://reference.langchain.com/python/langchain/agents/middleware/types/AgentState)

`AgentStateAgentState` is also the type signature for every node-style middleware hook (`before_model`, `after_model`, and similar). Hooks receive the current state and can return a dict of updates to merge back into it. To add custom fields (for example, a `user_id` or a counter), subclass `AgentState` and pass the subclass to `create_agent` via `state_schema=`:

[Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory#customizing-agent-memory)and

[Custom middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom#state-updates).

## Invocation

You can invoke an agent with a message. Behind the scenes that passes an update to the agent’s

[. All agents include a](https://docs.langchain.com/oss/python/langgraph/graph-api#state)

`State`

[sequence of messages](https://docs.langchain.com/oss/python/langgraph/graph-api-state#messagesstate)in their state; to invoke the agent, pass a new message along with a

`thread_id` so the agent can persist and resume conversation history:

## View example trace

Open a public LangSmith run for this example.

Persisting conversation history with

`thread_id` requires the agent to be configured with a [checkpointer](https://docs.langchain.com/oss/python/langchain/long-term-memory). When deployed on[LangSmith Agent Server](https://docs.langchain.com/langsmith/agent-server#persistence), a checkpointer is provisioned automatically. Locally, pass one explicitly, for example`create_agent(..., checkpointer=InMemorySaver())`.`context` alongside `config`. Define the shape of that data with `context_schema` and access it through `runtime.context`:

## View example trace

Open a public LangSmith run for this example.

`thread_id` scopes the

*conversation*(message history, checkpoints), while

`context` carries

*per-run*data your tools and middleware read at invocation time. Both are commonly passed together. See

[tool context](https://docs.langchain.com/oss/python/langchain/tools#context)and

[Runtime](https://docs.langchain.com/oss/python/langchain/runtime)for more.

## Streaming

`invoke` returns the final response at the end of a run. If an agent executes multiple tool calls, users often need progress updates before completion. Use streaming to surface intermediate messages and tool activity as they happen.

## View example trace

Open a public LangSmith run for this example.

## Configure the harness

`create_agent` is highly extensible. Middleware is the primitive for customization: each piece handles one concern, hooks into the agent loop at the right moment, and composes freely with any other. Take exactly what your use case needs and skip the rest. Common patterns are prebuilt as first-class middleware. You can build anything else as

[custom middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom).

## Execution environment

Tools, filesystem, sandboxes, and code execution

## Context management

Summarization, memory, skills, and prompt caching

## Planning and delegation

Todo lists and subagents for parallel, isolated work

## Fault tolerance

Retries, fallbacks, and call limits

## Guardrails

PII detection and content controls

## Steering

Human-in-the-loop approval before high-impact actions

### Execution environment

Agents are especially useful when they can take action rather than just generate text. The execution environment gives the agent a workspace: tools it can call, a filesystem for reading and writing files across turns, and code execution for running scripts or shell commands.

[,](https://reference.langchain.com/python/deepagents/middleware/filesystem/FilesystemMiddleware)

`FilesystemMiddleware`

[Sandboxes](https://docs.langchain.com/oss/python/deepagents/sandboxes),

[Interpreters](https://docs.langchain.com/oss/python/deepagents/interpreters).

This example imports from the

`deepagents` package. Install it with:

### Context management

Every model call has a fixed context window. As an agent runs, that window fills with accumulating history, tool results, and intermediate steps. Summarization compresses history before overflow hits; memory loads persistent instructions at startup so knowledge carries across sessions; skills surface domain knowledge on demand rather than loading everything upfront.

[,](https://reference.langchain.com/python/langchain/agents/middleware/summarization/SummarizationMiddleware)

`SummarizationMiddleware`

[,](https://reference.langchain.com/python/deepagents/middleware/memory/MemoryMiddleware)

`MemoryMiddleware`

[Skills](https://docs.langchain.com/oss/python/langchain/multi-agent/skills),

[Context engineering](https://docs.langchain.com/oss/python/deepagents/context-engineering).

This example imports from the

`deepagents` package. Install it with:

### Planning and delegation

Complex tasks often exceed what one context window can handle. Delegation lets the main agent break work into pieces, hand them to subagents that each run in their own isolated context, and stay focused on coordination rather than execution. Work can run in parallel; the main agent’s context stays clean.

[Subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents).

This example imports from the

`deepagents` package. Install it with:

### Name your agent

Optionally use an identifier for the agent. This is especially useful when embedding the agent as a subgraph in

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)systems.

### Fault tolerance

Agents in production encounter failures that rarely appear in development: rate limits, model timeouts, transient API errors. Fault tolerance middleware handles these at the infrastructure level so your tools and business logic don’t need try/catch around every call.

[,](https://reference.langchain.com/python/langchain/agents/middleware/model_retry/ModelRetryMiddleware)

`ModelRetryMiddleware`

[,](https://reference.langchain.com/python/langchain/agents/middleware/tool_retry/ToolRetryMiddleware)

`ToolRetryMiddleware`

[Prebuilt middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in). Without another limit, an agent that keeps calling tools stops only at its recursion limit.

`create_agent` sets that limit to 9,999 steps. For production agents, pass a lower `recursion_limit` in the invoke config, or cap model calls with

[.](https://reference.langchain.com/python/langchain/agents/middleware/model_call_limit/ModelCallLimitMiddleware)

`ModelCallLimitMiddleware`

### Guardrails

Some policies can’t live in a prompt—they need to be enforced deterministically regardless of what the model does. Guardrails intercept data as it flows through the agent loop, applying compliance rules or content policies before tool results reach the model’s context.

[,](https://reference.langchain.com/python/langchain/agents/middleware/pii/PIIMiddleware)

`PIIMiddleware`

[Prebuilt middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in).

### Steering

Full autonomy isn’t always appropriate. Steering lets you place humans at specific decision points—before destructive writes, expensive API calls, or anything requiring judgment—without restructuring your agent. The agent pauses and waits; a human approves, edits, or rejects; execution continues.

[,](https://reference.langchain.com/python/langchain/agents/middleware/human_in_the_loop/HumanInTheLoopMiddleware)

`HumanInTheLoopMiddleware`

[Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop).

### Middleware resources

## Middleware overview

How the middleware stack works and when hooks fire

## Prebuilt middleware

Full reference with configuration examples

## Custom middleware

Write your own hooks for business logic, PII scrubbing, and more

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.