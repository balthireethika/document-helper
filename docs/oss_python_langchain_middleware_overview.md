SOURCE_URL: https://docs.langchain.com/oss/python/langchain/middleware/overview

- Tracking agent behavior with logging, analytics, and debugging.
- Transforming prompts, [tool selection](https://docs.langchain.com/oss/python/langchain/middleware/built-in#llm-tool-selector), and output formatting.
- Adding [retries](https://docs.langchain.com/oss/python/langchain/middleware/built-in#tool-retry), [fallbacks](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-fallback), and early termination logic.
- Applying [rate limits](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-call-limit), guardrails, and [PII detection](https://docs.langchain.com/oss/python/langchain/middleware/built-in#pii-detection).

[:](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

## The agent loop

The core agent loop involves calling a model, letting it choose tools to execute, and then finishing when it calls no more tools: ![Core agent loop diagram](https://mintcdn.com/langchain-5e9cc07a/Tazq8zGc0yYUYrDl/oss/images/core_agent_loop.png?fit=max&auto=format&n=Tazq8zGc0yYUYrDl&q=85&s=ac72e48317a9ced68fd1be64e89ec063)![Middleware flow diagram](https://mintcdn.com/langchain-5e9cc07a/RAP6mjwE5G00xYsA/oss/images/middleware_final.png?fit=max&auto=format&n=RAP6mjwE5G00xYsA&q=85&s=eb4404b137edec6f6f0c8ccb8323eaf1)

## Use middleware inside a LangGraph workflow

Middleware is not a separate runtime: hooks run inside the compiled

[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)that

[returns. You can drop the whole agent (middleware and all) into a larger](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[StateGraph](https://reference.langchain.com/python/langgraph/graph/state/StateGraph)as a node or subgraph, and every middleware hook continues to run. Reach for this pattern when the surrounding topology is more than a standard “loop until done”: classifying input before routing to one of several agents, fanning out work in parallel, or stitching agent calls together with deterministic steps.

`HumanInTheLoopMiddleware` matches against each tool’s `.name`. `@tool`-decorated functions take their name from the function, so the key below is `"send_email"`.

[Use subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)for the full set of composition patterns, including subgraph checkpointer scoping (per-invocation versus per-thread).

## Additional resources

## Built-in middleware

Explore built-in middleware for common use cases.

## Custom middleware

Build your own middleware with hooks and decorators.

## Middleware API reference

Complete API reference for middleware.

## Middleware integrations

Provider-specific middleware for Anthropic, AWS, OpenAI, and more.

## Testing agents

Test your agents with LangSmith.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.