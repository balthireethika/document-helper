SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/observability

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-observability)to visualize these execution steps. To use it,

[enable tracing for your agent](https://docs.langchain.com/langsmith/trace-with-langgraph). This enables you to do the following:

## Prerequisites

Before you begin, ensure you have the following:

- **A LangSmith account**: Sign up (for free) or log in at [smith.langchain.com](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-observability).
- **A LangSmith API key**: Follow the [Create an API key](https://docs.langchain.com/langsmith/create-account-api-key) guide.

## Enable tracing

[Create an agent](https://docs.langchain.com/langsmith/create-an-agent)once before sending traces. Use

[agent addressing](https://docs.langchain.com/langsmith/log-traces-to-agent)to select its identifier and environment. If an integration requires

`project_name`, use the selected environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name`

[Trace with LangGraph](https://docs.langchain.com/langsmith/trace-with-langgraph).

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

## Use anonymizers to prevent logging of sensitive data in traces

You may want to mask sensitive data to prevent it from being logged to LangSmith. You can create

[anonymizers](https://docs.langchain.com/langsmith/mask-inputs-outputs#rule-based-masking-of-inputs-and-outputs)and apply them to your graph using configuration. This example will redact anything matching the Social Security Number format XXX-XX-XXXX from traces sent to LangSmith.

Python

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.