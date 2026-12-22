SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent/subagents

**subagents**architecture, a central main

[agent](https://docs.langchain.com/oss/python/langchain/agents)(often referred to as a

**supervisor**) coordinates subagents by calling them as

[tools](https://docs.langchain.com/oss/python/langchain/tools). The main agent decides which subagent to invoke, what input to provide, and how to combine results. By default, subagents are stateless—they don’t remember past interactions, with all conversation memory maintained by the main agent. This provides

[context](https://docs.langchain.com/oss/python/langchain/context-engineering)isolation: each subagent invocation works in a clean context window, preventing context bloat in the main conversation. You can also pass the main agent’s conversation history into a subagent when it needs that context. See

[Subagent inputs](#subagent-inputs). For built-in subagent support, see

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/subagents).

## Key characteristics

- Centralized control: All routing passes through the main agent
- No direct user interaction: Subagents return results to the main agent, not the user (though you can use [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts#pause-using-interrupt) within a subagent to allow user interaction)
- Subagents via tools: Subagents are invoked via tools
- Parallel execution: The main agent can invoke multiple subagents in a single turn

**Supervisor vs. Router**: A supervisor agent (this pattern) is different from a

[router](https://docs.langchain.com/oss/python/langchain/multi-agent/router). The supervisor is a full agent that maintains conversation context and dynamically decides which subagents to call across multiple turns. A router is typically a single classification step that dispatches to agents without maintaining ongoing conversation state.

## When to use

Use the subagents pattern when you have multiple distinct domains (e.g., calendar, email, CRM, database), subagents don’t need to converse directly with users, or you want centralized workflow control. For simpler cases with just a few

[tools](https://docs.langchain.com/oss/python/langchain/tools), use a

[single agent](https://docs.langchain.com/oss/python/langchain/agents).

## Basic implementation

The core mechanism wraps a subagent as a tool that the main agent can call:

## Tutorial: Build a personal assistant with subagents

Learn how to build a personal assistant using the subagents pattern, where a central main agent (supervisor) coordinates specialized worker agents.

## Design decisions

When implementing the subagents pattern, you’ll make several key design choices. This table summarizes the options—each is covered in detail in the sections below.

## Sync vs. async

Subagent execution can be

**synchronous**(blocking) or

**asynchronous**(background). Your choice depends on whether the main agent needs the result to continue.

### Synchronous (default)

By default, subagent calls are

**synchronous**: the main agent waits for each subagent to complete before continuing. Use sync when the main agent’s next action depends on the subagent’s result.

**When to use sync:**

- Main agent needs the subagent’s result to formulate its response
- Tasks have order dependencies (e.g., fetch data → analyze → respond)
- Subagent failures should block the main agent’s response

**Tradeoffs:**

- Simple implementation—just call and wait
- User sees no response until all subagents complete
- Long-running tasks freeze the conversation

### Asynchronous

Use

**asynchronous execution**when the subagent’s work is independent—the main agent doesn’t need the result to continue conversing with the user. The main agent kicks off a background job and remains responsive.

**When to use async:**

- Subagent work is independent of the main conversation flow
- Users should be able to continue chatting while work happens
- You want to run multiple independent tasks in parallel

**Three-tool pattern:**

1. **Start job**: Kicks off the background task, returns a job ID
2. **Check status**: Returns current state (pending, running, completed, failed)
3. **Get result**: Retrieves the completed result

**Handling job completion:**When a job finishes, your application needs to notify the user. One approach: surface a notification that, when clicked, sends a

`HumanMessage` like “Check job\_123 and summarize the results.”

## Tool patterns

There are two main ways to expose subagents as tools:

### Tool per agent

The key idea is wrapping subagents as tools that the main agent can call:

[Context engineering](#context-engineering)for fine-grained control.

### Single dispatch tool

An alternative approach uses a single parameterized tool to invoke ephemeral sub-agents for independent tasks. Unlike the

[tool per agent](#tool-per-agent)approach where each sub-agent is wrapped as a separate tool, this uses a convention-based approach with a single

`task` tool: the task description is passed as a human message to the sub-agent, and the sub-agent’s final message is returned as the tool result. Use this approach when you want to distribute agent development across multiple teams, need to isolate complex tasks into separate context windows, need a scalable way to add new agents without modifying the coordinator, or prefer convention over customization. This approach trades flexibility in context engineering for simplicity in agent composition and strong context isolation.

**Key characteristics:**

- Single task tool: One parameterized tool that can invoke any registered sub-agent by name
- Convention-based invocation: Agent selected by name, task passed as human message, final message returned as tool result
- Team distribution: Different teams can develop and deploy agents independently
- Agent discovery: Sub-agents can be discovered via system prompt (listing available agents) or through [progressive disclosure](https://docs.langchain.com/oss/python/langchain/multi-agent/skills-sql-assistant) (loading agent information on-demand via tools)

### Agent registry with task dispatcher

Agent registry with task dispatcher

## Context engineering

Control how context flows between the main agent and its subagents:

[context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering)for agents.

### Subagent specs

The

**names**and

**descriptions**associated with subagents are the primary way the main agent knows which subagents to invoke. These are prompting levers—choose them carefully.

- **Name**: How the main agent refers to the sub-agent. Keep it clear and action-oriented (e.g., `research_agent`, `code_reviewer`).
- **Description**: What the main agent knows about the sub-agent’s capabilities. Be specific about what tasks it handles and when to use it.

[single dispatch tool](#single-dispatch-tool)design, you must additionally provide the main agent with information about the subagents it can invoke. You can provide this information in different ways based on the number of agents and whether your registry is static or dynamic:

#### System prompt enumeration

List available agents directly in the main agent’s system prompt. The main agent sees the list of agents and their descriptions as part of its instructions.

**When to use:**

- You have a small, fixed set of agents (&lt; 10)
- Agent registry rarely changes
- You want the simplest implementation

**Example:**

#### Enum constraint on dispatch tool

Add an enum constraint to the `agent_name` parameter in your dispatch tool. This provides type safety and makes available agents explicit in the tool schema.

**When to use:**

- You have a small, fixed set of agents (&lt; 10)
- You want type safety and explicit agent names
- You prefer schema-based validation over prompt-based guidance

**Example:**

#### Tool-based discovery

Provide a separate tool (e.g., `list_agents` or `search_agents`) that the main agent can call to discover available agents on-demand. This enables progressive disclosure and supports dynamic registries.

**When to use:**

- You have many agents (&gt; 10) or a growing registry
- Agent registry changes frequently or is dynamic
- You want to reduce prompt size and token usage
- Different teams manage different agents independently

**Example:**

### Subagent inputs

Customize what context the subagent receives to execute its task. Add input that isn’t practical to capture in a static prompt—full message history, prior results, or task metadata—by pulling from the agent’s state.

Subagent inputs example

`some_logic` controls how much context the subagent receives. Passing only the task description (`query`) keeps the subagent isolated. Passing the parent’s message history (`runtime.state["messages"]`) instead seeds the subagent with prior work, which helps when it needs to continue something the parent already started, like resuming a PR review or picking up a bug fix.

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/subagents#forked-subagents)names these patterns

`mode: "isolated"` (default) and `mode: "fork"`, and implements forking for you: a forked subagent receives the parent’s full message history (including tool calls) and system prompt.

### Subagent outputs

Customize what the main agent receives back so it can make good decisions. Two strategies:

1. **Prompt the sub-agent**: Specify exactly what should be returned. A common failure mode is that the sub-agent performs tool calls or reasoning but doesn’t include results in its final message—remind it that the supervisor only sees the final output.
2. **Format in code**: Adjust or enrich the response before returning it. For example, pass specific state keys back in addition to the final text using a [`Command`](https://docs.langchain.com/oss/python/langgraph/graph-api#command).

Subagent outputs example

## Checkpointing and state inspection

By default, subagents use the

**inherited checkpointer**mode—each invocation starts with fresh state, supports

[interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts#pause-using-interrupt), and runs safely in parallel. If you need a subagent to maintain its own persistent conversation history across invocations, compile it with

`checkpointer=True` (continuations mode). See

[subgraph persistence](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#subgraph-persistence)for a full comparison of modes. Because subagents are called inside tool functions, LangGraph cannot

[statically discover](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#view-subgraph-state)them. This means

[will not return subagent state. If you need to read nested graph state (e.g., during an](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#view-subgraph-state)

`get_state` with `subgraphs`

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts#pause-using-interrupt)), invoke the subagent from a

[node function](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#call-a-subgraph-inside-a-node)in a custom graph instead. See

[subgraph persistence](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#subgraph-persistence)for details on how each mode affects state visibility.

## Migrate from langgraph-supervisor

The langgraph-supervisor package is no longer actively maintained. Learn how to migrate from create\_supervisor to the subagents pattern, including interrupt and resume flows with external API callbacks.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.