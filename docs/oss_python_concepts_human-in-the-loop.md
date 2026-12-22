SOURCE_URL: https://docs.langchain.com/oss/python/concepts/human-in-the-loop

[in](https://reference.langchain.com/python/langchain/agents/middleware/human_in_the_loop/HumanInTheLoopMiddleware)

`HumanInTheLoopMiddleware`

[LangChain](https://docs.langchain.com/oss/python/langchain/human-in-the-loop), or with the

`interrupt_on` parameter in

[Deep Agents](https://docs.langchain.com/oss/python/deepagents/human-in-the-loop). The middleware pauses in one of two modes:

- **Per-call**: One pause for each tool call that needs review.
- **Batched**: One pause per model turn, covering every tool call in that turn. Batched mode is the current default.

Per-call mode requires

`langchain>=1.4.6`. Deep Agents uses batched mode.

## Follow an approval from pause to resume

Every approval follows the same steps in either mode:

1. The model proposes one or more tool calls.
2. The middleware checks each call against your `interrupt_on` policy. Calls that need review pause the agent with an [interrupt](https://reference.langchain.com/python/langgraph/types/interrupt).
3. The [checkpointer](https://docs.langchain.com/oss/python/langgraph/persistence) saves the agent’s state, so the run can stop and resume later, even in another process.
4. Your application shows the pending calls to a reviewer and collects a decision for each one.
5. You resume the agent with a `Command(resume=...)`. The middleware applies each decision, and the agent continues.

`write_file` allows every decision type. `execute_sql` allows only `approve` and `reject`. `read_data` runs without review. In one turn, the model calls all three.

## Review each tool call separately

In per-call mode, each tool call that needs review pauses on its own as it starts: Each interrupt value describes one call and has `type: "tool_approval"`. The `execute_sql` interrupt looks like this:

[, a JSON schema of the answers that call accepts. For](https://docs.langchain.com/oss/python/langgraph/interrupts#define-an-interrupt-response-schema)

`response_schemaexecute_sql`, the schema allows `approve` and `reject`. For `write_file`, it also allows `respond` and `edit`. The `edit` branch includes `write_file`’s own argument schema. Clients can render a form from the schema instead of hardcoding the decision types. The

[LangChain guide](https://docs.langchain.com/oss/python/langchain/human-in-the-loop#read-the-response-schema)shows the schema for each decision type. You answer each interrupt with one decision, keyed by the interrupt’s ID:

## Review a whole turn at once

In batched mode, the middleware pauses once after the model responds, before any tool runs. `read_data` waits for the review too, even though it is not gated. One interrupt lists every gated call in `action_requests`, and each call’s allowed decisions in a separate `review_configs` list: `action_requests`: `response_schema`. The middleware checks each decision only when it applies it, after LangGraph has saved the answer.

## Compare batched-mode problems

Batched mode matches answers to calls by position, and checks each answer only after saving it. Each row shows a problem the example agent hits in batched mode, and how per-call mode avoids it:

## Choose an interrupt mode

[. Per-call mode also changes how middleware order and multi-answer resumes behave. Before you switch, read](https://docs.langchain.com/oss/python/langchain/frontend/human-in-the-loop)

`useStream` approval pattern

[Order middleware for per-call review](https://docs.langchain.com/oss/python/langchain/human-in-the-loop#order-middleware-for-per-call-review)and

[Resume each call by ID](https://docs.langchain.com/oss/python/langchain/human-in-the-loop#resume-each-call-by-id).

## See also

- [Human-in-the-loop in LangChain](https://docs.langchain.com/oss/python/langchain/human-in-the-loop): configure the middleware and answer each decision type.
- [Human-in-the-loop in Deep Agents](https://docs.langchain.com/oss/python/deepagents/human-in-the-loop): approvals for deep agents and their subagents.
- [Define an interrupt response schema](https://docs.langchain.com/oss/python/langgraph/interrupts#define-an-interrupt-response-schema): how LangGraph checks resume values.

[Connect these docs](https://docs.langchain.com/use-these-docs)to your agent of choice via MCP for real-time answers.