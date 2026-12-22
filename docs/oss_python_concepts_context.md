SOURCE_URL: https://docs.langchain.com/oss/python/concepts/context

**Context engineering**is the practice of building dynamic systems that provide the right information and tools, in the right format, so that an AI application can accomplish a task. Context can be characterized along two key dimensions:

1. By **mutability**:
   
   - **Static context**: Immutable data that doesn’t change during execution (e.g., user metadata, database connections, tools)
   - **Dynamic context**: Mutable data that evolves as the application runs (e.g., conversation history, intermediate results, tool call observations)
2. By **lifetime**:
   
   - **Runtime context**: Data scoped to a single run or invocation
   - **Cross-conversation context**: Data that persists across multiple conversations or sessions

## Static runtime context

**Static runtime context**represents immutable data like user metadata, tools, and database connections that are passed to an application at the start of a run via the

`context` argument to `invoke`/`stream`. This data does not change during execution.

- Agent prompt
- Workflow node
- In a tool

[Agents](https://docs.langchain.com/oss/python/langchain/agents)for details.

## Dynamic runtime context

**Dynamic runtime context**represents mutable data that can evolve during a single run and is managed through the LangGraph state object. This includes conversation history, intermediate results, and values derived from tools or LLM outputs. In LangGraph, the state object acts as

[short-term memory](https://docs.langchain.com/oss/python/concepts/memory)during a run.

- In an agent
- In a workflow

Example shows how to incorporate state into an agent

**prompt**.State can also be accessed by the agent’s**tools**, which can read or update the state as needed. See[tool calling guide](https://docs.langchain.com/oss/python/langchain/tools#short-term-memory-state)for details.

## Dynamic cross-conversation context

**Dynamic cross-conversation context**represents persistent, mutable data that spans across multiple conversations or sessions and is managed through the LangGraph store. This includes user profiles, preferences, and historical interactions. The LangGraph store acts as

[long-term memory](https://docs.langchain.com/oss/python/concepts/memory#long-term-memory)across multiple runs. This can be used to read or update persistent facts (e.g., user profiles, preferences, prior interactions).

## Learn more

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.