SOURCE_URL: https://docs.langchain.com/oss/python/langchain/test/evals

## Documentation Index

Fetch the complete documentation index at: </llms.txt>

Use this file to discover all available pages before exploring further.

![light logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-dark-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=5babf1a1962208fd7eed942fa2432ecb)
![dark logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-light-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=0bcd2a1f2599ed228bcedf0f535b45b1)

Python

### Get started

### Core components

### Middleware

### Frontend

### Advanced usage

### Agent development

### Production

## On this page

# Agent Evals

Evaluate agent trajectories using deterministic matching or LLM-as-judge evaluators with AgentEvals and LangSmith.

`def evaluator(*, outputs: dict, reference_outputs: dict):
 output_messages = outputs["messages"]
 reference_messages = reference_outputs["messages"]
 score = compare_messages(output_messages, reference_messages)
 return {"key": "evaluator_score", "score": score}`
`agentevals`

| Approach | When to use |
| --- | --- |
| [Trajectory match](#trajectory-match-evaluator) | You know the expected tool calls and want fast, deterministic, cost-free checks |
| [LLM-as-judge](#llm-as-judge-evaluator) | You want to assess overall quality and reasoning without strict expectations |

## Install AgentEvals

`pip install -U agentevals`
`uv add agentevals`

## Trajectory match evaluator

`create_trajectory_match_evaluator`

| Mode | Description | Use case |
| --- | --- | --- |
| `strict` | Exact match of message structure and tool calls in the same order (message content can differ) | Testing specific sequences (e.g., policy lookup before authorization) |
| `unordered` | Same message structure and tool calls as reference, but tool calls can happen in any order | Verifying information retrieval when order doesn’t matter |
| `subset` | Agent calls only tools from reference (no extras) | Ensuring agent doesn’t exceed expected scope |
| `superset` | Agent calls at least the reference tools (extras allowed) | Verifying minimum required actions are taken |

`strict`
`unordered`
`subset`
`superset`
`get_weather`
`from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage, AIMessage, ToolMessage
from agentevals.trajectory.match import create_trajectory_match_evaluator


@tool
def get_weather(city: str):
 """Get weather information for a city."""
 return f"It's 75 degrees and sunny in {city}."

agent = create_agent("claude-sonnet-4-6", tools=[get_weather])`

Strict match

`strict`
`evaluator = create_trajectory_match_evaluator( 
 trajectory_match_mode="strict", 
) 

def test_weather_tool_called_strict():
 result = agent.invoke({
 "messages": [HumanMessage(content="What's the weather in San Francisco?")]
 })

 reference_trajectory = [
 HumanMessage(content="What's the weather in San Francisco?"),
 AIMessage(content="", tool_calls=[
 {"id": "call_1", "name": "get_weather", "args": {"city": "San Francisco"}}
 ]),
 ToolMessage(content="It's 75 degrees and sunny in San Francisco.", tool_call_id="call_1"),
 AIMessage(content="The weather in San Francisco is 75 degrees and sunny."),
 ]

 evaluation = evaluator(
 outputs=result["messages"],
 reference_outputs=reference_trajectory
 )
 # {
 # 'key': 'trajectory_strict_match',
 # 'score': True,
 # 'comment': None,
 # }
 assert evaluation["score"] is True`

Unordered match

`unordered`
`@tool
def get_events(city: str):
 """Get events happening in a city."""
 return f"Concert at the park in {city} tonight."

agent = create_agent("claude-sonnet-4-6", tools=[get_weather, get_events])

evaluator = create_trajectory_match_evaluator( 
 trajectory_match_mode="unordered", 
) 

def test_multiple_tools_any_order():
 result = agent.invoke({
 "messages": [HumanMessage(content="What's happening in SF today?")]
 })

 reference_trajectory = [
 HumanMessage(content="What's happening in SF today?"),
 AIMessage(content="", tool_calls=[
 {"id": "call_1", "name": "get_events", "args": {"city": "SF"}},
 {"id": "call_2", "name": "get_weather", "args": {"city": "SF"}},
 ]),
 ToolMessage(content="Concert at the park in SF tonight.", tool_call_id="call_1"),
 ToolMessage(content="It's 75 degrees and sunny in SF.", tool_call_id="call_2"),
 AIMessage(content="Today in SF: 75 degrees and sunny with a concert at the park tonight."),
 ]

 evaluation = evaluator(
 outputs=result["messages"],
 reference_outputs=reference_trajectory,
 )
 assert evaluation["score"] is True`

Subset and superset match

`superset`
`subset`
`superset`
`subset`
`@tool
def get_detailed_forecast(city: str):
 """Get detailed weather forecast for a city."""
 return f"Detailed forecast for {city}: sunny all week."

agent = create_agent("claude-sonnet-4-6", tools=[get_weather, get_detailed_forecast])

evaluator = create_trajectory_match_evaluator( 
 trajectory_match_mode="superset", 
) 

def test_agent_calls_required_tools_plus_extra():
 result = agent.invoke({
 "messages": [HumanMessage(content="What's the weather in Boston?")]
 })

 # Reference only requires get_weather, but agent may call additional tools
 reference_trajectory = [
 HumanMessage(content="What's the weather in Boston?"),
 AIMessage(content="", tool_calls=[
 {"id": "call_1", "name": "get_weather", "args": {"city": "Boston"}},
 ]),
 ToolMessage(content="It's 75 degrees and sunny in Boston.", tool_call_id="call_1"),
 AIMessage(content="The weather in Boston is 75 degrees and sunny."),
 ]

 evaluation = evaluator(
 outputs=result["messages"],
 reference_outputs=reference_trajectory,
 )
 assert evaluation["score"] is True`
`tool_args_match_mode`
`tool_args_match_overrides`

## LLM-as-judge evaluator

`create_trajectory_llm_as_judge`

Without reference trajectory

`from agentevals.trajectory.llm import create_trajectory_llm_as_judge, TRAJECTORY_ACCURACY_PROMPT

evaluator = create_trajectory_llm_as_judge( 
 model="openai:gpt-5.4-mini", 
 prompt=TRAJECTORY_ACCURACY_PROMPT, 
) 

def test_trajectory_quality():
 result = agent.invoke({
 "messages": [HumanMessage(content="What's the weather in Seattle?")]
 })

 evaluation = evaluator(
 outputs=result["messages"],
 )
 assert evaluation["score"] is True`

With reference trajectory

`TRAJECTORY_ACCURACY_PROMPT_WITH_REFERENCE`
`from agentevals.trajectory.llm import create_trajectory_llm_as_judge, TRAJECTORY_ACCURACY_PROMPT_WITH_REFERENCE

evaluator = create_trajectory_llm_as_judge(
 model="openai:gpt-5.4-mini",
 prompt=TRAJECTORY_ACCURACY_PROMPT_WITH_REFERENCE,
)
evaluation = evaluator(
 outputs=result["messages"],
 reference_outputs=reference_trajectory,
)`

### Async support

`agentevals`
`async`
`create_`

Async judge and evaluator example

`from agentevals.trajectory.llm import create_async_trajectory_llm_as_judge, TRAJECTORY_ACCURACY_PROMPT
from agentevals.trajectory.match import create_async_trajectory_match_evaluator

async_judge = create_async_trajectory_llm_as_judge(
 model="openai:gpt-5.4-mini",
 prompt=TRAJECTORY_ACCURACY_PROMPT,
)

async_evaluator = create_async_trajectory_match_evaluator(
 trajectory_match_mode="strict",
)

async def test_async_evaluation():
 result = await agent.ainvoke({
 "messages": [HumanMessage(content="What's the weather?")]
 })

 evaluation = await async_judge(outputs=result["messages"])
 assert evaluation["score"] is True`

## Run evals in LangSmith

`export LANGSMITH_API_KEY="your_langsmith_api_key"
export LANGSMITH_TRACING="true"`
`evaluate`

Use pytest integration

`import pytest
from langsmith import testing as t
from agentevals.trajectory.llm import create_trajectory_llm_as_judge, TRAJECTORY_ACCURACY_PROMPT

trajectory_evaluator = create_trajectory_llm_as_judge(
 model="openai:gpt-5.4-mini",
 prompt=TRAJECTORY_ACCURACY_PROMPT,
)

@pytest.mark.langsmith
def test_trajectory_accuracy():
 result = agent.invoke({
 "messages": [HumanMessage(content="What's the weather in SF?")]
 })

 reference_trajectory = [
 HumanMessage(content="What's the weather in SF?"),
 AIMessage(content="", tool_calls=[
 {"id": "call_1", "name": "get_weather", "args": {"city": "SF"}},
 ]),
 ToolMessage(content="It's 75 degrees and sunny in SF.", tool_call_id="call_1"),
 AIMessage(content="The weather in SF is 75 degrees and sunny."),
 ]

 t.log_inputs({})
 t.log_outputs({"messages": result["messages"]})
 t.log_reference_outputs({"messages": reference_trajectory})

 trajectory_evaluator(
 outputs=result["messages"],
 reference_outputs=reference_trajectory
 )`
`pytest test_trajectory.py --langsmith-output`

Use the evaluate function

`evaluate`
`{"messages": [...]}`
`{"messages": [...]}`
`from langsmith import Client
from agentevals.trajectory.llm import create_trajectory_llm_as_judge, TRAJECTORY_ACCURACY_PROMPT

client = Client()

trajectory_evaluator = create_trajectory_llm_as_judge(
 model="openai:gpt-5.4-mini",
 prompt=TRAJECTORY_ACCURACY_PROMPT,
)

def run_agent(inputs):
 return agent.invoke(inputs)["messages"]

experiment_results = client.evaluate(
 run_agent,
 data="your_dataset_name",
 evaluators=[trajectory_evaluator]
)`

Was this page helpful?

![light logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-dark-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=5babf1a1962208fd7eed942fa2432ecb)
![dark logo](https://mintcdn.com/langchain-5e9cc07a/nQm-sjd_MByLhgeW/images/brand/langchain-docs-light-blue.png?fit=max&auto=format&n=nQm-sjd_MByLhgeW&q=85&s=0bcd2a1f2599ed228bcedf0f535b45b1)

Resources

Company