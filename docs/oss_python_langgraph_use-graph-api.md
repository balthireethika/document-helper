SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/use-graph-api

[LangGraph quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart). For a design walkthrough, see

[Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api). For concepts, see the

[Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api).

## Build your graph

Work through these decisions in order. Each step includes a short example and links to the how-to for full recipes.

1

Define shared state

Decide what data nodes share and how updates merge. Here

- Pick a schema (`TypedDict`, dataclass, or `StateSchema` in TypeScript).
- Add a [reducer](https://docs.langchain.com/oss/python/langgraph/graph-api#reducers) for any key that multiple nodes write (for example, appending messages).
- Use private or input/output schemas when the graph should hide internal channels from callers.

`foo` overwrites. `bar` appends with `operator.add`.For schemas, reducers, messages, and private state, see [Define and update state](https://docs.langchain.com/oss/python/langgraph/graph-api-state).

2

Choose control flow

Decide how work moves between nodes. For branches, parallel paths, and loops, see

- **Sequence**: Fixed steps in order.
- **Branch**: Conditional edges pick the next node from state.
- **Parallel**: Fan-out to several nodes, then fan-in (often with reducers).
- **Loop**: Cycle until a termination condition, or cap runs with a [recursion limit](https://docs.langchain.com/oss/python/langgraph/graph-api#recursion-limit).

[Build sequences, branches, and loops](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow).

3

Decide if you need Send or Command

Most graphs only need nodes, edges, and conditional edges. Keep routing in edges unless you hit one of the cases below. For patterns and examples, see

[Use Send and Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command).Reach for the extras when the default model is not enough:

- Use [`Send`](https://reference.langchain.com/python/langgraph/types/Send) when you must run the same node once per item, each with its own input, and the item count is only known at runtime (map-reduce / orchestrator-worker).
- Use [`Command`](https://reference.langchain.com/python/langgraph/types/Command) when one step must both update state and choose the next node, resume after an [interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts), or update state from a tool.

4

Configure nodes as needed

Add runtime options when reliability or cost matters: See

- Retries and timeouts for flaky or slow steps
- Error handlers and graph-wide node defaults
- Caching for expensive repeated work
- Runtime context or config for dependencies that do not belong in state

[Configure nodes](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes).

5

Visualize the graph

## Next steps

- [Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api): Design walkthrough with the email agent
- [Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api): Concepts for state, nodes, edges, `Send`, and `Command`
- [Define and update state](https://docs.langchain.com/oss/python/langgraph/graph-api-state)
- [Build sequences, branches, and loops](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow)
- [Use Send and Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command)
- [Configure nodes](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes)
- [Visualize your graph](https://docs.langchain.com/oss/python/langgraph/graph-api-visualize)
- [LangGraph quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart): End-to-end calculator agent

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.