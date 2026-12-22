SOURCE_URL: https://docs.langchain.com/oss/python/langchain/quickstart

Build the LangChain quickstart agent

## Install dependencies

Install the following packages to follow along:

## Set up API keys

Get an API key from

[any supported model provider](https://docs.langchain.com/oss/python/integrations/providers/overview)(for example, Google Gemini or OpenAI). Set the API keys in your shell or in a

`.env` file, for example:

- OpenAI
- Google Gemini
- Claude (Anthropic)
- OpenRouter
- Fireworks
- Baseten
- Ollama
- Azure
- AWS Bedrock
- HuggingFace
- Vercel AI Gateway
- Other

`.env` file, use

[(](https://pypi.org/project/python-dotenv/)

`python-dotenvload_dotenv()`).

## Build a basic agent

Start by creating a simple agent that can answer questions and call tools. The agent in this example uses the chosen language model, a basic weather function as a tool, and a simple prompt to guide its behavior. Create `agent.py` in your project directory (or `src/agent.py` if you plan to use

[Studio](https://docs.langchain.com/oss/python/langchain/studio)).

## Build a real-world agent

In the following example you will build a research agent that can answer questions about text files. Along the way you will explore the following concepts:

1. **Detailed system prompts** for better agent behavior
2. **Create tools** that integrate with external data
3. **Model configuration** for consistent responses
4. **Conversational memory** for chat-like interactions
5. **Deep Agents** for built-in features
6. **Testing** your agent

`src/research_agent.py` (or a single `research_agent.py` at the project root).

1

Define the system prompt

The system prompt defines your agent’s role and behavior. Keep it specific and actionable:

src/research\_agent.py

2

Create tools

[Tools](https://docs.langchain.com/oss/python/langchain/tools)let a model interact with external systems by calling functions you define. Tools can depend on

[runtime context](https://docs.langchain.com/oss/python/langchain/runtime)and also interact with

[agent memory](https://docs.langchain.com/oss/python/langchain/short-term-memory).This example uses a tool to load a document from a given URL:

src/research\_agent.py

3

Configure your model

Choose one of the following Depending on the model and provider chosen, initialization parameters may vary; refer to their reference pages for details.

[language model](https://docs.langchain.com/oss/python/langchain/models)configurations for the full script:

4

Add memory

Add

[memory](https://docs.langchain.com/oss/python/langchain/short-term-memory)to your agent to maintain state across interactions. This allows the agent to remember previous conversations and context.

src/research\_agent.py

In production, use a persistent checkpointer that saves message history to a database. See

[Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory#manage-short-term-memory)for more details.

5

Create and run the agent

Now assemble your agent with all the components and run it.There are two different frameworks for creating agents: LangChain agents and deep agents. Both LangChain and deep agents provide you with fine-grained control over tools, memory, and more. The main difference between both is that deep agents come with a range of commonly useful capabilities already built in, such as planning, file system tools, and subagents.Use deep agents when you want maximum capability with minimal setup; choose LangChain agents when you need fine-grained control.To compare both in this step, install the Let’s try both: If you prefer a single paste instead of assembling the steps, use the complete script below:

`deepagents` package:

src/research\_agent.py

6

Review the results

The results will differ based on the model and the execution. If you look at the output on both tabs, you notice that the LangChain agent provided answers but they are estimates. The agent lacks the tools to answer this question. You may also get errors that the prompt is too long.The deep agent, on the other hand can:

- LangChain agents
- Deep agents

<!--THE END-->

1. **Plans its approach** using the built-in [`write_todos`](https://docs.langchain.com/oss/python/deepagents/harness#task-planning) tool to break down the research task.
2. **Loads the file** by calling the `fetch_text_from_url` tool to gather information.
3. **Manages context** by using file system tools ([`grep`](https://docs.langchain.com/oss/python/deepagents/harness#virtual-filesystem-access) and [`read_file`](https://docs.langchain.com/oss/python/deepagents/harness#virtual-filesystem-access)).
4. **Spawns subagents** as needed to delegate complex subtasks to specialized subagents.

## Trace agent calls

[Create an agent](https://docs.langchain.com/langsmith/create-an-agent)once before sending traces. Use

[agent addressing](https://docs.langchain.com/langsmith/log-traces-to-agent)to select its identifier and environment. If an integration requires

`project_name`, use the selected environment’s

[.](https://docs.langchain.com/langsmith/create-an-agent#use-an-environment-project)

`tracer_session_name`

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-quickstart). Sign up for a

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-quickstart)account and set these to start logging traces:

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-quickstart).

## Next steps

You now have agents that can:

- **Understand context** and remember conversations
- **Use tools** intelligently
- **Provide structured responses** in a consistent format
- **Handle user-specific information** through context
- **Maintain conversation state** across interactions
- **Plan, research, and synthesize** (deep agents only)

<!--THE END-->

- **LangChain agents**: [Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory#manage-short-term-memory), [deploy to production](https://docs.langchain.com/oss/python/langgraph/deploy)
- **Deep Agents**: [Customization options](https://docs.langchain.com/oss/python/deepagents/customization), [persistent memory](https://docs.langchain.com/oss/python/deepagents/memory), [deploy to production](https://docs.langchain.com/oss/python/langgraph/deploy)
- **Studio layout**: [LangSmith Studio](https://docs.langchain.com/oss/python/langchain/studio) for the `src/agent` + `langgraph.json` layout

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.