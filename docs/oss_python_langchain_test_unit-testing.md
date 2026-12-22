SOURCE_URL: https://docs.langchain.com/oss/python/langchain/test/unit-testing

## Mock chat model

LangChain provides

[for mocking text responses. It accepts an iterator of responses (](https://reference.langchain.com/python/langchain-core/language_models/fake_chat_models/GenericFakeChatModel)

`GenericFakeChatModel`

[objects or strings) and returns one per invocation. It supports both regular and streaming usage.](https://reference.langchain.com/python/langchain-core/messages/ai/AIMessage)

`AIMessage`

## Return plain text with `FakeListChatModel`

For tests that only need text responses, use `FakeListChatModel`. It takes a list of strings, so you do not construct `AIMessage` objects: `FakeListChatModel` cycles through its responses. When invoked more times than the list has entries, it starts again from the first response. Use `GenericFakeChatModel` when you need exact control of each turn, such as tool calls.

## Test a tool-calling loop

An agent typically calls a tool, then uses the result to answer. To script this loop, give the fake model two responses: a tool call, then a final answer. `GenericFakeChatModel` does not implement `bind_tools`, which

[calls when you pass tools. Subclass it so that](https://reference.langchain.com/python/langchain/agents/factory/create_agent)

`create_agentbind_tools` returns the model unchanged:

## Share fake models with pytest fixtures

To reuse a fake model across tests, return it from a `pytest` fixture. This example uses `FakeToolCallingModel` and `get_weather` from the previous section: `GenericFakeChatModel` reads responses from an iterator, and an exhausted iterator cannot be reused. Keep the fixture at the default `function` scope, which builds a fresh model for each test. A `module` or `session` scope shares one iterator, so later tests fail once it runs out.

## InMemorySaver checkpointer

To enable persistence during testing, you can use the

[checkpointer. This allows you to simulate multiple turns to test state-dependent behavior:](https://reference.langchain.com/python/langgraph/checkpoints/#langgraph.checkpoint.memory.InMemorySaver)

`InMemorySaver`

## Next steps

Learn how to test your agent with real model provider APIs in

[Integration testing](https://docs.langchain.com/oss/python/langchain/test/integration-testing).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.