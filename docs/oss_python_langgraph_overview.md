SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/overview

[durable execution](https://docs.langchain.com/oss/python/langgraph/persistence),

[streaming](https://docs.langchain.com/oss/python/langgraph/streaming), and

[human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts). It does not prescribe prompts or agent architecture. Before you start, learn the building blocks agents use, especially

[models](https://docs.langchain.com/oss/python/langchain/models)and

[tools](https://docs.langchain.com/oss/python/langchain/tools). Docs examples often use

[LangChain](https://docs.langchain.com/oss/python/langchain/overview)for those integrations, but LangGraph does not require LangChain. If you want a higher-level agent loop first, use

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)or LangChain

[agents](https://docs.langchain.com/oss/python/langchain/agents). Use LangGraph when you need explicit control over state and control flow.

## Install

[LangGraph quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart).

## Capabilities

LangGraph provides the runtime primitives for stateful, long-running workflows. It does not abstract prompts or force a fixed agent architecture.

- **Deterministic and agentic steps**: Combine hand-coded nodes with model-driven nodes in one graph.
- [**Persistence**](https://docs.langchain.com/oss/python/langgraph/persistence): Checkpoint state and resume after failures or pauses.
- [**Human-in-the-loop**](https://docs.langchain.com/oss/python/langgraph/interrupts): Pause execution, inspect or edit state, then continue.
- [**Memory**](https://docs.langchain.com/oss/python/concepts/memory): Short-term thread state and longer-term memory across sessions.
- [**Streaming**](https://docs.langchain.com/oss/python/langgraph/streaming): Stream tokens, state updates, and other events as the graph runs.

## Integrations, deployment, and observability

LangGraph works on its own. However, you can also pair it with other LangChain products: ![](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-icon.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=663b30f85baf99ad708b97e05da2a5a4)

## LangChain

Integrations and agent abstractions built on LangGraph.

![](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/deployment-icon-dark.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=024e3712d388bfa55f4f160cc9d6a85b)

## LangSmith Agent Server

Deploy and scale stateful agents, with visual prototyping in Studio.

![](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/observability-icon-dark.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=ccbc183bca2a5e4ca78d30149e3836cc)

## LangSmith Observability

Trace requests, evaluate outputs, and monitor deployments.

## See also

- [LangGraph quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart)
- [Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [Frameworks, runtimes, and harnesses](https://docs.langchain.com/oss/python/concepts/products)
- [Incorporate existing code and other frameworks](https://docs.langchain.com/langsmith/deploy-other-frameworks) (wrap a non-LangGraph agent for LangSmith Agent Server)

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.