SOURCE_URL: https://docs.langchain.com/oss/python/langchain/test/integration-testing

[unit tests](https://docs.langchain.com/oss/python/langchain/test/unit-testing)that use fakes and mocks, integration tests make actual network calls to confirm that components work together, credentials are valid, and latency is acceptable. Because LLM responses are nondeterministic, integration tests require different strategies than traditional software tests. This guide covers how to organize, write, and run integration tests for your agents. For general test infrastructure when contributing to LangChain itself, see

[Contributing to code](https://docs.langchain.com/oss/python/contributing/code#running-tests).

## Separate unit and integration tests

Integration tests are slower and require API credentials, so keep them separate from unit tests. This lets you run fast unit tests on every change and reserve integration tests for CI or pre-deploy checks. Use pytest markers to tag integration tests:

## Manage API keys

Integration tests require real API credentials. Load them from environment variables so keys stay out of source control. Use a `conftest.py` fixture to validate that required keys are available: `.env` file and load them with

[:](https://pypi.org/project/python-dotenv/)

`python-dotenv`

.env

conftest.py

## Assert on structure, not content

LLM responses vary between runs. Instead of asserting on exact output strings, verify the structural properties of the response: message types, tool call names, argument shapes, and message count.

## Reduce cost and latency

Integration tests that call LLM APIs incur real costs. A few practices help keep test suites fast and affordable:

- **Use smaller models**: `gemini-3.1-flash-lite` or equivalent for tests that only need to verify tool calling and response structure.
- **Cap output tokens**: Limit response length on the chat model to avoid long, expensive completions.
- **Limit test scope**: Test one behavior per test. Avoid end-to-end scenarios that chain many LLM calls when a single-turn test suffices.
- **Run selectively**: Use the test separation from [above](#separate-unit-and-integration-tests) to run integration tests only in CI or before deploy, not on every file save.

## Record and replay HTTP calls

For tests that run frequently in CI, you can record HTTP interactions on the first run and replay them on subsequent runs without making real API calls. This eliminates cost and latency after the initial recording.

[records HTTP request/response pairs into YAML “cassette” files. The](https://pypi.org/project/vcrpy/1.5.2/)

`vcrpy`

[plugin integrates this with pytest. Set up your](https://pypi.org/project/pytest-recording/)

`pytest-recordingconftest.py` to filter sensitive information from cassettes:

conftest.py

`vcr` marker:

The

`--record-mode=once` option records HTTP interactions on the first run and replays them on subsequent runs.`vcr` marker: `tests/cassettes/`. Subsequent runs replay the recorded responses.

## Next steps

Learn how to evaluate agent trajectories with deterministic matching or LLM-as-judge evaluators in

[Evals](https://docs.langchain.com/oss/python/langchain/test/evals).

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.