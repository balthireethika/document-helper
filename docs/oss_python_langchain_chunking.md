SOURCE_URL: https://docs.langchain.com/oss/python/langchain/chunking

[RAG](https://docs.langchain.com/oss/python/deepagents/retrieval)quality, and one of the least obvious to tune. This guide covers how to choose and tune a chunking strategy. For the mechanics of each splitter, see the

[text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters). The examples assume

`docs` is a list of loaded

[Document](https://reference.langchain.com/python/langchain-core/documents/base/Document)objects, as produced in

[RAG with Deep Agents](https://docs.langchain.com/oss/python/deepagents/rag).

## Balance chunk size and overlap

Chunk size trades precision against context, and there is no universal best value. It depends on your documents, your embedding model, and the questions you expect.

- **Small chunks** produce focused embeddings and precise matches, but a single chunk may lack the surrounding context the model needs to answer.
- **Large chunks** carry more context per chunk, but their embeddings blur together multiple topics, which makes them harder to match and spends more tokens per retrieved chunk.

[evaluating your chunking](#evaluate-your-chunking).

## Start with recursive character splitting

Start with

[RecursiveCharacterTextSplitter](https://reference.langchain.com/python/langchain-text-splitters/character/RecursiveCharacterTextSplitter). It splits on a descending list of separators (paragraphs, then sentences, then words), which keeps semantically related text together whenever it fits within the target size. This is the recommended default for generic text.

## Size chunks by tokens

Character count is a proxy for what actually matters: embedding models have a token limit and bill by the token. Sizing chunks by tokens keeps each chunk within the model’s limit and makes cost predictable. Use a token-based splitter when a chunk must fit a specific model, or when you want to control token cost directly. `RecursiveCharacterTextSplitter.from_tiktoken_encoder` keeps the recursive separator strategy and measures chunk size in tokens instead of characters:

The

`cl100k_base` encoding is the tokenizer used by several OpenAI models. Other providers tokenize differently, so token counts are approximate across models. Choose the encoding that matches your embedding model when exact limits matter. For more token-splitting options, see [Split by tokens](https://docs.langchain.com/oss/python/integrations/splitters/split_by_token).

## Split on document structure

When a document has structure, such as Markdown, HTML, or source code, split along that structure. Structural boundaries keep related content together, and they let you capture the structure itself as metadata. Markdown files are organized by headers.

[splits on the headers you specify and records each header in the chunk’s metadata, which you can later use to](https://docs.langchain.com/oss/python/integrations/splitters/markdown_header_metadata_splitter)

`MarkdownHeaderTextSplitter`

[filter retrieval](https://docs.langchain.com/oss/python/integrations/vectorstores#metadata-filtering). Header splits are whole sections, so follow with a size-based splitter when a section can exceed your target chunk size:

`from_language`:

[text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters).

## Chunk by meaning

Semantic chunking places boundaries where the topic shifts rather than at a fixed size. It compares the embeddings of adjacent sentences and starts a new chunk when their similarity drops, which produces more coherent chunks for prose that lacks clear structure. The tradeoff is cost: it embeds the document while splitting it. `SemanticChunker` lives in the unmaintained

[package. Prefer recursive or structure-aware splitting for new work. Consider semantic chunking only when fixed-size splitting cuts across ideas and structure-aware splitting does not apply, and treat the result as experimental.](https://pypi.org/project/langchain-experimental/)

`langchain-experimental`

## Retrieve more context than you embed

Small chunks match precisely, but they can leave out the surrounding context a model needs to answer. The small-to-big pattern separates the two concerns: embed and index small chunks for accurate matching, then return the larger passage that contains the matched chunk to the model. To implement it, store a reference to the parent passage in each small chunk’s metadata. After retrieval, look up and return the parent passage instead of the matched chunk. The `ParentDocumentRetriever` helper implements this pattern and lives in the

[package.](https://pypi.org/project/langchain-classic/)

`langchain-classic`

## Attach metadata to chunks

Metadata on each chunk enables filtering and citation at retrieval time. Carry the source, the section, and the chunk’s position so you can scope searches and attribute answers. Set `add_start_index=True` to record where each chunk begins in the source document. Metadata from the source `Document` carries through to its chunks, and you can add custom fields:

[filter retrieval](https://docs.langchain.com/oss/python/integrations/vectorstores#metadata-filtering).

## Choose a strategy

Match the strategy to your document type, then tune size and overlap by measuring.

## Evaluate your chunking

No chunking strategy is correct in the abstract; the right one is the one that retrieves the right context for your queries. Vary chunk size, overlap, and strategy, re-index, then compare retrieval and answer quality on a fixed dataset. See

[Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial)to set up the dataset and evaluators.

## See also

- [Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval): concepts and RAG architectures
- [Improve retrieval quality](https://docs.langchain.com/oss/python/langchain/retrieval-optimization): metadata filters, hybrid search, MMR, and reranking
- [RAG with Deep Agents](https://docs.langchain.com/oss/python/deepagents/rag): loading, indexing, and querying documents
- [Text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters): the full catalog of splitters
- [Evaluate a RAG application](https://docs.langchain.com/langsmith/evaluate-rag-tutorial): measure retrieval and answer quality

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.