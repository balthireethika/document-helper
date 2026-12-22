SOURCE_URL: https://docs.langchain.com/oss/python/langchain/models

[LLMs](https://en.wikipedia.org/wiki/Large_language_model)are powerful AI tools that can interpret and generate text like humans. They’re versatile enough to write content, translate languages, summarize, and answer questions without needing specialized training for each task. In addition to text generation, many models support:

- [Tool calling](#tool-calling) - calling external tools (like databases queries or API calls) and use results in their responses.
- [Structured output](#structured-output) - where the model’s response is constrained to follow a defined format.
- [Multimodality](#multimodal) - process and return data other than text, such as images, audio, and video.
- [Reasoning](#reasoning) - models perform multi-step reasoning to arrive at a conclusion.

[agents](https://docs.langchain.com/oss/python/langchain/agents). They drive the agent’s decision-making process, determining which tools to call, how to interpret results, and when to provide a final answer. The quality and capabilities of the model you choose directly impact your agent’s baseline reliability and performance. Different models excel at different tasks - some are better at following complex instructions, others at structured reasoning, and some support larger context windows for handling more information. LangChain’s standard model interfaces give you access to many different provider integrations, which makes it easy to experiment with and switch between models to find the best fit for your use case. For provider-specific integration information and capabilities, see the provider’s

[chat model page](https://docs.langchain.com/oss/python/integrations/chat).

## Basic usage

Models can be utilized in two ways:

1. **With agents** - Models can be dynamically specified when creating an [agent](https://docs.langchain.com/oss/python/langchain/agents#model).
2. **Standalone** - Models can be called directly (outside of the agent loop) for tasks like text generation, classification, or extraction without the need for an agent framework.

### Initialize a model

Use

[to initialize a standalone chat model from a provider that the factory supports:](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_model`

- OpenAI
- Anthropic
- Azure
- Google Gemini
- AWS Bedrock
- HuggingFace
- OpenRouter
- Vercel AI Gateway

[for more detail, including information on how to pass model](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_model`

[parameters](#parameters).

### Supported providers and models

LangChain supports all major model providers through dedicated integration packages. Each provider package implements the same standard interface, so you can swap providers without rewriting application logic. New model names work immediately — no LangChain update required — because provider packages pass model names directly to the provider’s API. Browse the

[full list of supported providers](https://docs.langchain.com/oss/python/integrations/providers/overview), or see

[Providers and models](https://docs.langchain.com/oss/python/concepts/providers-and-models)for a conceptual overview of how providers, packages, and model names work together in LangChain.

### Key methods

## Invoke

The model takes messages as input and outputs messages after generating a complete response.

## Stream

Invoke the model, but stream the output as it is generated in real-time.

## Batch

Send multiple requests to a model in a batch for more efficient processing.

In addition to chat models, LangChain provides support for other adjacent technologies, such as embedding models and vector stores. See the

[integrations page](https://docs.langchain.com/oss/python/integrations/providers/overview)for details.

## Parameters

A chat model takes parameters that can be used to configure its behavior. The full set of supported parameters varies by model and provider, but standard ones include:

The name or identifier of the specific model you want to use with a provider. You can also specify both the model and its provider in a single argument using the ’:’ format, for example, ‘openai:o1’.

The key required for authenticating with the model’s provider. This is usually issued when you sign up for access to the model. Often accessed by setting an .

Controls the randomness of the model’s output. A higher number makes responses more creative; lower ones make them more deterministic.

Limits the total number of in the response, effectively controlling how long the output can be.

The maximum time (in seconds) to wait for a response from the model before canceling the request.

The maximum number of attempts the system will make to resend a request if it fails due to issues like network timeouts or rate limits. Retries use exponential backoff with jitter. Network errors, rate limits (429), and server errors (5xx) are retried automatically. Client errors such as 401 (unauthorized) or 404 are not retried. For long-running

[agent](https://docs.langchain.com/oss/python/deepagents/overview)tasks on unreliable networks, consider increasing this to 10–15.

[, pass these parameters as inline :](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_model`

Initialize using model parameters

### Connection resilience

Most LangChain chat model integrations automatically retry failed API requests with exponential backoff. They retry network errors, rate limits (429), and server errors (5xx). Client errors like 401 (unauthorized) or 404 are not retried. How many times a model retries by default depends on its integration. For example, `ChatOpenAI` and `ChatAnthropic` retry up to

**2 times**,

`ChatGoogleGenerativeAI` up to

**6 times**, and

`ChatOllama` does not retry. You can adjust `max_retries` and `timeout` when creating a model, then pass that instance to `create_agent`, `create_deep_agent`, or call it standalone:

Each chat model integration may have additional params used to control provider-specific functionality.For example,

[has](https://reference.langchain.com/python/langchain-openai/chat_models/base/ChatOpenAI)`ChatOpenAIuse_responses_api` to dictate whether to use the OpenAI Responses or Completions API.To find all the parameters supported by a given chat model, head to the [chat model integrations](https://docs.langchain.com/oss/python/integrations/chat)page.

## Invocation

A chat model must be invoked to generate an output. There are three primary invocation methods, each suited to different use cases.

### Invoke

The most straightforward way to call a model is to use

[with a single message or a list of messages.](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/invoke)

`invoke()`

Single message

[messages](https://docs.langchain.com/oss/python/langchain/messages)guide for more detail on roles, types, and content.

Dictionary format

Message objects

If the return type of your invocation is a string, ensure that you are using a chat model as opposed to an LLM. Legacy, text-completion LLMs return strings directly. LangChain chat models are prefixed with “Chat”, e.g.,

[(/oss/integrations/chat/openai).](https://reference.langchain.com/python/langchain-openai/chat_models/base/ChatOpenAI)`ChatOpenAI`

### Stream

Most models can stream their output content while it is being generated. By displaying output progressively, streaming significantly improves user experience, particularly for longer responses. Calling

[returns an that yields output chunks as they are produced. You can use a loop to process each chunk in real-time:](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/stream)

`stream()`

[, which returns a single](#invoke)

`invoke()`

[after the model has finished generating its full response,](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)

`AIMessagestream()` returns multiple

[objects, each containing a portion of the output text. Importantly, each chunk in a stream is designed to be gathered into a full message via summation:](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessageChunk)

`AIMessageChunk`

Construct an AIMessage

[—for example, it can be aggregated into a message history and passed back to the model as conversational context.](#invoke)

`invoke()`

### Advanced streaming topics

Advanced streaming topics

### Streaming events

Streaming events

LangChain chat models can also stream semantic events using

`astream_events()`.This simplifies filtering based on event types and other metadata, and will aggregate the full message in the background. See below for an example.

### "Auto-streaming" chat models

"Auto-streaming" chat models

LangChain simplifies streaming from chat models by automatically enabling streaming mode in certain cases, even when you’re not explicitly calling the streaming methods. This is particularly useful when you use the non-streaming invoke method but still want to stream the entire application, including intermediate results from the chat model.In When you

[LangGraph agents](https://docs.langchain.com/oss/python/langchain/agents), for example, you can call`model.invoke()` within nodes, but LangChain will automatically delegate to streaming if running in a streaming mode.

#### How it works

When you `invoke()` a chat model, LangChain will automatically switch to an internal streaming mode if it detects that you are trying to stream the overall application. The result of the invocation will be the same as far as the code that was using invoke is concerned; however, while the chat model is being streamed, LangChain will take care of invoking [events in LangChain’s callback system.Callback events allow LangGraph](https://reference.langchain.com/python/langchain-core/callbacks/base/AsyncCallbackHandler/on_llm_new_token)`on_llm_new_tokenstream()` and `astream_events()` to surface the chat model’s output in real-time.

### Batch

Batching a collection of independent requests to a model can significantly improve performance and reduce costs, as the processing can be done in parallel:

Batch

[will only return the final output for the entire batch. If you want to receive the output for each individual input as it finishes generating, you can stream results with](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch)

`batch()`

[:](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch_as_completed)

`batch_as_completed()`

Yield batch responses upon completion

When using

[, results may arrive out of order. Each includes the input index for matching to reconstruct the original order as needed.](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch_as_completed)`batch_as_completed()`

[reference](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch).

## Tool calling

Models can request to call tools that perform tasks such as fetching data from a database, searching the web, or running code. Tools are pairings of:

1. A schema, including the name of the tool, a description, and/or argument definitions (often a JSON schema)
2. A function or to execute.

You may hear the term “function calling”. We use this interchangeably with “tool calling”.

[. In subsequent invocations, the model can choose to call any of the bound tools as needed. Some model providers offer that can be enabled via model or invocation parameters (e.g.](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/bind_tools)

`bind_tools`

[,](https://docs.langchain.com/oss/python/integrations/chat/openai)

`ChatOpenAI`

[). Check the respective](https://docs.langchain.com/oss/python/integrations/chat/anthropic)

`ChatAnthropic`

[provider reference](https://docs.langchain.com/oss/python/integrations/providers/overview)for details.

Binding user tools

**request**to execute a tool. When using a model separately from an

[agent](https://docs.langchain.com/oss/python/langchain/agents), it is up to you to execute the requested tool and return the result back to the model for use in subsequent reasoning. When using an

[agent](https://docs.langchain.com/oss/python/langchain/agents), the agent loop will handle the tool execution loop for you. Below, we show some common ways you can use tool calling.

### Tool execution loop

Tool execution loop

When a model returns tool calls, you need to execute the tools and pass the results back to the model. This creates a conversation loop where the model can use tool results to generate its final response. LangChain includes Each

[agent](https://docs.langchain.com/oss/python/langchain/agents)abstractions that handle this orchestration for you.Here’s a simple example of how to do this:

Tool execution loop

[returned by the tool includes a](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)`ToolMessagetool_call_id` that matches the original tool call, helping the model correlate results with requests.

### Forcing tool calls

Forcing tool calls

By default, the model has the freedom to choose which bound tool to use based on the user’s input. However, you might want to force choosing a tool, ensuring the model uses either a particular tool or

**any**tool from a given list:

### Parallel tool calls

Parallel tool calls

Many models support calling multiple tools in parallel when appropriate. This allows the model to gather information from different sources simultaneously. The model intelligently determines when parallel execution is appropriate based on the independence of the requested operations.

Parallel tool calls

### Streaming tool calls

Streaming tool calls

When streaming responses, tool calls are progressively built through You can accumulate chunks to build complete tool calls:

[. This allows you to see tool calls as they’re being generated rather than waiting for the complete response.](https://reference.langchain.com/python/langchain-core/messages/tool/ToolCallChunk)`ToolCallChunk`

Streaming tool calls

Accumulate tool calls

## Structured output

Models can be requested to provide their response in a format matching a given schema. This is useful for ensuring the output can be easily parsed and used in subsequent processing. LangChain supports multiple schema types and methods for enforcing structured output.

- Pydantic
- TypedDict
- JSON Schema

[Pydantic models](https://docs.pydantic.dev/latest/concepts/models/#basic-model-usage)provide the richest feature set with field validation, descriptions, and nested structures.

**Key considerations for structured output**

- **Method parameter**: Some providers support different methods for structured output:
  
  - `'json_schema'`: Uses dedicated structured output features offered by the provider.
  - `'function_calling'`: Derives structured output by forcing a [tool call](#tool-calling) that follows the given schema.
  - `'json_mode'`: A precursor to `'json_schema'` offered by some providers. Generates valid JSON, but the schema must be described in the prompt.
- **Include raw**: Set `include_raw=True` to get both the parsed output and the raw AI message.
- **Validation**: Pydantic models provide automatic validation. `TypedDict` and JSON Schema require manual validation.
- **Refusals**: If the model refuses, structured output raises `ModelRefusalError`. See [Handle a model refusal](#handle-a-model-refusal) and [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output#model-refusal).

[provider’s integration page](https://docs.langchain.com/oss/python/integrations/providers/overview)for supported methods and configuration options.

### Example: Message output alongside parsed structure

Example: Message output alongside parsed structure

It can be useful to return the raw

[object alongside the parsed representation to access response metadata such as](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)`AIMessage`[token counts](#token-usage). To do this, set[when calling](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/with_structured_output)`include_raw=True`[:](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/with_structured_output)`with_structured_output`

### Example: Nested structures

Example: Nested structures

Schemas can be nested:

### Handle a model refusal

Providers report a refusal, such as a safety-policy refusal, as a successful response rather than an error. A plain model call returns the message with a

[.](https://docs.langchain.com/oss/python/langchain/messages#content-block-reference)

`refusal` content block`with_structured_output` raises

[from](https://reference.langchain.com/python/langchain-core/exceptions/ModelRefusalError)

`ModelRefusalErrorlangchain_core.exceptions` instead of a parsing error. The error’s `raw_message` holds the refused response. The message’s `response_metadata["normalized_finish_reason"]` is `"refusal"`; see

[Finish reason](https://docs.langchain.com/oss/python/langchain/messages#finish-reason).

`include_raw=True`, `with_structured_output` returns the error as `parsing_error` instead of raising it: `response_format` in `create_agent` raises `ModelRefusalError` when you add

[; see](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-refusal)

`ModelRefusalMiddleware`

[Structured output](https://docs.langchain.com/oss/python/langchain/structured-output#model-refusal)and

[Handle a refusal](https://docs.langchain.com/oss/python/langchain/middleware/built-in#handle-a-refusal).

Refusal handling requires

`langchain-core>=1.7.5`, and `langchain-google-genai>=4.4.3` for Gemini. If you upgrade `langchain-core` to 1.7.5 or later, also upgrade to `langchain-openai>=1.7.4`. Earlier versions raise a generic `ValueError` instead of `OpenAIRefusalError` for Responses API structured output refusals.

## Advanced topics

### Model profiles

LangChain chat models can expose a dictionary of supported features and capabilities through a `profile` attribute:

[API reference](https://reference.langchain.com/python/langchain-core/language_models/model_profile/ModelProfile). Much of the model profile data is powered by the

[models.dev](https://github.com/sst/models.dev)project, an open source initiative that provides model capability data. These data are augmented with additional fields for purposes of use with LangChain. These augmentations are kept aligned with the upstream project as it evolves. Model profile data allow applications to work around model capabilities dynamically. For example:

1. [Summarization middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in#summarization) can trigger summarization based on a model’s context window size.
2. [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) strategies in `create_agent` can be inferred automatically (e.g., by checking support for native structured output features).
3. Model inputs can be gated based on supported [modalities](#multimodal) and maximum input tokens.
4. [Deep Agents Code](https://docs.langchain.com/oss/deepagents/code) filters the [interactive model switcher](https://docs.langchain.com/oss/deepagents/code/providers#which-models-appear-in-the-switcher) to models whose profiles report `tool_calling` support and text I/O, and displays context window sizes and capability flags in the selector detail view.

### Updating or overwriting profile data

Updating or overwriting profile data

Model profile data can be changed if it is missing, stale, or incorrect. The This command:

**Option 1 (quick fix)**You can instantiate a chat model with any valid profile:`profile` is also a regular `dict` and can be updated in place. If the model instance is shared, consider using `model_copy` to avoid mutating shared state. **Option 2 (fix data upstream)**The primary source for the data is the[models.dev](https://models.dev/)project. This data is merged with additional fields and overrides in LangChain[integration packages](https://docs.langchain.com/oss/python/integrations/providers/overview)and are shipped with those packages.Model profile data can be updated through the following process:

1. (If needed) update the source data at [models.dev](https://models.dev/) through a pull request to its [repository on GitHub](https://github.com/sst/models.dev).
2. (If needed) update additional fields and overrides in `langchain_` through a pull request to the LangChain /data/profile\_augmentations.toml[integration package](https://docs.langchain.com/oss/python/integrations/providers/overview)\`.
3. Use the [`langchain-model-profiles`](https://pypi.org/project/langchain-model-profiles/) CLI tool to pull the latest data from [models.dev](https://models.dev/), merge in the augmentations and update the profile data:

<!--THE END-->

- Downloads the latest data for from models.dev
- Merges augmentations from `profile_augmentations.toml` in
- Writes merged profiles to `_profiles.py` in

[in the](https://github.com/langchain-ai/langchain/tree/master/libs/partners/anthropic)`libs/partners/anthropic`[LangChain monorepo](https://github.com/langchain-ai/langchain):

### Multimodal

Certain models can process and return non-textual data such as images, audio, and video. You can pass non-textual data to a model by providing

[content blocks](https://docs.langchain.com/oss/python/langchain/messages#message-content). See the

[multimodal section](https://docs.langchain.com/oss/python/langchain/messages#multimodal)of the messages guide for details. can return multimodal data as part of their response. If invoked to do so, the resulting

[will have content blocks with multimodal types.](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)

`AIMessage`

Multimodal output

[integrations page](https://docs.langchain.com/oss/python/integrations/providers/overview)for details on specific providers.

### Reasoning

Many models are capable of performing multi-step reasoning to arrive at a conclusion. This involves breaking down complex problems into smaller, more manageable steps.

**If supported by the underlying model,**you can surface this reasoning process to better understand how the model arrived at its final answer.

`'low'` or `'high'`) or integer token budgets. `reasoning_effort` as a standard parameter requires `langchain-core>=1.5.2`, plus the corresponding partner package version: `langchain-anthropic>=1.5.3`, `langchain-openai>=1.4.1`, `langchain-fireworks>=1.5.2`, `langchain-xai>=1.3.0`, `langchain-google-genai>=4.3.1`, or `langchain-aws>=1.7.0`.

[,](https://reference.langchain.com/python/langchain-openai/chat_models/base/ChatOpenAI)

`ChatOpenAI`

[,](https://reference.langchain.com/python/langchain-anthropic/chat_models/ChatAnthropic)

`ChatAnthropic`

[,](https://reference.langchain.com/python/langchain-fireworks/chat_models/ChatFireworks)

`ChatFireworks`

[,](https://reference.langchain.com/python/langchain-xai/chat_models/ChatXAI)

`ChatXAI`

[, and](https://reference.langchain.com/python/langchain-google-genai/chat_models/ChatGoogleGenerativeAI)

`ChatGoogleGenerativeAI`

[support a standard](https://reference.langchain.com/python/langchain-aws/chat_models/bedrock_converse/ChatBedrockConverse)

`ChatBedrockConversereasoning_effort` parameter. Like `temperature`, it can be set at model construction or per invocation, and each provider translates it into its own API format:

[profile](#model-profiles)for the levels it supports and its default:

`reasoning_effort` (for example, `ChatAnthropic` accepts `effort` and `ChatGoogleGenerativeAI` accepts `thinking_level`). See the

[chat model integrations](https://docs.langchain.com/oss/python/integrations/chat)page for provider-specific detail. For details, see the

[integrations page](https://docs.langchain.com/oss/python/integrations/providers/overview)or

[reference](https://reference.langchain.com/python/integrations/)for your respective chat model.

### Local models

LangChain supports running models locally on your own hardware. This is useful for scenarios where either data privacy is critical, you want to invoke a custom model, or when you want to avoid the costs incurred when using a cloud-based model.

[Ollama](https://docs.langchain.com/oss/python/integrations/chat/ollama)is one of the easiest ways to run chat and embedding models locally.

### Prompt caching

Many providers offer prompt caching features to reduce latency and cost on repeat processing of the same tokens. You can engage caching at three levels:

- **Implicit provider caching:** providers automatically pass on cost savings if a request hits a cache, with no configuration required. Examples: [OpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) and [Gemini](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai).
- **Provider-level explicit controls:** providers let you manually indicate cache points for greater control or to guarantee cost savings. These mirror the underlying provider/API behavior. Examples:
  
  - [`ChatOpenAI`](https://reference.langchain.com/python/langchain-openai/chat_models/base/ChatOpenAI) (via `prompt_cache_key`)
  - Anthropic content-block [`cache_control`](https://docs.langchain.com/oss/python/integrations/chat/anthropic#prompt-caching)
  - [Gemini](https://reference.langchain.com/python/langchain-google-genai).
  - AWS Bedrock [`cachePoint`](https://docs.langchain.com/oss/python/integrations/chat/bedrock#prompt-caching) blocks
- **LangChain middleware:** for agents, middleware lets LangChain optimize caching of stable system prompt and tool content. Examples:
  
  - Anthropic’s [`AnthropicPromptCachingMiddleware`](https://docs.langchain.com/oss/python/integrations/middleware/anthropic#prompt-caching)
  - AWS Bedrock’s [`BedrockPromptCachingMiddleware`](https://docs.langchain.com/oss/python/integrations/middleware/aws#prompt-caching)
- Anthropic’s

[usage metadata](https://docs.langchain.com/oss/python/langchain/messages#token-usage)of the model response.

### Server-side tool use

Some providers support server-side

[tool-calling](#tool-calling)loops: models can interact with web search, code interpreters, and other tools and analyze the results in a single conversational turn. If a model invokes a tool server-side, the content of the response message will include content representing the invocation and result of the tool. Accessing the

[content blocks](https://docs.langchain.com/oss/python/langchain/messages#standard-content-blocks)of the response will return the server-side tool calls and results in a provider-agnostic format:

Invoke with server-side tool use

Result

[ToolMessage](https://docs.langchain.com/oss/python/langchain/messages#tool-message)objects that need to be passed in as in client-side

[tool-calling](#tool-calling). See the

[integration page](https://docs.langchain.com/oss/python/integrations/chat)for your given provider for available tools and usage details.

### Model exceptions

Major integration packages raise standard exception types from `langchain_core.exceptions` for common model failures such as authentication errors, rate limits, and timeouts. These exceptions inherit from both the LangChain base type and the provider SDK’s own exception type, so you can catch either one: `is_retryable` attribute that

[retry middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-retry)respects by default.

### Exception types

Exception types

- [`ModelAuthenticationError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelAuthenticationError) — missing, invalid, or expired API key (not retryable)
- [`ModelPermissionDeniedError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelPermissionDeniedError) — credentials lack permission (not retryable)
- [`ModelInvalidRequestError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelInvalidRequestError) — provider rejects the request (not retryable)
- [`ModelNotFoundError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelNotFoundError) — requested model not found (not retryable)
- [`ModelRateLimitError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelRateLimitError) — provider rate limit exceeded (retryable)
- [`ModelAPIError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelAPIError) — provider server failure (retryable)
- [`ModelConnectionError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelConnectionError) — provider cannot be reached (retryable)
- [`ModelTimeoutError`](https://reference.langchain.com/python/langchain-core/exceptions/ModelTimeoutError) — request times out (retryable)
- [`ContextOverflowError`](https://reference.langchain.com/python/langchain-core/exceptions/ContextOverflowError) — input exceeds the model context limit (not retryable)

### Rate limiting

Many chat model providers impose a limit on the number of invocations that can be made in a given time period. If you hit a rate limit, you will typically receive a rate limit error response from the provider, and will need to wait before making more requests. To help manage rate limits, chat model integrations accept a `rate_limiter` parameter that can be provided during initialization to control the rate at which requests are made.

### Initialize and use a rate limiter

Initialize and use a rate limiter

LangChain comes with (an optional) built-in

[. This limiter is thread safe and can be shared by multiple threads in the same process.](https://reference.langchain.com/python/langchain-core/rate_limiters/InMemoryRateLimiter)`InMemoryRateLimiter`

Define a rate limiter

### Base URL and proxy settings

You can configure a custom base URL for providers that implement the OpenAI Chat Completions API.

### Custom base URL

Custom base URL

Many model providers offer OpenAI-compatible APIs (e.g.,

[Together AI](https://www.together.ai/),[vLLM](https://github.com/vllm-project/vllm)). You can use[with these providers by specifying the appropriate](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)`init_chat_modelbase_url` parameter:

When using direct chat model class instantiation, the parameter name may vary by provider. Check the respective

[reference](https://docs.langchain.com/oss/python/integrations/providers/overview)for details.

### HTTP proxy configuration

HTTP proxy configuration

For deployments requiring HTTP proxies, some model integrations support proxy configuration:

Proxy support varies by integration. Check the specific model provider’s

[reference](https://docs.langchain.com/oss/python/integrations/providers/overview)for proxy configuration options.

### Log probabilities

Certain models can be configured to return token-level log probabilities representing the likelihood of a given token by setting the `logprobs` parameter when initializing the model:

### Token usage

A number of model providers return token usage information as part of the invocation response. When available, this information will be included on the

[objects produced by the corresponding model. For more details, see the](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)

`AIMessage`

[messages](https://docs.langchain.com/oss/python/langchain/messages)guide.

Some provider APIs, notably OpenAI and Azure OpenAI chat completions, require users opt-in to receiving token usage data in streaming contexts. See the

[streaming usage metadata](https://docs.langchain.com/oss/python/integrations/chat/openai#streaming-usage-metadata)section of the integration guide for details.

- Callback handler
- Context manager

### Invocation config

When invoking a model, you can pass additional configuration through the `config` parameter using a

[dictionary. This provides run-time control over execution behavior, callbacks, and metadata tracking. Common configuration options include:](https://reference.langchain.com/python/langchain-core/runnables/config/RunnableConfig)

`RunnableConfig`

Invocation with config

- Debugging with [LangSmith](https://docs.langchain.com/langsmith/observability) tracing
- Implementing custom logging or monitoring
- Controlling resource usage in production
- Tracking invocations across complex pipelines

### Key configuration attributes

Key configuration attributes

Labels inherited by all sub-calls for filtering and organization in debugging tools.

Controls the maximum number of parallel calls when using

[or](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch)`batch()`[.](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.batch_as_completed)`batch_as_completed()`

### Configurable models

You can also create a runtime-configurable model by specifying

[. If you don’t specify a model value, then](https://reference.langchain.com/python/langchain_core/language_models/#langchain_core.language_models.chat_models.BaseChatModel.configurable_fields)

`configurable_fields'model'` and `'model_provider'` will be configurable by default.

### Configurable model with default values

Configurable model with default values

We can create a configurable model with default model values, specify which parameters are configurable, and add prefixes to configurable params: See the

[reference for more details on](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)`init_chat_modelconfigurable_fields` and `config_prefix`.

### Using a configurable model declaratively

Using a configurable model declaratively

We can call declarative operations like

`bind_tools`, `with_structured_output`, `with_configurable`, etc. on a configurable model and chain a configurable model in the same way that we would a regularly instantiated chat model object.

### Dynamic model selection

Dynamic models are selected at based on the current and context. This enables sophisticated routing logic and cost optimization. To use a dynamic model, create middleware using the

[decorator that modifies the model in the request:](https://reference.langchain.com/python/langchain/agents/middleware/types/wrap_model_call)

`@wrap_model_call`

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.