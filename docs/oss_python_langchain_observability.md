SOURCE_URL: https://docs.langchain.com/oss/python/langchain/observability

[tools](https://docs.langchain.com/oss/python/langchain/tools)they call, what prompts they generate, and how they make decisions. LangChain agents built with

[automatically support tracing through](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[LangSmith](https://docs.langchain.com/langsmith/observability), a platform for capturing, debugging, evaluating, and monitoring agent behavior.

[record every step of your agent’s execution, from the initial user input to the final response, including all tool calls, model interactions, and decision points. This execution data helps you debug issues, evaluate performance across different inputs, and monitor usage patterns in production. This guide shows you how to enable tracing for your LangChain agents and use LangSmith to analyze their execution.](https://docs.langchain.com/langsmith/observability-concepts#traces)

*Traces*

## Prerequisites

Before you begin, ensure you have the following:

- **A LangSmith account**: Sign up (for free) or log in at [smith.langchain.com](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-observability).
- **A LangSmith API key**: Follow the [Create an API key](https://docs.langchain.com/langsmith/create-account-api-key) guide.

## Enable tracing

[Create an agent](https://docs.langchain.com/langsmith/create-an-agent)once before sending traces. Use

[agent addressing](https://docs.langchain.com/langsmith/log-traces-to-agent)to select its identifier and environment. If an integration requires

`project_name`, use the selected environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name`

## Quickstart

No extra code is needed to log a trace to LangSmith. Just run your agent code as you normally would:

## Trace selectively

You may opt to trace specific invocations or parts of your agent using LangSmith’s `tracing_context` context manager:

## Select an agent and environment

Use `LANGSMITH_AGENT_ID` and `LANGSMITH_AGENT_ENVIRONMENT` to select the registered agent and environment. For per-request routing, pass an agent address in code. See

[Log traces to an agent](https://docs.langchain.com/langsmith/log-traces-to-agent). For integrations that require

`project_name`, use the environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name`

## Add metadata to traces

You can annotate your traces with custom metadata and tags: `tracing_context` also accepts tags and metadata for fine-grained control:

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.