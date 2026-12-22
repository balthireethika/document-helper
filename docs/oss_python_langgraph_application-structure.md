SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/application-structure

`langgraph.json`), a file that specifies dependencies, and an optional `.env` file that specifies environment variables. This guide shows a typical structure of an application and shows you how to provide the required configuration to deploy an application with

[LangSmith Agent Server](https://docs.langchain.com/langsmith/agent-server).

LangSmith Agent Server hosting manages deployment and scaling for LangGraph agents. It handles the infrastructure, scaling, and operational concerns so you can deploy your stateful, long-running agents directly from your repository. For more information, see

[Deploy agents](https://docs.langchain.com/langsmith/deploy-overview).

## Key concepts

To deploy using LangSmith, the following information should be provided:

1. A [LangGraph configuration file](#configuration-file-concepts) (`langgraph.json`) that specifies the dependencies, graphs, and environment variables to use for the application.
2. The [graphs](#graphs) that implement the logic of the application.
3. A file that specifies [dependencies](#dependencies) required to run the application.
4. [Environment variables](#environment-variables) that are required for the application to run.

## File structure

Below are examples of directory structures for applications:

- Python (requirements.txt)
- Python (pyproject.toml)

The directory structure of a LangGraph application can vary depending on the programming language and the package manager used.

## Configuration file

The `langgraph.json` file is a JSON file that specifies the dependencies, graphs, environment variables, and other settings required to deploy a LangGraph application. See the

[LangGraph configuration file reference](https://docs.langchain.com/langsmith/cli#configuration-file)for details on all supported keys in the JSON file.

### Examples

- The dependencies involve a custom local package and the `langchain_openai` package.
- A single graph will be loaded from the file `./your_package/your_file.py` with the variable `variable`.
- The environment variables are loaded from the `.env` file.

## Dependencies

A LangGraph application may depend on other Python packages. You will generally need to specify the following information for dependencies to be set up correctly:

1. A file in the directory that specifies the dependencies (e.g. `requirements.txt`, `pyproject.toml`, or `package.json`).
2. A `dependencies` key in the [LangGraph configuration file](#configuration-file-concepts) that specifies the dependencies required to run the LangGraph application.
3. Any additional binaries or system libraries can be specified using `dockerfile_lines` key in the [LangGraph configuration file](#configuration-file-concepts).

## Graphs

Use the `graphs` key in the

[LangGraph configuration file](#configuration-file-concepts)to specify which graphs will be available in the deployed LangGraph application. You can specify one or more graphs in the configuration file. Each graph is identified by a name (which should be unique) and a path for either: (1) the compiled graph or (2) a function that makes a graph is defined.

## Environment variables

If you’re working with a deployed LangGraph application locally, you can configure environment variables in the `env` key of the

[LangGraph configuration file](#configuration-file-concepts). For a production deployment, you will typically want to configure the environment variables in the deployment environment.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.