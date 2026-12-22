SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/ui

[, then render it with one of the component libraries below.](https://reference.langchain.com/javascript/langchain-react/index/useStream)

`useStreamuseStream` works with both

[local](https://docs.langchain.com/oss/python/langgraph/studio#set-up-local-agent-server)and

[deployed](https://docs.langchain.com/oss/python/langgraph/deploy)agents. For patterns like tool calls, human-in-the-loop, and time travel, see the

[frontend overview](https://docs.langchain.com/oss/python/langgraph/frontend/overview).

## Component libraries

## AI Elements

Composable shadcn/ui-based components for AI chat. Drop in

`Conversation`, `Message`, `Tool`, and `Reasoning` and wire them directly to `stream.messages`.

## CopilotKit

Full AI chat runtime with structured generative UI support. Add a custom CopilotKit endpoint to your LangGraph deployment, then render dynamic component trees in React.

## assistant-ui

Headless React framework with a full runtime layer. Bridge

`useStream` to `AssistantRuntimeProvider` via the `useExternalStoreRuntime` adapter.

## OpenUI

Generative UI library that lets the agent produce complete, interactive dashboards in a declarative component DSL. Purpose-built for data-rich, report-style UIs.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.