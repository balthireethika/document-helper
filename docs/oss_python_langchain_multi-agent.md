SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent

## Why multi-agent?

When developers say they need “multi-agent,” they’re usually looking for one or more of these capabilities:

- **Context management**: Provide specialized knowledge without overwhelming the model’s context window. If context were infinite and latency zero, you could dump all knowledge into a single prompt—but since it’s not, you need patterns to selectively surface relevant information.
- **Distributed development**: Allow different teams to develop and maintain capabilities independently, composing them into a larger system with clear boundaries.
- **Parallelization**: Spawn specialized workers for subtasks and execute them concurrently for faster results.

[tools](https://docs.langchain.com/oss/python/langchain/tools)and makes poor decisions about which to use, when tasks require specialized knowledge with extensive context (long prompts and domain-specific tools), or when you need to enforce sequential constraints that unlock capabilities only after certain conditions are met.

## Patterns

Here are the main patterns for building multi-agent systems, each suited to different use cases:

### Choosing a pattern

Use this table to match your requirements to the right pattern:

- **Distributed development**: Can different teams maintain components independently?
- **Parallelization**: Can multiple agents execute concurrently?
- **Multi-hop**: Does the pattern support calling multiple subagents in series?
- **Direct user interaction**: Can subagents converse directly with the user?

### Visual overview

- Subagents
- Handoffs
- Skills
- Router

A main agent coordinates subagents as tools. All routing passes through the main agent. ![Subagents pattern: main agent coordinates subagents as tools](https://mintcdn.com/langchain-5e9cc07a/CRpSg52QqwDx49Bw/oss/langchain/multi-agent/images/pattern-subagents.png?fit=max&auto=format&n=CRpSg52QqwDx49Bw&q=85&s=f924dde09057820b08f0c577e08fcfe7)

![Subagents pattern: main agent coordinates subagents as tools](https://mintcdn.com/langchain-5e9cc07a/CRpSg52QqwDx49Bw/oss/langchain/multi-agent/images/pattern-subagents.png?fit=max&auto=format&n=CRpSg52QqwDx49Bw&q=85&s=f924dde09057820b08f0c577e08fcfe7)

## Performance comparison

Different patterns have different performance characteristics. Understanding these tradeoffs helps you choose the right pattern for your latency and cost requirements.

**Key metrics:**

- **Model calls**: Number of LLM invocations. More calls = higher latency (especially if sequential) and higher per-request API costs.
- **Tokens processed**: Total [context window](https://docs.langchain.com/oss/python/langchain/context-engineering) usage across all calls. More tokens = higher processing costs and potential context limits.

### One-shot request

> **User:** “Buy coffee”

`buy_coffee` tool.

- Subagents
- Handoffs
- Skills
- Router

**4 model calls:**

![Subagents one-shot: 4 model calls for buy coffee request](https://mintcdn.com/langchain-5e9cc07a/CRpSg52QqwDx49Bw/oss/langchain/multi-agent/images/oneshot-subagents.png?fit=max&auto=format&n=CRpSg52QqwDx49Bw&q=85&s=bd4eeef41d8870bfa887dd0aa97d0b79)

**Key insight:**Handoffs, Skills, and Router are most efficient for single tasks (3 calls each). Subagents adds one extra call because results flow back through the main agent—this overhead provides centralized control.

### Repeat request

> **Turn 1:** “Buy coffee” **Turn 2:** “Buy coffee again”

- Subagents
- Handoffs
- Skills
- Router

**4 calls again → 8 total**

- Subagents are **stateless by design**—each invocation follows the same flow
- The main agent maintains conversation context, but subagents start fresh each time
- This provides strong context isolation but repeats the full flow

**Key insight:**Stateful patterns (Handoffs, Skills) save 40-50% of calls on repeat requests. Subagents maintain consistent cost per request—this stateless design provides strong context isolation but at the cost of repeated model calls.

### Multi-domain

> **User:** “Compare Python, JavaScript, and Rust for web development”

- Subagents
- Handoffs
- Skills
- Router

**5 calls, ~9K tokens**

![Subagents multi-domain: 5 calls with parallel execution](https://mintcdn.com/langchain-5e9cc07a/CRpSg52QqwDx49Bw/oss/langchain/multi-agent/images/multidomain-subagents.png?fit=max&auto=format&n=CRpSg52QqwDx49Bw&q=85&s=9cc5d2d46bfa98b7ceeacdc473512c94)

**isolation**with only its relevant context. Total:

**9K tokens**.

**Key insight:**For multi-domain tasks, patterns with parallel execution (Subagents, Router) are most efficient. Skills has fewer calls but high token usage due to context accumulation. Handoffs is inefficient here—it must execute sequentially and can’t leverage parallel tool calling for consulting multiple domains simultaneously.

### Summary

Here’s how patterns compare across all three scenarios:

**Choosing a pattern:**

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.