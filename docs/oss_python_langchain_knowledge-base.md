SOURCE_URL: https://docs.langchain.com/oss/python/langchain/knowledge-base

## Overview

Build a semantic search engine over a PDF with LangChain

[embeddings](https://docs.langchain.com/oss/python/integrations/embeddings)and

[vector stores](https://docs.langchain.com/oss/python/integrations/vectorstores). Use it to retrieve passages similar to a query, then plug the retriever into

[retrieval-augmented generation (RAG)](https://docs.langchain.com/oss/python/deepagents/retrieval)or other LLM workflows. This tutorial covers:

1. Create `Document` objects from a PDF.
2. Generate embeddings.
3. Load and split a PDF.
4. Index chunks in a vector store and query by similarity.
5. Wrap the store as a retriever.

### Concepts

This tutorial focuses on text retrieval and covers the following concepts:

## Setup

### Install dependencies

This tutorial reads a PDF using the `pypdf` package:

[Installation guide](https://docs.langchain.com/oss/python/langchain/install).

### Configure LangSmith

Many of the applications you build with LangChain will contain multiple steps with multiple invocations of LLM calls. As these applications get more and more complex, it becomes crucial to be able to inspect what exactly is going on inside your chain or agent. The best way to do this is with

[LangSmith](https://smith.langchain.com?utm_source=docs&utm_medium=cta&utm_campaign=langsmith-signup&utm_content=oss-langchain-knowledge-base). After you sign up at the link above, make sure to set your environment variables to start logging traces:

## Create documents

LangChain implements a

[abstraction for a unit of text and associated metadata. It has three attributes:](https://reference.langchain.com/python/langchain-core/documents/base/Document)

`Document`

- `page_content`: a string representing the content.
- `metadata`: a dict containing arbitrary metadata.
- `id`: (optional) a string identifier for the document.

`metadata` can capture the source of the document, its relationship to other documents, and other information. An individual

[often represents a chunk of a larger document. The following code creates sample documents:](https://reference.langchain.com/python/langchain-core/documents/base/Document)

`Document`

## Generate embeddings

Vector search stores numeric vectors associated with text. Embed a query as a vector of the same dimension, then use similarity metrics (such as cosine similarity) to find related text. LangChain supports embeddings from

[many providers](https://docs.langchain.com/oss/python/integrations/embeddings/). Select a model to specify how text should be converted into a numeric vector:

- OpenAI
- Azure
- Google Gemini
- Gemini Enterprise Agent Platform
- AWS
- HuggingFace
- Ollama
- Cohere
- MistralAI
- Nomic
- NVIDIA
- Voyage AI
- IBM watsonx
- Fake
- Isaacus

## Select a vector store

LangChain

[objects add text and](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore)

`VectorStore`

[objects to a store and query them with similarity metrics. They are often initialized with](https://reference.langchain.com/python/langchain-core/documents/base/Document)

`Document`

[embedding](https://docs.langchain.com/oss/python/integrations/embeddings)models that translate text into numeric vectors. LangChain includes

[integrations](https://docs.langchain.com/oss/python/integrations/vectorstores)with many vector store technologies. Some are hosted and need credentials, some run in separate infrastructure (local or third-party), and others run in-memory for lightweight workloads. Select a vector store:

- In-memory
- Amazon OpenSearch
- AstraDB
- Chroma
- Milvus
- MongoDB
- PGVector
- PGVectorStore
- Pinecone
- Qdrant

## Load and split a PDF

Load content from a PDF, then split it into smaller chunks before indexing. This example uses

[a sample Nike 10-K filing from 2023](https://github.com/langchain-ai/langchain/blob/v0.3/docs/docs/example_data/nke-10k-2023.pdf). Download the sample PDF before running the example. Set

`file_path` (Python) or `filePath` (JavaScript) to the downloaded file’s absolute path, or use a path relative to your working directory. For dedicated PDF document loaders (including `PyPDFLoader` and partner packages), see

[PDF document loaders](https://docs.langchain.com/oss/python/integrations/document_loaders#pdfs).

[recursively splits on common separators (such as newlines) until each chunk is the target size. This is the recommended text splitter for generic text use cases. For guidance on choosing chunk size, overlap, and other strategies, see](https://reference.langchain.com/python/langchain-text-splitters/character/RecursiveCharacterTextSplitter)

`RecursiveCharacterTextSplitter`

[Chunk documents for retrieval](https://docs.langchain.com/oss/python/langchain/chunking). Set

`add_start_index=True` so each split keeps a `start_index` metadata field for its character offset in the original document.

## Index documents

Index the chunks into the vector store:

[integration](https://docs.langchain.com/oss/python/integrations/vectorstores)for details.

## Query the vector store

After you have added the documents to the

[, you can query it:](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore)

`VectorStore`

- Synchronously and asynchronously
- By string query and by vector
- With and without similarity scores
- By similarity and [maximum marginal relevance](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore/max_marginal_relevance_search) (to balance similarity with diversity)

[objects.](https://reference.langchain.com/python/langchain-core/documents/base/Document)

`Document`

### Search by string

Embeddings map text to dense vectors so similar meanings are geometrically close. This means you can Retrieve relevant passages by passing a natural-language question:

### Return scores

You can return similarity scores with the documents. Score meaning varies by provider. In this case, the score is a distance metric that varies inversely with similarity:

### Search by vector

Embed the query yourself, then search with the resulting vector:

## Use retrievers

LangChain

[objects do not subclass](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStore)

`VectorStore`

[.](https://reference.langchain.com/python/langchain-core/runnables/base/Runnable)

`Runnable`

[Retrievers](https://reference.langchain.com/python/langchain-core/retrievers/BaseRetriever)are Runnables, so they support standard methods such as sync and async

`invoke` and `batch`. You can also build retrievers from vector stores, and retrievers can also wrap non-vector sources (such as external APIs). In this case, create a simple retriever without subclassing `Retriever` by wrapping `similarity_search`: `as_retriever` method that returns a

[. These retrievers expose](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStoreRetriever)

`VectorStoreRetrieversearch_type` and `search_kwargs` to select and parameterize the underlying store methods. Replicate the example above with: `VectorStoreRetriever` supports search types of `"similarity"` (default), `"mmr"` (maximum marginal relevance), and `"similarity_score_threshold"`. Use the last option to filter documents by similarity score. You can use retrievers in more complex apps such as

[retrieval-augmented generation (RAG)](https://docs.langchain.com/oss/python/deepagents/retrieval), which combine a question with retrieved context in a prompt for an LLM. To learn more about building such an application, check out the

[RAG tutorial](https://docs.langchain.com/oss/python/deepagents/rag)tutorial.

## Next steps

You’ve now seen how to build a semantic search engine over a PDF document. For more information see: For more on RAG:

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.