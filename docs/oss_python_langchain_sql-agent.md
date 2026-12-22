SOURCE_URL: https://docs.langchain.com/oss/python/langchain/sql-agent

## Overview

In this tutorial, you will learn how to build an agent that can answer questions about a SQL database using LangChain

[agents](https://docs.langchain.com/oss/python/langchain/agents). At a high level, the agent will:

1. Fetch the available tables and schemas from the database
2. Decide which tables are relevant to the question
3. Fetch the schemas for the relevant tables
4. Generate a query based on the question and information from the schemas
5. Double-check the query for common mistakes using an LLM
6. Execute the query and return the results
7. Correct mistakes surfaced by the database engine until the query is successful
8. Formulate a response based on the results

### Concepts

The following tutorial covers the following concepts:

- [Tools](https://docs.langchain.com/oss/python/langchain/tools) for reading from SQL databases
- LangChain [agents](https://docs.langchain.com/oss/python/langchain/agents)
- [Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) processes

## Setup

1

Install dependencies

2

Set up LangSmith

Set up

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-sql-agent)to inspect what is happening inside your chain or agent. Then set the following environment variables:

## Build your SQL agent

1

Select an LLM

Select a model that supports The output shown in the examples below used OpenAI.

[tool-calling](https://docs.langchain.com/oss/python/integrations/providers/overview):

- OpenAI
- Anthropic
- Azure
- Google Gemini
- AWS Bedrock
- HuggingFace
- OpenRouter
- Vercel AI Gateway

2

Configure the database

You will be creating a We will use Python’s built-in

[SQLite database](https://www.sqlitetutorial.net/sqlite-sample-database/)for this tutorial. SQLite is a lightweight database that is easy to set up and use. We will be loading the`chinook` database, which is a sample database that represents a digital media store.For convenience, we have hosted the database (`Chinook.db`) on a public GCS bucket. `sqlite3` module to interact with the database:

3

Add tools for database interactions

4

Create the agent

Use Now, create an agent with the model, tools, and prompt:

[to build a](https://reference.langchain.com/python/langchain/agents/factory/create_agent)`create_agent`[ReAct agent](https://arxiv.org/pdf/2210.03629)with minimal code. The agent will interpret the request and generate a SQL command, which the tools will execute. If the command has an error, the error message is returned to the model. The model can then examine the original request and the new error message and generate a new command. This can continue until the LLM generates the command successfully or reaches an end count. This pattern of providing a model with feedback - error messages in this case - is very powerful.Initialize the agent with a descriptive system prompt to customize its behavior:

5

Run the agent

Run the agent on a sample query and observe its behavior: The agent correctly wrote a query, checked the query, and ran it to inform its final response.

## View example trace

Open a public LangSmith run for this example.

6

(Optional) Use Studio

[Studio](https://docs.langchain.com/langsmith/studio)provides a “client side” loop as well as memory so you can run this as a chat interface and query the database. You can ask questions like “Tell me the scheme of the database” or “Show me the invoices for the 5 top customers”. You will see the SQL command that is generated and the resulting output. The details of how to get that started are below.

### Run your agent in Studio

Run your agent in Studio

In addition to the previously mentioned packages, you will need to: In directory you will run in, you will need a Create a file

`langgraph.json` file with the following contents: `sql_agent.py` and insert this:

## View example trace

Open a public LangSmith run for this example.

7

Implement human-in-the-loop review

It can be prudent to check the agent’s SQL queries before they are executed for any unintended actions or inefficiencies.LangChain agents feature support for built-in On running the agent, it will now pause for review before executing the We can resume execution, in this case accepting the query, using Refer to the

[human-in-the-loop middleware](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)to add oversight to agent tool calls. Let’s configure the agent to pause for human review on calling the`sql_db_query` tool:

## View example trace

Open a public LangSmith run for this example.

We’ve added a

[checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory)to our agent to allow execution to be paused and resumed. See the[human-in-the-loop guide](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)for details on this as well as available middleware configurations.`sql_db_query` tool:

## View example trace

Open a public LangSmith run for this example.

[Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#combine-control-flow-and-state-updates-with-command):

## View example trace

Open a public LangSmith run for this example.

[human-in-the-loop guide](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)for details.

## Next steps

For deeper customization, check out

[this tutorial](https://docs.langchain.com/oss/python/langgraph/sql-agent)for implementing a SQL agent directly using LangGraph primitives.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.