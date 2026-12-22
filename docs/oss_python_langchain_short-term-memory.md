SOURCE_URL: https://docs.langchain.com/oss/python/langchain/short-term-memory

## Overview

Memory is a system that remembers information about previous interactions. For AI agents, memory is crucial because it lets them remember previous interactions, learn from feedback, and adapt to user preferences. As agents tackle more complex tasks with numerous user interactions, this capability becomes essential for both efficiency and user satisfaction. Short term memory lets your application remember previous interactions within a single thread or conversation.

A thread organizes multiple interactions in a session, similar to the way email groups messages in a single conversation.

[messages](https://docs.langchain.com/oss/python/langchain/messages), which include instructions (a system message) and inputs (human messages). In chat applications, messages alternate between human inputs and model responses, resulting in a list of messages that grows longer over time. Because context windows are limited, many applications can benefit from using techniques to remove or “forget” stale information.

## Usage

To add short-term memory (thread-level persistence) to an agent, you need to specify a `checkpointer` when creating an agent.

LangChain’s agent manages short-term memory as a part of your agent’s state.By storing these in the graph’s state, the agent can access the full context for a given conversation while maintaining separation between different threads.State is persisted to a database (or memory) using a checkpointer so the thread can be resumed at any time.Short-term memory updates when the agent is invoked or a step (like a tool call) is completed, and the state is read at the start of each step.

## View example trace

Open a public LangSmith run for this example.

### In production

In production, use a checkpointer backed by a database:

By default,

`langgraph-checkpoint-postgres` installs `psycopg` (Psycopg 3) without extras. The install above adds `psycopg[binary]`, which is recommended for most users. For other options, see the [Psycopg installation docs](https://www.psycopg.org/psycopg3/docs/basic/install.html).

For more checkpointer options including SQLite, Postgres, and Azure Cosmos DB, see the

[list of checkpointer libraries](https://docs.langchain.com/oss/python/langgraph/checkpointers#checkpointer-libraries)in the Persistence documentation.

## Customizing agent memory

By default, agents use

[to manage short term memory, specifically the conversation history via a](https://reference.langchain.com/python/langchain/agents/middleware/types/AgentState)

`AgentStatemessages` key. You can extend

[to add additional fields. Custom state schemas are passed to](https://reference.langchain.com/python/langchain/agents/middleware/types/AgentState)

`AgentState`

[using the](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[parameter.](https://reference.langchain.com/python/langchain/middleware/#langchain.agents.middleware.AgentMiddleware.state_schema)

`state_schema`

## Common patterns

With

[short-term memory](#usage)enabled, long conversations can exceed the LLM’s context window. Common solutions are:

## Trim messages

Remove first or last N messages (before calling LLM)

## Delete messages

Delete messages from LangGraph state permanently

## Summarize messages

Summarize earlier messages in the history and replace them with a summary

## Custom strategies

Custom strategies (e.g., message filtering, etc.)

### Trim messages

Most LLMs have a maximum supported context window (denominated in tokens). One way to decide when to truncate messages is to count the tokens in the message history and truncate whenever it approaches that limit. If you’re using LangChain, you can use the trim messages utility and specify the number of tokens to keep from the list, as well as the `strategy` (e.g., keep the last `max_tokens`) to use for handling the boundary. To trim message history in an agent, use the

[middleware decorator:](https://reference.langchain.com/python/langchain/agents/middleware/types/before_model)

`@before_model`

### Delete messages

You can delete messages from the graph state to manage the message history. This is useful when you want to remove specific messages or clear the entire message history. To delete messages from the graph state, you can use the `RemoveMessage`. For `RemoveMessage` to work, you need to use a state key with `add_messages`

[reducer](https://docs.langchain.com/oss/python/langgraph/graph-api#reducers). The default

[provides this. To remove specific messages:](https://reference.langchain.com/python/langchain/agents/middleware/types/AgentState)

`AgentState`

**all**messages:

### Summarize messages

The problem with trimming or removing messages, as shown above, is that you may lose information from culling of the message queue. Because of this, some applications benefit from a more sophisticated approach of summarizing the message history using a chat model. ![Summary](https://mintcdn.com/langchain-5e9cc07a/ybiAaBfoBvFquMDz/oss/images/summary.png?fit=max&auto=format&n=ybiAaBfoBvFquMDz&q=85&s=c8ed3facdccd4ef5c7e52902c72ba938)

[:](https://docs.langchain.com/oss/python/langchain/middleware#summarization)

`SummarizationMiddleware`

[for more configuration options.](https://docs.langchain.com/oss/python/langchain/middleware#summarization)

`SummarizationMiddleware`

## Access memory

You can access and modify the short-term memory (state) of an agent in several ways:

### Tools

#### Read short-term memory in a tool

Access short term memory (state) in a tool using the `runtime` parameter (typed as `ToolRuntime`). The `runtime` parameter is hidden from the tool signature (so the model doesn’t see it), but the tool can access the state through it.

#### Write short-term memory from tools

To modify the agent’s short-term memory (state) during execution, you can return state updates directly from the tools. This is useful for persisting intermediate results or making information accessible to subsequent tools or prompts.

### Prompt

Access short term memory (state) in middleware to create dynamic prompts based on conversation history or custom state fields.

Output

### Before model

Access short term memory (state) in

[middleware to process messages before model calls.](https://reference.langchain.com/python/langchain/agents/middleware/types/before_model)

`@before_model`

### After model

Access short term memory (state) in

[middleware to process messages after model calls.](https://reference.langchain.com/python/langchain/agents/middleware/types/after_model)

`@after_model`

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.