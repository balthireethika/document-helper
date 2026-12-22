SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/test

## Documentation Index

Fetch the complete documentation index at: </llms.txt>

Use this file to discover all available pages before exploring further.

![light logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-dark-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=5babf1a1962208fd7eed942fa2432ecb)
![dark logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-light-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=0bcd2a1f2599ed228bcedf0f535b45b1)

Python

### Get started

### Capabilities

### Patterns

### Build with the Graph API

### Deployment

### Frontend

### Advanced

## On this page

# Test

`create_agent`

## Prerequisites

`pytest`
`$ pip install -U pytest`

## Getting started

`node1`
`node2`
`my_key`
`import pytest

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

def create_graph() -> StateGraph:
 class MyState(TypedDict):
 my_key: str

 graph = StateGraph(MyState)
 graph.add_node("node1", lambda state: {"my_key": "hello from node1"})
 graph.add_node("node2", lambda state: {"my_key": "hello from node2"})
 graph.add_edge(START, "node1")
 graph.add_edge("node1", "node2")
 graph.add_edge("node2", END)
 return graph

def test_basic_agent_execution() -> None:
 checkpointer = MemorySaver()
 graph = create_graph()
 compiled_graph = graph.compile(checkpointer=checkpointer)
 result = compiled_graph.invoke(
 {"my_key": "initial_value"},
 config={"configurable": {"thread_id": "1"}}
 )
 assert result["my_key"] == "hello from node2"`

## Testing individual nodes and edges

`graph.nodes`
`import pytest

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

def create_graph() -> StateGraph:
 class MyState(TypedDict):
 my_key: str

 graph = StateGraph(MyState)
 graph.add_node("node1", lambda state: {"my_key": "hello from node1"})
 graph.add_node("node2", lambda state: {"my_key": "hello from node2"})
 graph.add_edge(START, "node1")
 graph.add_edge("node1", "node2")
 graph.add_edge("node2", END)
 return graph

def test_individual_node_execution() -> None:
 # Will be ignored in this example
 checkpointer = MemorySaver()
 graph = create_graph()
 compiled_graph = graph.compile(checkpointer=checkpointer)
 # Only invoke node 1
 result = compiled_graph.nodes["node1"].invoke(
 {"my_key": "initial_value"},
 )
 assert result["my_key"] == "hello from node1"`

## Partial execution

`InMemorySaver`
`update_state`
`as_node`
`thread_id`
`interrupt_after`
`import pytest

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

def create_graph() -> StateGraph:
 class MyState(TypedDict):
 my_key: str

 graph = StateGraph(MyState)
 graph.add_node("node1", lambda state: {"my_key": "hello from node1"})
 graph.add_node("node2", lambda state: {"my_key": "hello from node2"})
 graph.add_node("node3", lambda state: {"my_key": "hello from node3"})
 graph.add_node("node4", lambda state: {"my_key": "hello from node4"})
 graph.add_edge(START, "node1")
 graph.add_edge("node1", "node2")
 graph.add_edge("node2", "node3")
 graph.add_edge("node3", "node4")
 graph.add_edge("node4", END)
 return graph

def test_partial_execution_from_node2_to_node3() -> None:
 checkpointer = MemorySaver()
 graph = create_graph()
 compiled_graph = graph.compile(checkpointer=checkpointer)
 compiled_graph.update_state(
 config={
 "configurable": {
 "thread_id": "1"
 }
 },
 # The state passed into node 2 - simulating the state at
 # the end of node 1
 values={"my_key": "initial_value"},
 # Update saved state as if it came from node 1
 # Execution will resume at node 2
 as_node="node1",
 )
 result = compiled_graph.invoke(
 # Resume execution by passing None
 None,
 config={"configurable": {"thread_id": "1"}},
 # Stop after node 3 so that node 4 doesn't run
 interrupt_after="node3",
 )
 assert result["my_key"] == "hello from node3"`

Was this page helpful?

![light logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-dark-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=5babf1a1962208fd7eed942fa2432ecb)
![dark logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-light-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=0bcd2a1f2599ed228bcedf0f535b45b1)

Resources

Company