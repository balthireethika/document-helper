SOURCE_URL: https://docs.langchain.com/oss/python/langchain/multi-agent/subagents-personal-assistant

## Overview

The

**supervisor pattern**is a

[multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent)architecture where a central supervisor agent coordinates specialized worker agents. This approach excels when tasks require different types of expertise. Rather than building one agent that manages tool selection across domains, you create focused specialists coordinated by a supervisor who understands the overall workflow. In this tutorial, you’ll build a personal assistant system that demonstrates these benefits through a realistic workflow. The system will coordinate two specialists with fundamentally different responsibilities:

- A **calendar agent** that handles scheduling, availability checking, and event management.
- An **email agent** that manages communication, drafts messages, and sends notifications.

[human-in-the-loop review](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)to allow users to approve, edit, and reject actions (such as outbound emails) as desired.

If you are migrating from the

[package, see](https://github.com/langchain-ai/langgraph-supervisor-py)`langgraph-supervisor`[Migrate from langgraph-supervisor](https://docs.langchain.com/oss/python/migrate/langgraph-supervisor)for before-and-after patterns, including interrupt and resume flows.

### Why use a supervisor?

Multi-agent architectures allow you to partition

[tools](https://docs.langchain.com/oss/python/langchain/tools)across workers, each with their own individual prompts or instructions. Consider an agent with direct access to all calendar and email APIs: it must choose from many similar tools, understand exact formats for each API, and handle multiple domains simultaneously. If performance degrades, it may be helpful to separate related tools and associated prompts into logical groups (in part to manage iterative improvements).

### Concepts

We will cover the following concepts:

## Setup

### Installation

This tutorial requires the `langchain` package:

[Installation guide](https://docs.langchain.com/oss/python/langchain/install).

### LangSmith

Set up

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-multi-agent-subagents-personal-assistant)to inspect what is happening inside your agent. Then set the following environment variables:

### Components

We will need to select a chat model from LangChain’s suite of integrations:

- OpenAI
- Anthropic
- Azure
- Google Gemini
- AWS Bedrock
- HuggingFace
- OpenRouter

## 1. Define tools

Start by defining the tools that require structured inputs. In real applications, these would call actual APIs (Google Calendar, SendGrid, etc.). For this tutorial, you’ll use stubs to demonstrate the pattern.

## 2. Create specialized sub-agents

Next, we’ll create specialized sub-agents that handle each domain.

### Create a calendar agent

The calendar agent understands natural language scheduling requests and translates them into precise API calls. It handles date parsing, availability checking, and event creation. `create_calendar_event`, and returns a natural language confirmation.

### Create an email agent

The email agent handles message composition and sending. It focuses on extracting recipient information, crafting appropriate subject lines and body text, and managing email communication. `send_email`, and returns a confirmation. Each sub-agent has a narrow focus with domain-specific tools and prompts, allowing it to excel at its specific task.

## 3. Wrap sub-agents as tools

Now wrap each sub-agent as a tool that the supervisor can invoke. This is the key architectural step that creates the layered system. The supervisor will see high-level tools like “schedule\_event”, not low-level tools like “create\_calendar\_event”.

## 4. Create the supervisor agent

Now create the supervisor that orchestrates the sub-agents. The supervisor only sees high-level tools and makes routing decisions at the domain level, not the individual API level.

## 5. Use the supervisor

Now test your complete system with complex requests that require coordination across multiple domains:

### Example 1: Simple single-domain request

`schedule_event`, and the calendar agent handles date parsing and event creation.

### Example 2: Complex multi-domain request

`schedule_event` for the meeting, then calls `manage_email` for the reminder. Each sub-agent completes its task, and the supervisor synthesizes both results into a coherent response.

The supervisor dispatches tasks to subagents sequentially by default. Each tool call completes before the next one starts. However, many LLMs will issue multiple tool calls in a single response (as shown in the trace above, where both

`schedule_event` and `manage_email` are called together), which the runtime executes in parallel. You can also configure explicit parallel dispatch. See the [for details.](https://reference.langchain.com/python/langgraph-supervisor/supervisor/create_supervisor)`create_supervisor` reference docs

### Complete working example

Here’s everything together in a runnable script:

### Understanding the architecture

Your system has three layers. The bottom layer contains rigid API tools that require exact formats. The middle layer contains sub-agents that accept natural language, translate it to structured API calls, and return natural language confirmations. The top layer contains the supervisor that routes to high-level capabilities and synthesizes results. This separation of concerns provides several benefits: each layer has a focused responsibility, you can add new domains without affecting existing ones, and you can test and iterate on each layer independently.

## 6. Add human-in-the-loop review

It can be prudent to incorporate

[human-in-the-loop review](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)of sensitive actions. LangChain includes

[built-in middleware](https://docs.langchain.com/oss/python/langchain/human-in-the-loop#configuring-interrupts)to review tool calls, in this case the tools invoked by sub-agents. Let’s add human-in-the-loop review to both sub-agents:

- We configure the `create_calendar_event` and `send_email` tools to interrupt, permitting all [response types](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) (`approve`, `edit`, `reject`)
- We add a [checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory) **only to the top-level agent**. This is required to pause and resume execution.

[. Refer to the](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[human-in-the-loop guide](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)for additional details. For demonstration purposes, here we will accept the calendar event, but edit the subject of the outbound email:

## 7. Advanced: Control information flow

By default, sub-agents receive only the request string from the supervisor. You might want to pass additional context, such as conversation history or user preferences.

### Pass additional conversational context to sub-agents

### Control what supervisor receives

You can also customize what information flows back to the supervisor:

**Important:**Make sure sub-agent prompts emphasize that their final message should contain all relevant information. A common failure mode is sub-agents that perform tool calls but don’t include the results in their final response.

## 8. Key takeaways

The supervisor pattern creates layers of abstraction where each layer has a clear responsibility. When designing a supervisor system, start with clear domain boundaries and give each sub-agent focused tools and prompts. Write clear tool descriptions for the supervisor, test each layer independently before integration, and control information flow based on your specific needs.

## Next steps

Learn about

[handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs)for agent-to-agent conversations, explore

[context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering)to fine-tune information flow, read the

[multi-agent overview](https://docs.langchain.com/oss/python/langchain/multi-agent)to compare different patterns, and use

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-multi-agent-subagents-personal-assistant)to debug and monitor your multi-agent system.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.