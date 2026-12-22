SOURCE_URL: https://docs.langchain.com/oss/python/concepts/providers-and-models

## One API for any model

Every LangChain chat model, regardless of provider, implements the same interface. This means you can:

- **Swap providers** without rewriting application logic
- **Compare models** side-by-side with identical code
- **Use advanced features** like [tool calling](https://docs.langchain.com/oss/python/langchain/tools), [structured output](https://docs.langchain.com/oss/python/langchain/structured-output), and [streaming](https://docs.langchain.com/oss/python/langchain/streaming) across all providers

## What is a provider?

A

**provider**is a company or platform that hosts AI models and exposes them through an API. Examples include OpenAI, Anthropic, Google, and AWS Bedrock. In LangChain, each provider has a dedicated

**integration package**(for example

`langchain-openai`, `langchain-anthropic`) that implements the standard LangChain interface for that provider’s models. This means:

- **Dedicated packages** for each provider with proper versioning and dependency management
- **Provider-specific features** are available when you need them (for example OpenAI’s Responses API, Anthropic’s extended thinking)
- **Automatic API key handling** through environment variables

[integrations page](https://docs.langchain.com/oss/python/integrations/providers/overview).

## Find model names

Each provider supports specific model names that you pass when initializing a chat model. There are two ways to specify a model: `provider:model` format works only with provider keys listed in the

[reference. Installing an integration package does not register a new provider key. For some model names,](https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model)

`init_chat_modelinit_chat_model` infers the provider from the name, such as OpenAI for `gpt-6.1-sol`. If `init_chat_model` does not support your provider, instantiate the chat model class from its integration package. The instance uses the same

[BaseChatModel](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel)interface. You can pass it to

[or use it in an existing chain without changing how you call the model. To find available model names for a provider, refer to the provider’s own documentation. Here are some popular providers:](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

## Use new models immediately

Because LangChain provider packages pass model names directly to the provider’s API, you can use new models the moment a provider releases them (no LangChain update required). Simply pass the new model name:

## Model capabilities

Different providers and models support different features. For a list of the chat model integrations and their capabilities, see the

[chat models integrations page](https://docs.langchain.com/oss/python/integrations/chat).

## Routers and proxies

**Routers**(also called proxies or gateways) give you access to models from multiple providers through a single API and credential. They can simplify billing, let you switch between models without changing integrations, and offer features like automatic fallbacks and load balancing.

- **Access many providers** with a single API key and billing account
- **Switch models dynamically** without managing multiple provider credentials
- **Use fallback models** that automatically retry with a different model if the primary one fails

## OpenAI-compatible endpoints

Many providers offer endpoints compatible with OpenAI’s

[Chat Completions API](https://platform.openai.com/docs/api-reference/chat). You can connect to these using

[with a custom](https://docs.langchain.com/oss/python/integrations/chat/openai)

`ChatOpenAIbase_url`:

## Next steps

## Models guide

Learn how to use models: invoke, stream, batch, tool calling, and more.

## Chat model integrations

Browse all chat model integrations and their capabilities.

## All providers

See the full list of provider packages and integrations.

## Agents

Build agents that use models as their reasoning engine.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.