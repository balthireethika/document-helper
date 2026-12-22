SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/local-server

## Prerequisites

Before you begin, ensure you have the following:

- An API key for [LangSmith](https://smith.langchain.com/settings) - free to sign up

## 1. Install the LangGraph CLI

## 2. Create a LangGraph agent

Create agent code from the

[. This template demonstrates a single-node graph you can extend with your own logic.](https://github.com/langchain-ai/new-langgraph-project)

`new-langgraph-project-python` template

## 3. Install dependencies

In the root of your new LangGraph app, install the dependencies in `edit` mode so your local changes are used by the server:

## 4. Create a `.env` file

[Create an agent](https://docs.langchain.com/langsmith/create-an-agent)once before sending traces. Use

[agent addressing](https://docs.langchain.com/langsmith/log-traces-to-agent)to select its identifier and environment. If an integration requires

`project_name`, use the selected environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name.env.example` in the root of your new LangGraph app. Create a `.env` file in the root of your new LangGraph app and copy the contents of the `.env.example` file into it, filling in the necessary API keys:

## 5. Launch Agent server

Start the LangGraph API server locally: `langgraph dev` command starts Agent Server in an in-memory mode. This mode is suitable for development and testing purposes. For production use, deploy Agent Server with access to a persistent storage backend. For more information, see the

[Platform setup overview](https://docs.langchain.com/langsmith/platform-setup).

## 6. Test your agent in Studio

[Studio](https://docs.langchain.com/langsmith/studio)is a specialized UI that you can connect to LangGraph API server to visualize, interact with, and debug your agent locally. Test your graph in Studio by visiting the URL provided in the output of the

`langgraph dev` command: `baseUrl` query parameter in the URL. For example, if your server is running on `http://myhost:3000`:

### Safari compatibility

Safari compatibility

Use the

`--tunnel` flag with your command to create a secure tunnel, as Safari has limitations when connecting to localhost servers:

## 7. Test the API

- Python SDK (async)
- Python SDK (sync)
- Rest API

<!--THE END-->

1. Install the LangGraph Python SDK:
2. Send a message to the assistant (threadless run):

## Next steps

Now that you have a LangGraph app running locally, take your journey further by exploring deployment and advanced features:

- [Deployment quickstart](https://docs.langchain.com/langsmith/deployment-quickstart): Deploy your LangGraph app using LangSmith.
- [LangSmith](https://docs.langchain.com/langsmith/observability): Learn about foundational LangSmith concepts.
- [SDK Reference](https://reference.langchain.com/python/langsmith/deployment-sdk): Explore the SDK API Reference.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.