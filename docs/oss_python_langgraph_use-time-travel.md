SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/use-time-travel

## Overview

LangGraph supports time travel through

[checkpoints](https://docs.langchain.com/oss/python/langgraph/checkpointers#checkpoints):

- [**Replay**](#replay): Retry from a prior checkpoint.
- [**Fork**](#fork): Branch from a prior checkpoint with modified state to explore an alternative path.

[interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)(which may produce different results).

## Replay

Invoke the graph with a prior checkpoint’s config to replay from that point. ![Replay](https://mintcdn.com/langchain-5e9cc07a/dL5Sn6Cmy9pwtY0V/oss/images/re_play.png?fit=max&auto=format&n=dL5Sn6Cmy9pwtY0V&q=85&s=d7b34b85c106e55d181ae1f4afb50251)

[to find the checkpoint you want to replay from, then call](https://reference.langchain.com/python/langgraph/graphs/#langgraph.graph.state.CompiledStateGraph.get_state_history)

`get_state_history`

[with that checkpoint’s config:](https://reference.langchain.com/python/langgraph/graphs/#langgraph.graph.state.CompiledStateGraph.invoke)

`invoke`

## Fork

Fork creates a new branch from a past checkpoint with modified state. Call

[on a prior checkpoint to create the fork, then](https://reference.langchain.com/python/langgraph/graphs/#langgraph.graph.state.CompiledStateGraph.update_state)

`update_state`

[with](https://reference.langchain.com/python/langgraph/graphs/#langgraph.graph.state.CompiledStateGraph.invoke)

`invokeNone` to continue execution. ![Fork](https://mintcdn.com/langchain-5e9cc07a/-_xGPoyjhyiDWTPJ/oss/images/checkpoints_full_story.jpg?fit=max&auto=format&n=-_xGPoyjhyiDWTPJ&q=85&s=a52016b2c44b57bd395d6e1eac47aa36)

### From a specific node

When you call

[, values are applied using the specified node’s writers (including](https://reference.langchain.com/python/langgraph/graphs/#langgraph.graph.state.CompiledStateGraph.update_state)

`update_state`

[reducers](https://docs.langchain.com/oss/python/langgraph/graph-api#reducers)). The checkpoint records that node as having produced the update, and execution resumes from that node’s successors. By default, LangGraph infers

`as_node` from the checkpoint’s version history. When forking from a specific checkpoint, this inference is almost always correct. Specify `as_node` explicitly when:

- **Parallel branches**: Multiple nodes updated state in the same step, and LangGraph can’t determine which was last (`InvalidUpdateError`).
- **No execution history**: Setting up state on a fresh thread (common in [testing](https://docs.langchain.com/oss/python/langgraph/test)).
- **Skipping nodes**: Set `as_node` to a later node to make the graph think that node already ran.

## Interrupts

If your graph uses

[for](https://reference.langchain.com/python/langgraph/types/interrupt)

`interrupt`

[human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts)workflows, interrupts are always re-triggered during time travel. The node containing the interrupt re-executes, and

`interrupt()` pauses for a new `Command(resume=...)`.

### Multiple interrupts

If your graph collects input at several points (for example, a multi-step form), you can fork from between the interrupts to change a later answer without re-asking earlier questions.

## Subgraphs

Time travel with

[subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)depends on whether the subgraph has its own checkpointer. This determines the granularity of checkpoints you can time travel from.

- Inherited checkpointer (default)
- Subgraph checkpointer

By default, a subgraph inherits the parent’s checkpointer. The parent treats the entire subgraph as a

**single super-step**— there is only one parent-level checkpoint for the whole subgraph execution. Time traveling from before the subgraph re-executes it from scratch.You cannot time travel to a point*between*nodes in a default subgraph — you can only time travel from the parent level.

[subgraph persistence](https://docs.langchain.com/oss/python/langgraph/use-subgraphs#subgraph-persistence)for more on configuring subgraph checkpointers.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.