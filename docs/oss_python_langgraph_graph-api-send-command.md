SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/graph-api-send-command

[runs the same node once per item with a custom input when the item count is known only at runtime (map-reduce).](https://reference.langchain.com/python/langgraph/types/Send)

`Send`

[updates state and chooses the next node in one return. For ordinary sequences, branches, and loops, see](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[Control flow](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow). For concepts, see

[Send](https://docs.langchain.com/oss/python/langgraph/graph-api#send)and

[Command](https://docs.langchain.com/oss/python/langgraph/graph-api#command)on the Graph API overview.

## Use Send for map-reduce

Return one or more `Send` objects from a

[conditional edge](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges). Each

`Send` names a target node and passes that invocation’s input. LangGraph runs those invocations in parallel. When workers write the same state key, use a

[reducer](https://docs.langchain.com/oss/python/langgraph/graph-api#reducers)so updates merge (for example, concatenating lists). The worker below does not receive the full graph state.

`Send` passes `{ "subject": ... }` as that run’s input, so the worker schema includes `subject` even though the overall state does not. `Send` fan-out: one `generate_joke` invocation per subject. Stream node updates (this example has no chat model, so there are no message tokens to iterate):

## Combine control flow and state updates with Command

Return a

[Command](https://reference.langchain.com/python/langgraph/types/Command)from a node when that step must both update state and choose what runs next. For routing alone, prefer

[conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges). Shape of a

`Command` return (full graph below): `Command`, so the graph has no conditional edges between A, B, and C.

[. Control flow lives in](https://reference.langchain.com/python/langgraph/graph/state/StateGraph)

`StateGraphnode_a`, so there are no

[conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges)between A, B, and C.

`Command` routes from `node_a`. Repeated invokes take different paths (A → B or A → C) based on the random choice in node A.

### Navigate to a node in a parent graph

From a node inside a

[subgraph](https://docs.langchain.com/oss/python/langgraph/use-subgraphs), route to a node in the parent graph with

`graph=Command.PARENT`:

### Use inside tools

Return `Command(update=...)` from a tool to write graph state (for example, customer lookup results) during a turn. The fragment below assumes `get_user_info` / `getUserInfo` and a message history key named `messages`. Complete the imports and helpers in your app.

[, prefer the prebuilt](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

[, which propagates those objects into graph state. In a custom tool-calling node, propagate](https://reference.langchain.com/python/langgraph/agents/#langgraph.prebuilt.tool_node.ToolNode)

`ToolNode`

[returns from tools yourself.](https://reference.langchain.com/python/langgraph/types/Command)

`Command`

## Resume after an interrupt

Use `Command` as input to `invoke` / `stream` only to resume after an

[interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)(

`resume=...`, optionally with `update` while resuming). Do not pass `Command(update=...)` alone to continue a conversation: any `Command` as input resumes from the latest checkpoint, not from `START`. Pass a plain state update to start a new turn. For the full anti-pattern example, see

[Input to invoke or stream](https://docs.langchain.com/oss/python/langgraph/graph-api#input-to-invoke-or-stream). For interrupt patterns, see

[Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts).

## See also

- [Send](https://docs.langchain.com/oss/python/langgraph/graph-api#send) and [Command](https://docs.langchain.com/oss/python/langgraph/graph-api#command) on the Graph API overview
- [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [Control flow](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow)
- [Use subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)
- [Configure nodes](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes)

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.