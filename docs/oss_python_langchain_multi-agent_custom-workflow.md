SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent/custom-workflow

**custom workflow**architecture, you define your own bespoke execution flow using

[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview). You have complete control over the graph structure—including sequential steps, conditional branches, loops, and parallel execution.

## Key characteristics

- Complete control over graph structure
- Mix deterministic logic with agentic behavior
- Support for sequential steps, conditional branches, loops, and parallel execution
- Embed other patterns as nodes in your workflow

## When to use

Use custom workflows when standard patterns (subagents, skills, etc.) don’t fit your requirements, you need to mix deterministic logic with agentic behavior, or your use case requires complex routing or multi-stage processing. Each node in your workflow can be a simple function, an LLM call, or an entire

[agent](https://docs.langchain.com/oss/python/langchain/agents)with

[tools](https://docs.langchain.com/oss/python/langchain/tools). You can also compose other architectures within a custom workflow—for example, embedding a multi-agent system as a single node. For a complete example of a custom workflow, see the tutorial below.

## Tutorial: Build a multi-source knowledge base with routing

The

[router pattern](https://docs.langchain.com/oss/python/langchain/multi-agent/router)is an example of a custom workflow. This tutorial walks through building a router that queries GitHub, Notion, and Slack in parallel, then synthesizes results.

## Basic implementation

The core insight is that you can call a LangChain agent directly inside any LangGraph node, combining the flexibility of custom workflows with the convenience of prebuilt agents:

## Example: RAG pipeline

A common use case is combining

[retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval)with an agent. This example builds a WNBA stats assistant that retrieves from a knowledge base and can fetch live news.

### Custom RAG workflow

Custom RAG workflow

The workflow demonstrates three types of nodes:

- **Model node** (Rewrite): Rewrites the user query for better retrieval using [structured output](https://docs.langchain.com/oss/python/langchain/structured-output).
- **Deterministic node** (Retrieve): Performs vector similarity search — no LLM involved.
- **Agent node** (Agent): Reasons over retrieved context and can fetch additional information via tools.

In production, use a persistent vector store such as

[Valkey](https://docs.langchain.com/oss/python/integrations/vectorstores/valkey),[Databricks Vector Search](https://docs.langchain.com/oss/python/integrations/vectorstores/databricks_vector_search), or[MongoDB Atlas](https://docs.langchain.com/oss/python/integrations/vectorstores/mongodb_atlas)instead of`InMemoryVectorStore`. See [all vector stores](https://docs.langchain.com/oss/python/integrations/vectorstores).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.