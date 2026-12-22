SOURCE_URL: https://docs.langchain.com/oss/python/langgraph/graph-api-visualize

[LangSmith Studio](https://docs.langchain.com/langsmith/studio)with a

[local server](https://docs.langchain.com/oss/python/langgraph/local-server). You can visualize any compiled graph that exposes

`get_graph()`, including

[. See the](https://reference.langchain.com/python/langgraph/graph/state/StateGraph)

`StateGraph`

[Graph](https://reference.langchain.com/python/langgraph/graphs/)reference. The examples below use the same small graph in both languages: two nodes, a conditional edge from

`node1`, and a loop back from `node2`.

## Mermaid

Call `draw_mermaid()` on the drawable graph to get Mermaid syntax. Paste the string into any Mermaid renderer, or keep it in docs and PRs.

## PNG

Render the same graph as a `.png` with one of three approaches:

- Mermaid.ink API (default; no extra packages)
- Mermaid + Pyppeteer (`pip install pyppeteer`)
- Graphviz (`pip install pygraphviz`, plus the system [Graphviz](https://graphviz.org/download/) binary)

**Using Mermaid.ink**By default,

`draw_mermaid_png()` uses the Mermaid.ink API to generate the diagram. ![Simple graph visualization](https://mintcdn.com/langchain-5e9cc07a/AYevcpCoSD_dyIjm/oss/images/graph_api_image_10.png?fit=max&auto=format&n=AYevcpCoSD_dyIjm&q=85&s=c980c58f22863551d738293283e64e65)

**Using Mermaid + Pyppeteer**

**Using Graphviz**

## See also

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.