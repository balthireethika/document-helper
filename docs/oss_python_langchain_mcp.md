SOURCE_URL: https://docs.langchain.com/oss/python/langchain/mcp

[Model Context Protocol (MCP)](https://modelcontextprotocol.io)is an open protocol that standardizes how applications provide tools and context to language models. LangChain agents call tools defined on MCP servers through

[, which discovers a server’s tools and adapts them into LangChain tools you can pass straight to](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapter`

[.](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agent`

[is built on](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapter`

[FastMCP](https://gofastmcp.com), which handles transport inference, protocol negotiation, connection management, and authentication. This section covers the LangChain-specific layer and links out to the FastMCP client documentation for the connection details underneath.

The

`langchain.mcp` namespace requires `langchain[mcp]>=1.4.0` and is in beta. Importing from it raises a `LangChainBetaWarning` once per process. The API may change.If you used MCP before v1.4.0, see [Migrate from](https://docs.langchain.com/oss/python/migrate/langchain-mcp-adapters).`langchain-mcp-adapters`

## Install

Install LangChain with the `mcp` extra, which pulls in FastMCP:

## Quickstart

Open an

[, discover the server’s tools with](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapterlist_tools()`, and build the agent inside the context. The tools hold the client, so the agent stays usable after the context exits:

## View example trace

Open a public LangSmith run for this example.

### LangChain docs MCP server

LangChain docs MCP server

The The server exposes these tools:

[LangChain docs MCP server](https://docs.langchain.com/use-these-docs)is a public HTTP endpoint at`https://docs.langchain.com/mcp`.Connect an agent to it to search and read documentation without writing custom tools:

The docs MCP server is public and does not require an API key. For IDE and coding-agent setup (Claude Code, Cursor, and others), see

[Use docs programmatically](https://docs.langchain.com/use-these-docs).

## Transports

[infers the transport from the target you provide. The target is the only difference between an in-process server, a local script over stdio, and a remote URL:](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapter`

- **An `http`/`https` URL** (`str`): reached over Streamable HTTP.
- **A script path** (`Path`): launched as a subprocess over stdio.
- **A transport object** (`StreamableTransport`): a preconfigured transport object. See [Client Transports](https://gofastmcp.com/clients/transports).
- **An in-process `FastMCP` server**: connected in memory, without a subprocess or socket.
- **An `MCPConfig` dict** (`{"mcpServers": {...}}`): several servers behind one adapter. See [Connections](https://docs.langchain.com/oss/python/langchain/mcp/connections#multiple-servers).
- **A prebuilt `fastmcp.Client`** : for full control over transport, [caching](https://gofastmcp.com/clients/client#response-caching), and [protocol negotiation](https://gofastmcp.com/clients/client#protocol-negotiation).

## Next steps

## Tools

Load MCP tools into agents, control their execution, and handle their outputs.

## Connections

Connection lifecycle, multiple servers, protocol eras, and caching.

## Authentication

Bearer tokens, OAuth 2.1, and per-user server auth.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.