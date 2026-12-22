SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/quickstart

[LangSmith Agent Server](https://docs.langchain.com/langsmith/agent-server).

## Prerequisites

Before you begin, make sure you have an API key from a model provider (e.g., Gemini, Anthropic, OpenAI). See

[chat model integrations](https://docs.langchain.com/oss/python/integrations/chat)for all available providers. If you use

[LangSmith Gateway](https://docs.langchain.com/langsmith/llm-gateway), you can

[bring your own provider keys](https://docs.langchain.com/langsmith/llm-gateway-quickstart)or use

[Gateway Credits](https://docs.langchain.com/langsmith/llm-gateway-credits)to access models without a provider key.

## Setup

Install `langgraph`, `langchain`, and `langchain-anthropic`: `.env` file:

[chat model integrations](https://docs.langchain.com/oss/python/integrations/chat)and adapt the model initialization in the next steps.

## Build the agent

The model can call tools, then the agent calls the model again until it returns a final answer. Create one file. Add the code from each step below the previous step. For conceptual information, see the

[Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api).

Build the LangGraph Graph API calculator quickstart

## 1. Define tools and model

This example uses the Claude Sonnet model and defines tools for addition, multiplication, and division. Create a file for the agent (`agent.py` or `agent.ts`). Add the following:

## 2. Define state

The graph’s state stores the messages and the number of LLM calls. Add the following below the tools and model:

## 3. Define model node

The model node calls the LLM and decides whether to call a tool. Add the following below the state schema:

## 4. Define tool node

The tool node calls the tools and returns the results. Add the following below the model node:

## 5. Define end logic

The conditional edge function routes to the tool node or to the end, depending on whether the LLM made a tool call. Add the following below the tool node:

## 6. Build and compile the agent

Add the following below the routing function. Build the graph with

[and compile it with](https://reference.langchain.com/python/langgraph/graph/state/StateGraph)

`StateGraph`

[:](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/compile)

`compile`

## 7. Set up LangSmith tracing

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-quickstart)shows tool calls and model responses as the agent runs. This step is optional. Sign up at

[smith.langchain.com](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-quickstart), create an API key, and set these environment variables in the shell before you run the agent:

## 8. Run the agent

Add the following below the compiled graph: `add`, the tool result `7`, and a final assistant reply. The exact text varies by model, but the tool result is `7`. To check your file, compare it with the full example:

### Full code example

Full code example

## View example trace

Open a public LangSmith run for this example.

## Next steps

You now have a working calculator agent. Continue with one of the following subjects:

- **Build with the Graph API**: [Build checklist for the Graph API](https://docs.langchain.com/oss/python/langgraph/use-graph-api) and [Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api).
- **Add persistence**: Use a [checkpointer](https://docs.langchain.com/oss/python/langgraph/persistence) so runs can pause and resume across sessions.
- **Add human-in-the-loop**: Pause with [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) for approval or edits.
- **Stream results**: Follow [streaming](https://docs.langchain.com/oss/python/langgraph/streaming) for tokens and state updates.
- **Go deeper**: [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents).
- **Deploy**: Host the agent with [LangSmith Agent Server](https://docs.langchain.com/langsmith/agent-server).
- **Evaluate**: Test behavior with [LangSmith evaluation](https://docs.langchain.com/langsmith/evaluation-quickstart).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.