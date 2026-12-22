SOURCE_URL: https://docs.langchain.com/oss/python/langchain/retrieval-optimization

[RAG](https://docs.langchain.com/oss/python/deepagents/retrieval)application: a model can only answer from the context it receives. When answers are incomplete or wrong, the retriever is often the cause, not the model. This guide covers techniques to improve what your retriever returns, from cheap configuration changes to a two-stage reranking pipeline. Each technique changes the body of the baseline retrieval tool below. Combine them as needed, and measure every change against a fixed dataset so you keep what helps.

## Before you begin

This guide assumes you have an indexed `vector_store` and expose retrieval to an agent as a

[tool](https://docs.langchain.com/oss/python/langchain/tools). For indexing, see

[Build a semantic search engine](https://docs.langchain.com/oss/python/langchain/knowledge-base). The baseline retrieval tool runs a single similarity search:

[create\_agent](https://reference.langchain.com/python/langchain/agents/factory/create_agent):

## Choose a technique

Start with the technique that matches the failure you observe, then layer others as needed. Reranking gives the largest gain for most applications and composes well with a broad first-stage retrieval.

[LangSmith evaluation](https://docs.langchain.com/langsmith/evaluate-rag-tutorial)before shipping. The sections below change the body of the baseline tool. Each is independent, so adopt only the ones that address a problem you observe.

## Filter by metadata

Metadata filtering restricts the search to a subset of documents before similarity search runs. It improves precision and reduces latency by shrinking the candidate set, and it is the most reliable way to scope retrieval to a tenant, a date range, a category, or a section. Filtering requires that you attach metadata to each chunk at indexing time. Apply a static filter when the scope is fixed:

Filter syntax is vector-store specific. The dictionary form shown here works with most production stores, such as Pinecone and PGVector. Some stores, including

`InMemoryVectorStore`, take a predicate function instead. See your [vector store integration](https://docs.langchain.com/oss/python/integrations/vectorstores)for details.

## Transform the query

A user question is not always a good search query. It can be vague, conversational, or contain several distinct information needs. Transforming the question into one or more focused queries before retrieval improves recall. Generate focused queries with

[structured output](https://docs.langchain.com/oss/python/langchain/structured-output), run a search for each, then merge the results:

## Combine semantic and keyword search

Semantic (dense) search matches meaning, but it can miss exact product codes, identifiers, names, and rare keywords. Keyword (sparse) search matches those terms exactly. Hybrid search runs both and combines the rankings, which improves recall for queries that mix concepts with specific terms.

Many vector store integrations support hybrid search natively, which is the most efficient option for large corpora. See your

[vector store integration](https://docs.langchain.com/oss/python/integrations/vectorstores)to enable it, then request hybrid results inside your retrieval tool.

[and merge the two rankings with reciprocal rank fusion.](https://docs.langchain.com/oss/python/integrations/retrievers)

`BM25RetrieverBM25Retriever` requires the `rank_bm25` package and builds an in-memory index from the same chunks:

## Diversify results with maximal marginal relevance

Plain similarity search can return several near-duplicate chunks, which wastes context on repeated information. Maximal marginal relevance (MMR) selects results that are both relevant to the query and diverse from one another. Use the vector store’s maximal marginal relevance search in place of `similarity_search`: `fetch_k` candidates by similarity, then selects `k` that balance relevance against redundancy. Not all vector stores implement MMR; check your

[vector store integration](https://docs.langchain.com/oss/python/integrations/vectorstores).

## Rerank retrieved documents

Embedding similarity is a coarse relevance signal, so the top result by similarity is not always the most relevant. A reranker scores each candidate against the query directly and reorders them, which usually produces the largest single quality gain. Use two-stage retrieval: fetch a broad candidate set with similarity search, then rerank down to a small, high-precision set. Call a reranker inside the tool. This example uses

[:](https://docs.langchain.com/oss/python/integrations/retrievers/cohere-reranker)

`CohereRerank`

Reranking adds an extra step, and hosted rerankers add an API call per retrieval, which increases latency. In most RAG applications the quality gain is worth the cost. For a local option with no API call, use a

[cross-encoder reranker](https://docs.langchain.com/oss/python/integrations/document_transformers/cross_encoder_reranker). Other hosted options include[Voyage AI](https://docs.langchain.com/oss/python/integrations/document_transformers/voyageai-reranker).

## See also

- [Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval): concepts and RAG architectures
- [Build a semantic search engine](https://docs.langchain.com/oss/python/langchain/knowledge-base): index documents into a vector store
- [RAG with Deep Agents](https://docs.langchain.com/oss/python/deepagents/rag): end-to-end retrieval and generation with Deep Agents
- [Build a custom RAG agent with LangGraph](https://docs.langchain.com/oss/python/langgraph/agentic-rag): grade documents and rewrite queries with a custom graph
- [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial): measure retrieval and answer quality
- [Retriever integrations](https://docs.langchain.com/oss/python/integrations/retrievers) and [vector store integrations](https://docs.langchain.com/oss/python/integrations/vectorstores)

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.