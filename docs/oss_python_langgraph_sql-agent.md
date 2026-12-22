SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/sql-agent

[agent](https://docs.langchain.com/oss/python/langchain/agents)implementations, implemented using

[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)primitives. If deeper customization is required, agents can be implemented directly in LangGraph. This guide demonstrates an example implementation of a SQL agent. For a practical introduction, see

[building a SQL agent using higher-level LangChain abstractions](https://docs.langchain.com/oss/python/langchain/sql-agent). The

[prebuilt agent](https://docs.langchain.com/oss/python/langchain/sql-agent)lets us get started quickly, but we relied on the system prompt to constrain its behavior—for example, we instructed the agent to always start with the “list tables” tool, and to always run a query-checker tool before executing the query. We can enforce a higher degree of control in LangGraph by customizing the agent. Here, we implement a simple ReAct-agent setup, with dedicated nodes for specific tool-calls. We will use the same \[state] as the prebuilt agent.

### Concepts

We will cover the following concepts:

- [Tools](https://docs.langchain.com/oss/python/langchain/tools) for reading from SQL databases
- The LangGraph [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), including state, nodes, edges, and conditional edges.
- [Human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts) processes

## Setup

### Installation

### LangSmith

Set up

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-sql-agent)to inspect what is happening inside your chain or agent. Then set the following environment variables:

## 1. Select an LLM

Select a model that supports

[tool-calling](https://docs.langchain.com/oss/python/integrations/providers/overview):

- OpenAI
- Anthropic
- Azure
- Google Gemini
- AWS Bedrock
- HuggingFace
- OpenRouter
- Vercel AI Gateway

## 2. Configure the database

You will be creating a

[SQLite database](https://www.sqlitetutorial.net/sqlite-sample-database/)for this tutorial. SQLite is a lightweight database that is easy to set up and use. We will be loading the

`chinook` database, which is a sample database that represents a digital media store. For convenience, we have hosted the database (`Chinook.db`) on a public GCS bucket. `sqlite3` module to interact with the database:

## 3. Add tools for database interactions

We can implement database

[tools](https://docs.langchain.com/oss/python/langchain/tools)as thin wrappers using the

`@tool` decorator from `langchain.tools`:

## 4. Define application steps

We construct dedicated nodes for the following steps:

- Listing DB tables
- Calling the “get schema” tool
- Generating a query
- Checking the query

## 5. Implement the agent

We can now assemble these steps into a workflow using the

[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api). We define a

[conditional edge](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges)at the query generation step that will route to the query checker if a query is generated, or end if there are no tool calls present, such that the LLM has delivered a response to the query.

![SQL agent graph](https://mintcdn.com/langchain-5e9cc07a/aAi4RLdXQAh8fThS/oss/images/sql-agent-langgraph.png?fit=max&auto=format&n=aAi4RLdXQAh8fThS&q=85&s=1ddd4aae369fb8c143edaccb0a09c81f)

## View example trace

Open a public LangSmith run for this example.

## 6. Implement human-in-the-loop review

It can be prudent to check the agent’s SQL queries before they are executed for any unintended actions or inefficiencies. Here we leverage LangGraph’s

[human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts)features to pause the run before executing a SQL query and wait for human review. Using LangGraph’s

[persistence layer](https://docs.langchain.com/oss/python/langgraph/persistence), we can pause the run indefinitely (or at least as long as the persistence layer is alive). Let’s wrap the

`sql_db_query` tool in a node that receives human input. We can implement this using the

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)function. Below, we allow for input to approve the tool call, edit its arguments, or provide user feedback.

The above implementation follows the

[tool interrupt example](https://docs.langchain.com/oss/python/langgraph/interrupts#interrupts-in-tools)in the broader[human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts)guide. Refer to that guide for details and alternatives.

[checkpointer](https://docs.langchain.com/oss/python/langgraph/persistence); this is required to pause and resume the run.

## View example trace

Open a public LangSmith run for this example.

## View example trace

Open a public LangSmith run for this example.

[Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#combine-control-flow-and-state-updates-with-command):

## View example trace

Open a public LangSmith run for this example.

[human-in-the-loop guide](https://docs.langchain.com/oss/python/langgraph/interrupts)for details.

## Next steps

Check out the

[Evaluate a graph](https://docs.langchain.com/langsmith/evaluate-graph)guide for evaluating LangGraph applications, including SQL agents like this one, using LangSmith.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.