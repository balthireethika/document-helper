SOURCE_URL: https://docs.langchain.com/oss/python/langchain/deep-agent-from-scratch

`create_agent` and Deep Agents middleware. Both `create_agent` and `create_deep_agent` provide you with fine-grained control over tools, memory, and more. The main difference between both is that Deep Agents comes with a range of commonly useful capabilities already built in, such as planning, file system tools, and subagents. If the Deep Agents default harness does not fit your needs, this guide shows you how to start with `create_agent` and assemble the harness one piece at a time, so you can see exactly what each component adds and swap in only what your use case needs. Follow this guide to build an agent that:

1. Accepts a CSV file for analysis
2. Writes and executes Python code in an isolated sandbox
3. Delegates visualization work to a specialized subagent
4. Loads data analysis patterns from a skills file

`create_deep_agent` assembles by default.

## What you will learn

Each step adds one capability to the same data analysis agent:

## Setup

1

Install packages

Install the packages for this tutorial:

2

Set up LangSmith API keys

This tutorial uses

[, which provisions sandboxes through](https://reference.langchain.com/python/deepagents/backends/langsmith/LangSmithSandbox)`LangSmithSandboxSandboxClient`. That client authenticates with LangSmith using `LANGSMITH_API_KEY` from your environment, so an API key is required to run the tutorial. Setting up LangSmith also allows you to see traces of what happens when your agent runs.

1. [Sign up for a free account](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-deep-agent-from-scratch). You can use Google, GitHub, or email.
2. [Create an API key](https://docs.langchain.com/langsmith/create-account-api-key) in **Settings &gt; API Keys**.
3. Export the LangSmith API key:

<!--THE END-->

1. Enable tracing to inspect tool calls, middleware steps, and subagent delegation as you add each piece:

3

Add a model provider API key

Export the API key for the model provider you use in the code samples:

## Build the agent

## Create the minimal agent

A data analysis agent needs more than a chat loop, but to begin with, start with the baseline: only a model and a loop. Use

[and specify the model that you want to use:](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

## Add a sandbox backend

To analyze data efficiently, the agent needs to run code on files. This requires two things:

- An isolated [sandbox](https://docs.langchain.com/oss/python/deepagents/sandboxes) where the agent can place files and run code on the files without giving the agent access to your host machine.
- A [backend](https://docs.langchain.com/oss/python/deepagents/backends) which provides the file system tools to work with the sandbox (`read_file`, `write_file`, `edit_file`, `delete`, `glob`, `grep`) using the [`FilesystemMiddleware`](https://reference.langchain.com/python/deepagents/middleware/filesystem/FilesystemMiddleware):\*\*. Because the `LangSmithSandbox` backend implements the sandbox protocol, [`FilesystemMiddleware`](https://reference.langchain.com/python/deepagents/middleware/filesystem/FilesystemMiddleware) also adds the `execute` tool, which allows the agent to run shell commands.

[is where files live and commands run.](https://reference.langchain.com/python/deepagents/backends/langsmith/LangSmithSandbox)

`LangSmithSandbox`

[is what exposes that environment to the model as tools. The same middleware works with other backends if you swap the backend later.](https://reference.langchain.com/python/deepagents/middleware/filesystem/FilesystemMiddleware)

`FilesystemMiddleware`

[gives the agent an isolated environment with a filesystem and an](https://reference.langchain.com/python/deepagents/backends/langsmith/LangSmithSandbox)

`LangSmithSandboxexecute` tool for running shell commands. With it, the agent can install packages, write scripts, and run them without touching the host. To boot from a custom image instead of the default runtime, pass `snapshot_name` or `snapshot_id` to `create_sandbox()`; see

[Sandbox snapshots](https://docs.langchain.com/langsmith/sandbox-snapshots). Replace the agent from the previous step with one that includes

[:](https://reference.langchain.com/python/deepagents/middleware/filesystem/FilesystemMiddleware)

`FilesystemMiddleware`

With

[, upload paths must be absolute POSIX paths (for example,](https://reference.langchain.com/python/deepagents/backends/langsmith/LangSmithSandbox)`LangSmithSandbox/sales.csv`). Relative paths such as `sales.csv` are rejected with `invalid_path` and the file is not written to the sandbox.`sales.csv`, streams the agent run, and prints assistant messages as they arrive. You should see an analysis of the sample sales data: product-level revenue, which widgets sold most, and brief trend notes. Exact wording varies by model run. Open the run in

[LangSmith](https://smith.langchain.com/?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-deep-agent-from-scratch)and watch the agent use filesystem tools (

`read_file`, and `execute` if it runs Python in the sandbox) before it replies.

## Add context management

After step 2, every tool result stays in the message history. A real analysis session (multiple plots, failed scripts, large `read_file` output) fills the context window quickly.

[compresses older turns when history grows too large, so the agent keeps working without you manually trimming messages. This matters less on the first](https://reference.langchain.com/python/langchain/agents/middleware/summarization/SummarizationMiddleware)

`SummarizationMiddlewaresales.csv` question and more on follow-ups such as “Now segment by product and plot monthly trends.” Update your agent from step 2 by adding

[to the middleware list:](https://reference.langchain.com/python/langchain/agents/middleware/summarization/SummarizationMiddleware)

`SummarizationMiddleware`

[Context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering).

## Add skills

[Skills](https://docs.langchain.com/oss/python/langchain/multi-agent/skills-sql-assistant)provide a way to give an agent on-demand domain knowledge when needed using progressive disclosure. Skills can include multi-step workflows, rules, and conventions. By placing this information in a skill, it isn’t added to the system prompt by default which ensures the tokens are only used when the information from the skill is needed for a task. When the agent starts, it sees only lightweight metadata about each skill. When a task needs a skill, the agent loads the full skill file on demand. Create a skill file in a skills directory:

[, skill paths resolve on the sandbox filesystem, not your local machine. Upload your local](https://reference.langchain.com/python/deepagents/backends/langsmith/LangSmithSandbox)

`LangSmithSandboxskills/` directory before configuring

[:](https://reference.langchain.com/python/deepagents/middleware/skills/SkillsMiddleware)

`SkillsMiddleware`

[:](https://reference.langchain.com/python/deepagents/middleware/skills/SkillsMiddleware)

`SkillsMiddleware`

## Add a visualization subagent

Some tasks produce large intermediate output (script drafts, failed runs, file reads) that would crowd the main agent’s context if kept in one thread. A

[subagent](https://docs.langchain.com/oss/python/deepagents/subagents)runs in its own context window so the supervisor sees only the final result, not every tool call along the way. That keeps the main analysis focused and leaves room for follow-up questions. One example where using a subagent makes sense is chart generation. Plotting often means iterating on Python scripts, installing packages, and reading error output before a figure is ready. The following

`visualizer` subagent can handle that work in isolation while the main agent continues planning and analysis. With

[, the main agent can also delegate that chart work in parallel instead of blocking on each plot. Update your agent from step 4 by adding](https://reference.langchain.com/python/langchain/agents/middleware/todo/TodoListMiddleware)

`TodoListMiddleware`

[and](https://reference.langchain.com/python/langchain/agents/middleware/todo/TodoListMiddleware)

`TodoListMiddleware`

[:](https://reference.langchain.com/python/deepagents/middleware/subagents/SubAgentMiddleware)

`SubAgentMiddlewarevisualizer` subagent via the `task` tool. If you enabled tracing in

[Setup](#setup), open the run in

[LangSmith](https://smith.langchain.com/?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-deep-agent-from-scratch). You should see a

`task` call to `visualizer`, a separate sub-run with its own tool loop, and a short result returned to the supervisor.

## What you built

You’ve built a customized agent with the following middleware:

[: assembled manually so you control exactly what’s included. The possibilities don’t end here: see](https://reference.langchain.com/python/deepagents/graph/create_deep_agent)

`create_deep_agent`

[Prebuilt middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in)for the full list of composable capabilities, and the

[reference for all configuration options. To work with the pre-assembled version, see](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[Customize Deep Agents](https://docs.langchain.com/oss/python/deepagents/customization). For the full data analysis example using

`create_deep_agent`, see

[Data analysis](https://docs.langchain.com/oss/python/deepagents/data-analysis).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.