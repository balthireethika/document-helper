SOURCE_URL: https://docs.langchain.com/oss/python/langchain/middleware/built-in

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)(

`create_deep_agent` / `createDeepAgent`)? Middleware is added through the

[customization](https://docs.langchain.com/oss/python/deepagents/customization#middleware)API instead.

## Provider-agnostic middleware

The following middleware work with any LLM provider:

### Tool error

Catch exceptions raised during tool execution and convert them into error `ToolMessage`s that the model can see and recover from, instead of halting the agent run. Tool error is useful for the following:

- Letting the model retry a failed tool call with corrected arguments.
- Surfacing controlled, sanitized error messages instead of raw exception details.
- Preventing unexpected tool exceptions from crashing the agent.

[Tool retry](#tool-retry)middleware placed

*inner*(later in the

`middleware` list) and configured with `on_failure="error"` so that exceptions reach the tool error middleware. See the

[full example](#tool-error-full-example)below.

**API reference:**

`ToolErrorMiddlewareToolErrorMiddleware` requires `langchain>=1.3.14`.

### Configuration options

Configuration options

`str` or list of content blocks) to convert the exception into a `ToolMessage(status="error")`. Return `None` or omit a return statement to let the exception propagate. Used on the sync path and, unless `aon_error` is given, on the async path.`on_error` when not provided.

### Tool error full example

Tool error full example

`on_error` handler receives the exception and the `ToolCallRequest` (which includes the tool call dict with name, args, and call ID). Return `None` for exceptions you do not want to handle, and they will propagate normally. `on_error` handler controls disclosure: the raw exception message is never sent to the model unless you choose to include it.

### Tool retry

Automatically retry failed tool calls with configurable exponential backoff. Tool retry is useful for the following:

- Handling transient failures in external API calls.
- Improving reliability of network-dependent tools.
- Building resilient agents that gracefully handle temporary errors.

**API reference:**

`ToolRetryMiddleware`

### Configuration options

Configuration options

`None`, applies to all tools.`True` if it should be retried. With `langchain>=1.3.16`, the default retries retryable

[model errors](https://docs.langchain.com/oss/python/langchain/models#model-exceptions)and all unclassified exceptions, and no longer retries model errors marked non-retryable.

- `'continue'` (default) - Return a `ToolMessage` with error details, allowing the LLM to handle the failure
- `'error'` - Re-raise the exception, stopping agent execution
- Custom callable - Function that takes the exception and returns a string for the `ToolMessage` content

**Deprecated values:**

`'return_message'` (use `'continue'` instead) and `'raise'` (use `'error'` instead).`initial_delay * (backoff_factor ** retry_number)` seconds. Set to `0.0` for constant delay.

### Full example

Full example

**Key configuration:**

- `max_retries` - Number of retry attempts (default: 2)
- `backoff_factor` - Multiplier for exponential backoff (default: 2.0)
- `initial_delay` - Starting delay in seconds (default: 1.0)
- `max_delay` - Cap on delay growth (default: 60.0)
- `jitter` - Add random variation (default: True)

**Failure handling:**

- `on_failure='continue'` (default) - Return error message
- `on_failure='error'` - Re-raise exception
- Custom function - Function returning error message

### Model retry

Automatically retry failed model calls with configurable exponential backoff. Model retry is useful for the following:

- Handling transient failures in model API calls.
- Improving reliability of network-dependent model requests.
- Building resilient agents that gracefully handle temporary model errors.

**API reference:**

`ModelRetryMiddleware`

### Configuration options

Configuration options

`True` if it should be retried. With `langchain>=1.3.16`, the default retries retryable

[model errors](https://docs.langchain.com/oss/python/langchain/models#model-exceptions)and all unclassified exceptions, and no longer retries model errors marked non-retryable.

- `'continue'` (default) - Return an `AIMessage` with error details, allowing the agent to potentially handle the failure gracefully
- `'error'` - Re-raise the exception (stops agent execution)
- Custom callable - Function that takes the exception and returns a string for the `AIMessage` content

`initial_delay * (backoff_factor ** retry_number)` seconds. Set to `0.0` for constant delay.

### Full example

Full example

### Model fallback

Automatically fallback to alternative models when the primary model fails. Model fallback is useful for the following:

- Building resilient agents that handle model outages.
- Cost optimization by falling back to cheaper models.
- Provider redundancy across OpenAI, Anthropic, etc.

**API reference:**

`ModelFallbackMiddleware`

[video guide](https://www.youtube.com/watch?v=8rCRO0DUeIM)demonstrating Model Fallback middleware behavior.

### Configuration options

Configuration options

`'openai:gpt-5.4-mini'`) or a `BaseChatModel` instance.`langchain>=1.6.0`. Exception types that trigger a switch to the next model, or a synchronous predicate that receives the exception and returns `True` to advance. Non-matching exceptions propagate immediately without trying the remaining fallbacks. LangGraph control-flow exceptions always propagate without consulting this filter. Applies to both sync and async calls.

### Model refusal

`ModelRefusalMiddleware` requires `langchain>=1.4.9`.

[when the model refuses, instead of returning the refusal as the agent’s final answer. Providers report a refusal, such as a safety-policy refusal, as a successful response, so without this middleware the agent run ends as if it succeeded. Model refusal is useful for the following:](https://reference.langchain.com/python/langchain-core/exceptions/ModelRefusalError)

`ModelRefusalError`

- Failing a run clearly when the model refuses.
- Retrying a refused request on another model with [Model fallback](#model-fallback).

[, which OpenAI, Anthropic, and Gemini models produce. It also catches refusals that fail to parse under a structured](https://docs.langchain.com/oss/python/langchain/messages#content-block-reference)

`refusal` content block`response_format`. It does not detect refusals the model writes as ordinary text.

[after](https://reference.langchain.com/python/langchain/agents/middleware/model_refusal/ModelRefusalMiddleware)

`ModelRefusalMiddleware`

[so the fallback catches the error and retries on the next model.](https://reference.langchain.com/python/langchain/agents/middleware/model_fallback/ModelFallbackMiddleware)

`ModelFallbackMiddlewareModelRetryMiddleware` does not retry refusals. When streaming, text the model sends before refusing can reach the client before the middleware raises.

#### Handle a refusal

Choose how your application responds when the model refuses:

### Catch the error and continue

Catch the error and continue

[where you invoke the agent. The refused reply is not saved to the thread, so the next message continues the conversation normally, on the same model or a different one:](https://reference.langchain.com/python/langchain-core/exceptions/ModelRefusalError)

`ModelRefusalError`

### Fall back to another model

Fall back to another model

[before](https://reference.langchain.com/python/langchain/agents/middleware/model_fallback/ModelFallbackMiddleware)

`ModelFallbackMiddlewareModelRefusalMiddleware`, as in the example above. When the model refuses, the request is retried on the next model, which can be from the same provider or a different one. A fallback model can still refuse the same request, so combine this with one of the other options for when every model refuses.

### Write custom handling

Write custom handling

`interrupt()` to ask a human how to continue, skip `ModelRefusalMiddleware` and check each response for a

[in your own middleware. See](https://docs.langchain.com/oss/python/langchain/messages#content-block-reference)

`refusal` content block

[Custom middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom).

### Summarization

Automatically summarize conversation history when approaching token limits, preserving recent messages while compressing older context. Summarization is useful for the following:

- Long-running conversations that exceed context windows.
- Multi-turn dialogues with extensive history.
- Applications where preserving full conversation context matters.

`keep` still include their original multimodal blocks, while older multimodal messages that are summarized are represented only by the generated text summary. For image-heavy applications, store media in a filesystem or object store and pass URLs or file references through message history.

**API reference:**

`SummarizationMiddleware`

### Configuration options

Configuration options

`'openai:gpt-5.4-mini'`) or a `BaseChatModel` instance. See

[for more information.](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_model`

- A single [`ContextSize`](https://reference.langchain.com/python/langchain/agents/middleware/summarization/ContextSize) tuple (the specified threshold must be met)
- A single [`TriggerClause`](https://reference.langchain.com/python/langchain/agents/middleware/summarization/TriggerClause) dict (all specified thresholds must be met - AND logic)
- A list mixing either form (any item must be met - OR logic)

<!--THE END-->

- `fraction` (float): Fraction of model’s context size (0-1)
- `tokens` (int): Absolute token count
- `messages` (int): Message count

[tuple expresses exactly one threshold. A](https://reference.langchain.com/python/langchain/agents/middleware/summarization/ContextSize)

`ContextSize`

[dict can include one or more thresholds, e.g.](https://reference.langchain.com/python/langchain/agents/middleware/summarization/TriggerClause)

`TriggerClause{"tokens": 4000, "messages": 10}`, and all thresholds in the dict must be met (AND).Each

[dict must specify at least one threshold. If](https://reference.langchain.com/python/langchain/agents/middleware/summarization/TriggerClause)

`TriggerClausetrigger` is not provided, summarization will not trigger automatically.See the API reference for

[and](https://reference.langchain.com/python/langchain/agents/middleware/summarization/ContextSize)

`ContextSize`

[for more information.](https://reference.langchain.com/python/langchain/agents/middleware/summarization/TriggerClause)

`TriggerClause`

- `fraction` (float): Fraction of model’s context size to keep (0-1)
- `tokens` (int): Absolute token count to keep
- `messages` (int): Number of recent messages to keep

[for more information.](https://reference.langchain.com/python/langchain/agents/middleware/summarization/ContextSize)

`ContextSize{messages}` placeholder where conversation history will be inserted.

**Deprecated:**Use

`trigger: ("tokens", value)` instead. Token threshold for triggering summarization.

### Full example

Full example

**Trigger conditions**control when summarization runs:

- A single threshold triggers when that threshold is met
- A trigger clause with multiple thresholds triggers only when all thresholds are met (AND logic)
- A list of trigger conditions triggers when any item is met (OR logic)
- Each threshold can use `fraction` (of model’s context size), `tokens` (absolute count), or `messages` (message count)

**Keep condition**control how much context to preserve (specify exactly one):

- `fraction` - Fraction of model’s context size to keep
- `tokens` - Absolute token count to keep
- `messages` - Number of recent messages to keep

### Human-in-the-loop

Pause agent execution for human approval, editing, or rejection of tool calls before they execute.

[Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)is useful for the following:

- High-stakes operations requiring human approval (e.g. database writes, financial transactions).
- Compliance workflows where human oversight is mandatory.
- Long-running conversations where human feedback guides the agent.

**API reference:**

[The middleware pauses once per model turn by default. Set](https://reference.langchain.com/python/langchain/agents/middleware/human_in_the_loop/HumanInTheLoopMiddleware)

`HumanInTheLoopMiddlewareinterrupt_mode="per_call"` to pause once per tool call, with each interrupt answered by its ID. See

[Set the interrupt mode](https://docs.langchain.com/oss/python/langchain/human-in-the-loop#set-the-interrupt-mode).

[video guide](https://www.youtube.com/watch?v=SpfT6-YAVPk)demonstrating Human-in-the-loop middleware behavior.

### Model call limit

Limit the number of model calls to prevent infinite loops or excessive costs. Model call limit is useful for the following:

- Preventing runaway agents from making too many API calls.
- Enforcing cost controls on production deployments.
- Testing agent behavior within specific call budgets.

**API reference:**

`ModelCallLimitMiddleware`

[video guide](https://www.youtube.com/watch?v=nJEER0uaNkE)demonstrating Model Call Limit middleware behavior.

### Configuration options

Configuration options

### Tool call limit

Control agent execution by limiting the number of tool calls, either globally across all tools or for specific tools. Tool call limits are useful for the following:

- Preventing excessive calls to expensive external APIs.
- Limiting web searches or database queries.
- Enforcing rate limits on specific tool usage.
- Protecting against runaway agent loops.

**API reference:**

`ToolCallLimitMiddleware`

[video guide](https://www.youtube.com/watch?v=6gYlaJJ8t0w)demonstrating Tool Call Limit middleware behavior.

### Configuration options

Configuration options

`None` means no thread limit.`None` means no run limit.

**Note:**At least one of

`thread_limit` or `run_limit` must be specified.

- `'continue'` (default) - Block exceeded tool calls with error messages, let other tools and the model continue. The model decides when to end based on the error messages.
- `'error'` - Raise a `ToolCallLimitExceededError` exception, stopping execution immediately
- `'end'` - Stop execution immediately with a `ToolMessage` and AI message for the exceeded tool call. Only works when limiting a single tool; raises `NotImplementedError` if other tools have pending calls.

### Full example

Full example

- **Thread limit** - Max calls across all runs in a conversation (requires checkpointer)
- **Run limit** - Max calls per single invocation (resets each turn)

<!--THE END-->

- `'continue'` (default) - Block exceeded calls with error messages, agent continues
- `'error'` - Raise exception immediately
- `'end'` - Stop with ToolMessage + AI message (single-tool scenarios only)

### PII detection

Detect and handle Personally Identifiable Information (PII) in conversations using configurable strategies. PII detection is useful for the following:

- Healthcare and financial applications with compliance requirements.
- Customer service agents that need to sanitize logs.
- Any application handling sensitive user data.

`apply_to_output=True`, `PIIMiddleware` checks the last AI message after each model call and applies the strategy to it in the agent state, so the final result and later model calls see the redacted text. Output from `stream()` is not redacted: the model’s tokens in the `messages` stream mode, the model step’s entry in the `updates` stream mode, and the `values` snapshot taken before the check still contain the original text.

**API reference:**

`PIIMiddleware`

#### Custom PII types

You can create custom PII types by providing a `detector` parameter. This allows you to detect patterns specific to your use case beyond the built-in types.

**Three ways to create custom detectors:**

1. **Regex pattern string** - Simple pattern matching
2. **Custom function** - Complex detection logic with validation

**Custom detector function signature:**The detector function must accept a string (content) and return matches: Returns a list of

`PIIMatch` objects:

### Configuration options

Configuration options

`email`, `credit_card`, `ip`, `mac_address`, `url`) or a custom type name.

- `'block'` - Raise exception when detected
- `'redact'` - Replace with `[REDACTED_{PII_TYPE}]`
- `'mask'` - Partially mask (e.g., `****-****-****-1234`)
- `'hash'` - Replace with deterministic hash

`stream()`.

### To-do list

Equip agents with task planning and tracking capabilities for complex multi-step tasks. To-do lists are useful for the following:

- Complex multi-step tasks requiring coordination across multiple tools.
- Long-running operations where progress visibility is important.

`write_todos` tool and system prompts to guide effective task planning.

**API reference:**

`TodoListMiddleware`

[video guide](https://www.youtube.com/watch?v=yTWocbVKQxw)demonstrating To-do List middleware behavior.

### Configuration options

Configuration options

### LLM tool selector

Use an LLM to intelligently select relevant tools before calling the main model. LLM tool selectors are useful for the following:

- Agents with many tools (10+) where most aren’t relevant per query.
- Reducing token usage by filtering irrelevant tools.
- Improving model focus and accuracy.

**API reference:**

`LLMToolSelectorMiddleware`

### Configuration options

Configuration options

`'openai:gpt-5.4-mini'`) or a `BaseChatModel` instance. See

[for more information.Defaults to the agent’s main model.](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_modeltools` list). Must be `>= 0`.`max_retries` is exhausted and the response is still malformed:

- `'error'`: Raise a `ValueError`.
- `'none'`: Select no tools.
- `'all'`: Select every available tool.
- A list of tool names to fall back to.
- A callable that takes the last (malformed) response and returns the tool names to use.

`max_tools`.

### Model router

`ModelRouterMiddleware` is in beta and requires `langchain>=1.5.0`. Its API may change without notice.`ModelChoice` entries based on the latest human message, then uses that model for every model call in the run. The answer is stored in agent state as `model_route`.

### Configuration options

Configuration options

`ModelChoice` with two fields:

- `model` (`str | BaseChatModel`): A model identifier string accepted by [`init_chat_model`](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model) or a `BaseChatModel` instance. An instance is used as is.
- `criteria`: A description of the tasks the model suits. Can be a string or any other JSON-compatible value.

`ValueError` if the agent state has none.

### Auto mode

`AutoModeMiddleware` is in beta and requires `langchain>=1.5.0`. Its API may change without notice.`0.5` or higher return an error `ToolMessage` instead of running. Tools you do not list run without classification. Auto mode blocks calls; to have a person approve them, use

[Human-in-the-loop](#human-in-the-loop).

### Configuration options

Configuration options

`BaseTool` instances to classify before they run. Tools not listed run without classification. Must contain at least one tool.`id`, `name`, and `args`), the tool description, and up to the 30 most recent messages. If it raises an error, the error propagates and the tool does not run.

### Tool search

`ToolSearchMiddleware` lets the model discover tools on demand instead of receiving every tool schema up front. Use it when an agent has a large tool catalog but needs only a few tools for each request. `langchain>=1.6.0`. The middleware is in beta.

**API reference:**

[Pass tool names or instances in](https://reference.langchain.com/python/langchain/agents/middleware/tool_search/ToolSearchMiddleware)

`ToolSearchMiddlewaresearchable_tools`, or mark tools with `extras={"defer_loading": True}`. Tools you do not defer remain available to the model. By default, `tool_search` returns up to five keyword matches. The model can call matching tools directly on subsequent model calls. `BM25ToolRetriever`. See examples below for semantic tool search, use with a code interpreter, and runtime determination of searchable tools (e.g., by user).

### Semantic tool search

Semantic tool search

`EmbeddingToolRetriever` as `retriever`. Configure it with an embeddings model or a vector store. The default in-memory store requires NumPy. Do not pass a retriever in native mode.This example passes an explicit `InMemoryVectorStore` backed by OpenAI embeddings. Install `langchain-openai` and `numpy`. Use this middleware in the first example to search for `lookup_order`.

### Provider tool search

Provider tool search

`ValueError`.

[, set](https://reference.langchain.com/python/langchain/agents/middleware/provider_tool_search/ProviderToolSearchMiddleware)

`ProviderToolSearchMiddlewareloading="native"` on `ToolSearchMiddleware` to keep provider-side search. Keep your `searchable_tools` list or existing `defer_loading` flags. Native mode does not translate search history when switching between providers.These examples use the `lookup_order` tool defined above. Install `langchain-openai` or `langchain-anthropic` for the provider you use.

### Build a custom tool retriever

Build a custom tool retriever

`ToolRetriever` to control how client-side search ranks and filters tools. The middleware passes your `retrieve` method the query, the current searchable catalog, and the tool runtime. Return `SearchHit` objects in best-first order. Each hit contains a tool from the catalog and an optional score.This example matches an exact tool name, ignoring case: `async def aretrieve` with the same arguments and return type. Otherwise, the async agent runs `retrieve` in an executor.

### Run discovered tools in a code interpreter

Run discovered tools in a code interpreter

`loading=None` when the model should run discovered tools from code. Install `langchain-quickjs` and place `CodeInterpreterMiddleware` before `ToolSearchMiddleware` so the interpreter sees the tools before search hides them from the model. Add the tool to the `ptc` allowlist and mark it with `defer_loading`. The flag keeps the tool schema out of the interpreter prompt without removing the tool from the interpreter. `tool_search` returns the schema, the model can run `await tools.lookupOrder({ order_id: "123" })` in `eval`.

### Choose searchable tools at runtime

Choose searchable tools at runtime

`searchable_tools(state, runtime)` callable to define the catalog for each request. Its return value replaces the catalog built from deferral flags. In this example, a context setting controls whether the `lookup_order` tool from the first example is deferred or visible up front. `ainvoke`, if the callable is async. Deferring a tool does not restrict access. To enforce who can run a tool, use a

[tool-call hook](https://docs.langchain.com/oss/python/langchain/middleware/custom#wrap-style-hooks).

### Shell tool

Expose a persistent shell session to agents for command execution. Shell tool middleware is useful for the following:

- Agents that need to execute system commands
- Development and deployment automation tasks
- Testing and validation workflows
- File system operations and script execution

**Limitation**: Persistent shell sessions do not currently work with interrupts (human-in-the-loop). We anticipate adding support for this in the future.

**API reference:**

`ShellToolMiddleware`

### Configuration options

Configuration options

- `HostExecutionPolicy` - Full host access (default); best for trusted environments where the agent already runs inside a container or VM
- `DockerExecutionPolicy` - Launches a separate Docker container for each agent run, providing harder isolation
- `CodexSandboxExecutionPolicy` - Reuses the Codex CLI sandbox for additional syscall/filesystem restrictions

`/bin/bash`.

### Full example

Full example

**Execution policies:**

- `HostExecutionPolicy` (default) - Native execution with full host access
- `DockerExecutionPolicy` - Isolated Docker container execution
- `CodexSandboxExecutionPolicy` - Sandboxed execution via Codex CLI

### Filesystem middleware

Context engineering is a main challenge in building effective agents. This is particularly difficult when using tools that return variable-length results (for example, `web_search` and RAG), as long tool results can quickly fill your context window. `FilesystemMiddleware` from

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)provides four tools for interacting with both short-term and long-term memory:

- `ls`: List the files in the filesystem
- `read_file`: Read an entire file or a certain number of lines from a file
- `write_file`: Write a new file to the filesystem
- `edit_file`: Edit an existing file in the filesystem

#### Short-term vs. long-term filesystem

By default, these tools write to a local “filesystem” in your graph state. To enable persistent storage across threads, configure a `CompositeBackend` that routes specific paths (like `/memories/`) to a `StoreBackend`. `CompositeBackend` with a `StoreBackend` for `/memories/`, any files prefixed with

**/memories/**are saved to persistent storage and survive across different threads. Files without this prefix remain in ephemeral state storage.

### Subagent

Handing off tasks to subagents isolates context, keeping the main (supervisor) agent’s context window clean while still going deep on a task. The subagents middleware from

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)allows you to supply subagents through a

`task` tool.

**name**,

**description**,

**model**, and

**tools**. You can also set a

**system prompt**and additional

**middleware**. This can be particularly useful when you want to give the subagent an additional state key to share with the main agent. For more complex use cases, you can also provide your own prebuilt LangGraph graph as a subagent.

`SubAgentMiddleware` exposes only the subagents you provide. Configure each subagent’s model and tools in its specification. Use `create_deep_agent` to include the default `general-purpose` subagent and the default Deep Agents middleware stack.

### Rubric grading

`RubricMiddleware` requires `deepagents>=0.6.5`.`RubricMiddleware` lets you declare

*what done looks like*as a rubric and have the agent self-evaluate and iterate until the rubric is satisfied or a maximum iteration cap is hit.

**API reference:**

`RubricMiddleware`

[Grading rubrics](https://docs.langchain.com/oss/python/deepagents/rubric).

### File search

Provide Glob and Grep search tools over a filesystem. File search middleware is useful for the following:

- Code exploration and analysis
- Finding files by name patterns
- Searching code content with regex
- Large codebases where file discovery is needed

**API reference:**

`FilesystemFileSearchMiddleware`

### Configuration options

Configuration options

### Full example

Full example

**Glob tool**- Fast file pattern matching:

- Supports patterns like `**/*.py`, `src/**/*.ts`
- Returns matching file paths sorted by modification time

**Grep tool**- Content search with regex:

- Full regex syntax support
- Filter by file patterns with `include` parameter
- Three output modes: `files_with_matches`, `content`, `count`

### Context editing

Manage conversation context by clearing older tool call outputs when token limits are reached, while preserving recent results. This helps keep context windows manageable in long conversations with many tool calls. Context editing is useful for the following:

- Long conversations with many tool calls that exceed token limits
- Reducing token costs by removing older tool outputs that are no longer relevant
- Maintaining only the most recent N tool results in context

**API reference:**

[,](https://reference.langchain.com/python/langchain/agents/middleware/context_editing/ContextEditingMiddleware)

`ContextEditingMiddlewareClearToolUsesEdit`

### Configuration options

Configuration options

[strategies to apply](https://reference.langchain.com/python/langchain/agents/middleware/context_editing/ContextEdit)

`ContextEdit`[options:](https://reference.langchain.com/python/langchain/agents/middleware/context_editing/ClearToolUsesEdit)`ClearToolUsesEditTrue`, tool call arguments are replaced with empty objects.

### Full example

Full example

`ClearToolUsesEdit`, which clears older tool results while preserving recent ones.

**How it works:**

1. Monitor token count in conversation
2. When threshold is reached, clear older tool outputs
3. Keep most recent N tool results
4. Optionally preserve tool call arguments for context

### LLM tool emulator

Emulate tool execution using an LLM for testing purposes, replacing actual tool calls with AI-generated responses. LLM tool emulators are useful for the following:

- Testing agent behavior without executing real tools.
- Developing agents when external tools are unavailable or expensive.
- Prototyping agent workflows before implementing actual tools.

**API reference:**

`LLMToolEmulator`

### Configuration options

Configuration options

`None` (default), ALL tools will be emulated. If empty list `[]`, no tools will be emulated. If array with tool names/instances, only those tools will be emulated.`'google_genai:gemini-4-hydrogen'`) or a `BaseChatModel` instance. Defaults to the agent’s model if not specified. See

[for more information.](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_model`

### Full example

Full example

## Provider-specific middleware

These middleware are optimized for specific LLM providers. See each provider’s documentation for full details and examples.

## Anthropic

## AWS

## OpenAI

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.