SOURCE_URL: https://docs.langchain.com/oss/python/langchain/mcp/tools

The

`langchain.mcp` namespace requires `langchain[mcp]>=1.4.0` and is in beta. The API may change.

[bridges MCP servers and LangChain agents: it discovers the tools a server advertises and adapts them into standard LangChain tools. Pass the tools from](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapterlist_tools()` to

[as you would any other LangChain tool. This page covers what is specific to that bridge: identifying MCP tools, controlling their execution, handling their outputs, and responding when a server needs input during a call. For the runnable discovery-and-agent example, see the](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[MCP quickstart](https://docs.langchain.com/oss/python/langchain/mcp).

## Use MCP tools in an agent

Discover the server’s catalog with

[, then give the returned tools to](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter/list_tools)

`MCPAdapter.list_tools`

[. From the agent’s perspective, they behave like LangChain tools: the model chooses a tool, LangChain invokes it, and the resulting](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[returns to the model.](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)

`ToolMessage`

## View example trace

Open a public LangSmith run for this example.

[Tools](https://docs.langchain.com/oss/python/langchain/tools). For several MCP servers and their namespaced tool catalogs, see

[Connections](https://docs.langchain.com/oss/python/langchain/mcp/connections#multiple-servers).

## Handle tool outputs

MCP tool results become

[objects with content the model can read, an artifact for application data, and a status indicating success or failure.](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)

`ToolMessage`

### Multimodal content

The adapter converts model-visible MCP content into LangChain

[content blocks](https://docs.langchain.com/oss/python/langchain/messages#standard-content-blocks). For example, a tool that returns an MCP image block with a screenshot reaches the model as an

`image` block.

## View example trace

Open a public LangSmith run for this example.

### Structured content

When a tool returns structured content, the adapter attaches it to the

[as an artifact rather than folding it into the model-visible text. Run the agent, then read the](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)

`ToolMessageartifact` from the

[instances in the result:](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)

`ToolMessage`

## View example trace

Open a public LangSmith run for this example.

`MCPToolArtifact`, whose `structured_content` field holds the tool result’s `structuredContent`. A tool that returns no structured content leaves `artifact` as `None`.

### Errors

An MCP tool result carries an `isError` flag. When a server reports `isError=True`, the adapter converts it into a

[with](https://reference.langchain.com/python/langchain-core/messages/tool/ToolMessage)

`ToolMessagestatus="error"` carrying the server’s own message, so the agent can read it and correct itself:

Timeout and transport error recovery require

`langchain[mcp]>=1.5.3`.`MCPAdapter` creates the FastMCP client, it sets a timeout of 300 seconds per request. This applies to tool discovery as well as tool calls. If you pass an existing FastMCP client, the adapter keeps its timeout settings. To allow longer requests, configure `timeout` on your client before passing it to `MCPAdapter`. During tool calls, the adapter returns timeouts, dropped connections, and most JSON-RPC errors as `ToolMessage` objects with `status="error"`. The model can decide whether to retry or continue without the tool. A timed-out call may still be running on the server, so retrying can repeat its work.

## Tool metadata

Each adapted tool may carry its MCP provenance under an `mcp` namespace on the LangChain tool’s metadata: `_meta`, server identity, any combination of those, or none. `annotations` contains MCP hints such as `read_only_hint` and `destructive_hint`; `_meta` is opaque metadata supplied by the server; and `server` identifies the MCP implementation that advertised the tool. Read optional metadata defensively, so a missing field returns a default rather than failing:

## Human-in-the-loop

Reading annotations lets you gate a tool based on what the server declares about it, rather than hardcoding tool names. The MCP annotation classifies the tool and LangChain’s human-in-the-loop middleware enforces the approval policy. Read the destructive hint from metadata once during tool discovery. Then give the human-in-the-loop configuration a `when` predicate that receives each pending tool call and returns whether the call needs approval: `delete_file` call targeting a protected path. Access the arguments through `request.tool_call["args"]`. Combine the metadata classification and argument check to gate a tool only when its type and inputs warrant approval. For the full approval workflow, see

[Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop).

## Server requests during tool execution

Most tools finish without asking the client for anything mid-call. When a server needs input,

[surfaces](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapter`

[elicitation](https://modelcontextprotocol.io/specification/draft/client/elicitation)as a LangGraph

[.](https://reference.langchain.com/python/langgraph/types/interrupt)

`interrupt`

### Elicitation

[Elicitation](https://modelcontextprotocol.io/specification/draft/client/elicitation)lets an MCP server request input during a tool call. The adapter pauses the run with a LangGraph interrupt. Your application presents the request to the user and resumes the run with their answer. Agent Server asks for input this way when an agent exposed through its MCP endpoint pauses. For more information, see

[Human-in-the-loop over MCP](https://docs.langchain.com/langsmith/server-mcp-elicitation). Attach a

[checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory)to the agent and use the same

`thread_id` when invoking and resuming it. This example assumes the booking tool asks for one date and pauses once. Replace the sample date with the user’s answer. `Command(resume={"responses": {key: answer}})`. The interrupt payload and answer types live in `langchain.mcp.elicitation`.

Resuming reruns the tool from the beginning. Any work performed before the server asks for input can repeat. Make that work safe to repeat without duplicating side effects.

- **`accept`** : Provide form `content` matching the request’s schema, or confirm completion of a URL interaction without `content`.
- **`decline`** : Refuse to provide the requested information.
- **`cancel`** : Indicate that the user canceled the interaction.

[sampling](https://modelcontextprotocol.io/specification/2025-06-18/client/sampling)or

[roots](https://modelcontextprotocol.io/specification/2025-06-18/client/roots)raises an error, because the modern, sessionless protocol has no live back-channel for those requests. See

[Sampling and roots](https://docs.langchain.com/oss/python/migrate/langchain-mcp-adapters#sampling-and-roots).

Interrupt-driven elicitation answers a server that returns its request as an

`InputRequiredResult`. A server that only pushes elicitation over a legacy handshake session cannot be answered this way.

## See also

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.