SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/studio

**LangSmith Studio**is a free visual interface for developing and testing your LangChain agents from your local machine. Studio connects to your locally running agent to show you each step your agent takes: the prompts sent to the model, tool calls and their results, and the final output. You can test different inputs, inspect intermediate states, and iterate on your agent’s behavior without additional code or deployment. This pages describes how to set up Studio with your local LangChain agent.

## Prerequisites

Before you begin, ensure you have the following:

- **A LangSmith account**: Sign up (for free) or log in at [smith.langchain.com](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langgraph-studio).
- **A LangSmith API key**: Follow the [Create an API key](https://docs.langchain.com/langsmith/create-account-api-key) guide.
- If you don’t want data [traced](https://docs.langchain.com/langsmith/observability-concepts#traces) to LangSmith, set `LANGSMITH_TRACING=false` in your agent’s `.env` file. With tracing disabled, no data leaves your local server.

## Set up local Agent server

### 1. Install the LangGraph CLI

The

[LangGraph CLI](https://docs.langchain.com/langsmith/cli)provides a local development server (also called

[Agent Server](https://docs.langchain.com/langsmith/agent-server)) that connects your agent to Studio.

### 2. Prepare your agent

If you already have a LangChain agent, you can use it directly. This example uses a simple email agent:

agent.py

### 3. Environment variables

[Create an agent](https://docs.langchain.com/langsmith/create-an-agent)once before sending traces. Use

[agent addressing](https://docs.langchain.com/langsmith/log-traces-to-agent)to select its identifier and environment. If an integration requires

`project_name`, use the selected environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name.env` file in the root of your project and add your API key from

[LangSmith](https://smith.langchain.com/settings).

.env

### 4. Create a LangGraph config file

The LangGraph CLI uses a configuration file to locate your agent and manage dependencies. Create a `langgraph.json` file in your app’s directory:

langgraph.json

[function automatically returns a compiled LangGraph graph, which is what the](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agentgraphs` key expects in the configuration file.

For detailed explanations of each key in the JSON object of the configuration file, refer to the

[LangGraph configuration file reference](https://docs.langchain.com/langsmith/cli#configuration-file).

### 5. Install dependencies

Install your project dependencies from the root directory:

### 6. View your agent in Studio

Start the development server to connect your agent to Studio: `http://127.0.0.1:2024` and through the Studio UI at `https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024`: ![Agent view in the Studio UI](https://mintcdn.com/langchain-5e9cc07a/TCDks4pdsHdxWmuJ/oss/images/studio_create-agent.png?fit=max&auto=format&n=TCDks4pdsHdxWmuJ&q=85&s=ebd259e9fa24af7d011dfcc568f74be2)

[LangSmith](https://docs.langchain.com/langsmith/observability-studio). When something goes wrong, Studio captures exceptions with the surrounding state to help you understand what happened. The development server supports hot-reloading—make changes to prompts or tool signatures in your code, and Studio reflects them immediately. Re-run conversation threads from any step to test your changes without starting over. This workflow scales from simple single-tool agents to complex multi-node graphs. For more information on how to run Studio, refer to the following guides in the

[LangSmith docs](https://docs.langchain.com/langsmith/observability):

## Video guide

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.