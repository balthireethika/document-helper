SOURCE_URL: https://docs.langchain.com/oss/python/langchain/mcp/auth

[delegates auth to FastMCP, so any credential a](https://reference.langchain.com/python/langchain/mcp/adapter/MCPAdapter)

`MCPAdapterfastmcp.Client` accepts works: a static

[bearer token](#bearer-token), a full

[OAuth 2.1](#oauth-authentication)flow, or any

[. Pass the credential on a prebuilt client and hand that client to the adapter. When one agent talks to several servers, use](https://www.python-httpx.org/advanced/authentication/)

`httpx.Auth`

[per-server authentication](#per-server-authentication); in a deployment, use

[per-user authentication](#per-user-authentication)so each run reaches the server as the caller.

The

`langchain.mcp` namespace requires `langchain[mcp]>=1.4.0` and is in beta. The API may change.

## Bearer token

The simplest case: the server verifies a token you provisioned and adds it in the `Authorization: Bearer` header. There is no discovery, browser, or refresh. Pass the token as the client’s `auth`: `auth` argument accepts a bearer-token string, the literal `"oauth"`, or any `httpx.Auth`. In an `MCPConfig` fleet, each server takes the same key.

## OAuth authentication

For a server that issues its own credentials, pass the literal string `"oauth"`. FastMCP runs the full OAuth 2.1 flow: discovery,

[dynamic client registration](https://modelcontextprotocol.io/specification/draft/basic/authorization), the browser redirect, and the token exchange. Dynamic client registration means the client registers itself at runtime instead of you pre-provisioning a client ID:

`OAuth` provider with a token store to persist them across runs:

[OAuth authentication](https://gofastmcp.com/clients/auth/oauth)in the FastMCP documentation.

## Per-server authentication

When one agent talks to several servers, each server may need its own credential. Give each its own connection with a

[, and set](https://docs.langchain.com/oss/python/langchain/mcp/connections#independent-connections-with-clientgroup)

`ClientGroupauth` per client, so every server authenticates independently:

## Per-user authentication

In a deployment, each run should reach the MCP server as the user who initiated it, not with one shared credential. The pattern has two halves:

1. **Authenticate the caller at LangSmith Agent Server.** A [custom auth handler](https://docs.langchain.com/langsmith/auth) resolves the incoming request to a user identity, which each run reads off its runtime.
2. **Mint or exchange a credential for that user.** Inside the [graph factory](https://docs.langchain.com/oss/python/langchain/mcp/connections#scale-a-deployment), read the user’s identity and build the MCP client with a per-user token, so the connection carries that user’s authorization.

`token_for` stands in for whatever the deployment already has: an OAuth gateway that exchanges the session for a per-user token, or a `fastmcp.client.auth` provider that runs the authorization-code flow per identity. Isolate any

[cached responses](https://docs.langchain.com/oss/python/langchain/mcp/connections#caching)per user, keyed off the verified identity, so one user never sees another’s cached tool list.

## See also

- [FastMCP OAuth authentication](https://gofastmcp.com/clients/auth/oauth)
- [FastMCP bearer token authentication](https://gofastmcp.com/clients/auth/bearer)
- [FastMCP machine-to-machine authentication](https://gofastmcp.com/clients/auth/client-credentials)
- [FastMCP client groups](https://gofastmcp.com/clients/client-groups) — independent connections for per-server auth
- [FastMCP server authentication providers](https://gofastmcp.com/servers/auth/authentication)
- [MCP authorization specification](https://modelcontextprotocol.io/specification/draft/basic/authorization)
- [Custom authentication for Agent Server](https://docs.langchain.com/langsmith/auth)

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.