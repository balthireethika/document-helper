SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent/router-knowledge-base

## Overview

The

**router pattern**is a

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)architecture where a routing step classifies input and directs it to specialized agents, with results synthesized into a combined response. This pattern excels when your organization’s knowledge lives across distinct

**verticals**(separate knowledge domains that each require their own agent with specialized tools and prompts). In this tutorial, you’ll build a multi-source knowledge base router that demonstrates these benefits through a realistic enterprise scenario. The system will coordinate three specialists:

- A **GitHub agent** that searches code, issues, and pull requests.
- A **Notion agent** that searches internal documentation and wikis.
- A **Slack agent** that searches relevant threads and discussions.

### Why use a router?

The router pattern provides several advantages:

- **Parallel execution**: Query multiple sources simultaneously, reducing latency compared to sequential approaches.
- **Specialized agents**: Each vertical has focused tools and prompts optimized for its domain.
- **Selective routing**: Not every query needs every source—the router intelligently selects relevant verticals.
- **Targeted sub-questions**: Each agent receives a question tailored to its domain, improving result quality.
- **Clean synthesis**: Results from multiple sources are combined into a single, coherent response.

### Concepts

We will cover the following concepts:

- [Multi-agent systems](https://docs.langchain.com/oss/python/langchain/multi-agent)
- [StateGraph](https://docs.langchain.com/oss/python/langgraph/graph-api) for workflow orchestration
- [Send API](https://docs.langchain.com/oss/python/langgraph/graph-api#send) for parallel execution

## Setup

### Installation

This tutorial requires the `langchain` and `langgraph` packages:

[Installation guide](https://docs.langchain.com/oss/python/langchain/install).

### LangSmith

Set up

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-multi-agent-router-knowledge-base)to inspect what is happening inside your agent. Then set the following environment variables:

### Select an LLM

Select a chat model from LangChain’s suite of integrations:

- OpenAI
- Anthropic
- Azure
- Google Gemini
- AWS Bedrock
- HuggingFace
- OpenRouter
- Vercel AI Gateway

## 1. Define state

First, define the state schemas. We use three types:

- **`AgentInput`** : Simple state passed to each subagent (just a query)
- **`AgentOutput`** : Result returned by each subagent (source name + result)
- **`RouterState`** : Main workflow state tracking the query, classifications, results, and final answer

`results` field uses a

**reducer**(

`operator.add` in Python, a concat function in JS) to collect outputs from parallel agent executions into a single list.

## 2. Define tools for each vertical

Create tools for each knowledge domain. In a production system, these would call actual APIs. For this tutorial, we use stub implementations that return mock data. We define 7 tools across 3 verticals: GitHub (search code, issues, PRs), Notion (search docs, get page), and Slack (search messages, get thread).

## 3. Create specialized agents

Create an agent for each vertical. Each agent has domain-specific tools and a prompt optimized for its knowledge source. All three follow the same pattern—only the tools and system prompt differ.

## 4. Build the router workflow

Now build the router workflow using a StateGraph. The workflow has four main steps:

1. **Classify**: Analyze the query and determine which agents to invoke with what sub-questions
2. **Route**: Fan out to selected agents in parallel using `Send`
3. **Query agents**: Each agent receives a simple `AgentInput` and returns an `AgentOutput`
4. **Synthesize**: Combine collected results into a coherent response

## 5. Compile the workflow

Now assemble the workflow by connecting nodes with edges. The key is using `add_conditional_edges` with the routing function to enable parallel execution: `add_conditional_edges` call connects the classify node to the agent nodes through the `route_to_agents` function. When `route_to_agents` returns multiple `Send` objects, those nodes execute in parallel.

## 6. Use the router

Test your router with queries that span multiple knowledge domains:

## 7. Understanding the architecture

The router workflow follows a clear pattern:

### Classification phase

The `classify_query` function uses

**structured output**to analyze the user’s query and determine which agents to invoke. This is where the routing intelligence lives:

- Uses a Pydantic model (Python) or Zod schema (JS) to ensure valid output
- Returns a list of `Classification` objects, each with a `source` and targeted `query`
- Only includes relevant sources—irrelevant ones are simply omitted

### Parallel execution with send

The `route_to_agents` function maps classifications to `Send` objects. Each `Send` specifies the target node and the state to pass: `AgentInput` with just a `query` field—not the full router state. This keeps the interface clean and explicit.

### Result collection with reducers

Agent results flow back to the main state via a

**reducer**. Each agent returns:

`operator.add` in Python) concatenates these lists, collecting all parallel results into `state["results"]`.

### Synthesis phase

After all agents complete, the `synthesize_results` function iterates over the collected results:

- Waits for all parallel branches to complete (LangGraph handles this automatically)
- References the original query to ensure the answer addresses what the user asked
- Combines information from all sources without redundancy

**Partial results**: In this tutorial, all selected agents must complete before synthesis.

## 8. Complete working example

Here’s everything together in a runnable script:

## 9. Advanced: Stateful routers

The router we’ve built so far is

**stateless**(each request is handled independently with no memory between calls). For multi-turn conversations, you need a

**stateful**approach.

### Tool wrapper approach

The simplest way to add conversation memory is to wrap the stateless router as a tool that a conversational agent can call:

### Full persistence approach

If you need the router itself to maintain state—for example, to use previous search results in routing decisions—use

[persistence](https://docs.langchain.com/oss/python/langchain/short-term-memory)to store message history at the router level.

## 10. Key takeaways

The router pattern excels when you have:

- **Distinct verticals**: Separate knowledge domains that each require specialized tools and prompts
- **Parallel query needs**: Questions that benefit from querying multiple sources simultaneously
- **Synthesis requirements**: Results from multiple sources need to be combined into a coherent response

**decompose**(analyze the query and generate targeted sub-questions),

**route**(execute queries in parallel), and

**synthesize**(combine results).

## Next steps

- Learn about [handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs) for agent-to-agent conversations
- Explore the [subagents pattern](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents-personal-assistant) for centralized orchestration
- Read the [multi-agent overview](https://docs.langchain.com/oss/python/langchain/multi-agent) to compare different patterns
- Use [LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-multi-agent-router-knowledge-base) to debug and monitor your router

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.