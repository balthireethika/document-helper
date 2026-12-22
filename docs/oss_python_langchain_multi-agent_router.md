SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent/router

**router**architecture, a routing step classifies input and directs it to specialized

[agents](https://docs.langchain.com/oss/python/langchain/agents). This is useful when you have distinct

**verticals**(separate knowledge domains that each require their own agent).

## Key characteristics

- Router decomposes the query
- Zero or more specialized agents are invoked in parallel
- Results are synthesized into a coherent response

## When to use

Use the router pattern when you have distinct verticals (separate knowledge domains that each require their own agent), need to query multiple sources in parallel, and want to synthesize results into a combined response.

## Basic implementation

The router classifies the query and directs it to the appropriate agent(s). Use

[for single-agent routing or](https://docs.langchain.com/oss/python/langgraph/graph-api#command)

`Command`

[for parallel fan-out to multiple agents.](https://docs.langchain.com/oss/python/langgraph/graph-api#send)

`Send`

- Single agent
- Multiple agents (parallel)

Use

`Command` to route to a single specialized agent:

## Tutorial: Build a multi-source knowledge base with routing

Build a router that queries GitHub, Notion, and Slack in parallel, then synthesizes results into a coherent answer. Covers state definition, specialized agents, parallel execution with

`Send`, and result synthesis.

## Stateless vs. stateful

Two approaches:

- [**Stateless routers**](#stateless) address each request independently
- [**Stateful routers**](#stateful) maintain conversation history across requests

## Stateless

Each request is routed independently—no memory between calls. For multi-turn conversations, see

[Stateful routers](#stateful).

## Stateful

For multi-turn conversations, you need to maintain context across invocations.

### Tool wrapper

The simplest approach: wrap the stateless router as a tool that a conversational agent can call. The conversational agent handles memory and context; the router stays stateless. This avoids the complexity of managing conversation history across multiple parallel agents.

### Full persistence

If you need the router itself to maintain state, use

[persistence](https://docs.langchain.com/oss/python/langchain/short-term-memory)to store message history. When routing to an agent, fetch previous messages from state and selectively include them in the agent’s context—this is a lever for

[context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.