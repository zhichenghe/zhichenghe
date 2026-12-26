# Zhicheng He · 贺治诚

Undergraduate in Data Science and Big Data Technology, **East China Normal University** · Shanghai, China  
School of Data Science and Engineering · Expected graduation 2029 · [Email](mailto:zhichenghe40@gmail.com)

I’m interested in **how AI systems respond when users challenge them or tools fail**. In tutoring, I want to understand when a model should revise its judgment. In agent systems, I build software to test what happens when an action is interrupted and retried.

## Research interests

### AI tutoring and model evaluation

*Research question under development* · Can a tutor reassure a student without endorsing a mathematical mistake?

Consider a student who writes `(x + 1)² = x² + 1`. Would a tutor give different feedback if the student added “My teacher says this is correct”? I want to compare responses to matched examples that vary the student's confidence or appeal to authority while keeping the mathematics fixed.

I’m also interested in the reverse error. If a student offers a valid but unfamiliar solution, does a tutor trained to resist pressure become more likely to reject it? I would evaluate false agreement and false rejection separately, alongside whether the tutor gives a useful hint without revealing the answer.

## Selected systems projects

### [mcp-guard-go](https://github.com/zhichenghe/mcp-guard-go) · Reliability for tool-using agents

I built a Go library and standalone proxy for the Model Context Protocol (MCP). It validates tool inputs, limits concurrent calls per tenant, and filters sensitive data from responses. One design question is how to handle duplicate requests when several callers retry the same operation at once.

[Source code](https://github.com/zhichenghe/mcp-guard-go) · [API documentation](https://pkg.go.dev/github.com/zhichenghe/mcp-guard-go) · [Test runs](https://github.com/zhichenghe/mcp-guard-go/actions)

### Recovering interrupted agent workflows

I built a Go and PostgreSQL execution engine that saves progress after each step. To test recovery, I injected rate-limit and service errors, sent duplicate requests, and restarted workers mid-run. I tracked both task completion and duplicate tool calls because a workflow can finish successfully while repeating an external action.

## Selected open-source contributions

| Upstream PR | Contribution |
| :--- | :--- |
| [![Helm #33074 · Merged](https://img.shields.io/badge/Helm_%2333074-Merged-8250DF?style=flat-square&logo=helm&logoColor=white)](https://github.com/helm/helm/pull/33074) | **CNCF Helm** · Disabled HTTP keep-alive in the registry test client. |
| [![mcp-go #1491 · Merged](https://img.shields.io/badge/mcp--go_%231491-Merged-8250DF?style=flat-square&logo=go&logoColor=white)](https://github.com/mark3labs/mcp-go/pull/1491) | **mark3labs/mcp-go** · Made SSE session tool updates atomic for concurrent readers. |

<details>
<summary>Additional pull requests and current status</summary>

<!-- OSS-PRS:START -->
| Upstream Repository | Contribution | PR & Status |
| :--- | :--- | :---: |
| [**helm/helm**](https://github.com/helm/helm)<br /><sub>★ 30.8k · CNCF · K8s</sub> | fix(registry): disable keep-alives in test client transport | <a href="https://github.com/helm/helm/pull/33074"><img src="https://img.shields.io/badge/Merged-%2333074-8957E5?style=flat-square" alt="Merged #33074" /></a> |
| [**mark3labs/mcp-go**](https://github.com/mark3labs/mcp-go)<br /><sub>★ 9.3k · Go MCP SDK</sub> | fix(server): make sseSession tool updates atomic for concurrent readers | <a href="https://github.com/mark3labs/mcp-go/pull/1491"><img src="https://img.shields.io/badge/Merged-%231491-8957E5?style=flat-square" alt="Merged #1491" /></a> |
| [**helm/helm**](https://github.com/helm/helm)<br /><sub>★ 30.8k · CNCF · K8s</sub> | fix(storage/driver): bound sql test timestamp matcher by expectation time | <a href="https://github.com/helm/helm/pull/33073"><img src="https://img.shields.io/badge/Open-%2333073-238636?style=flat-square" alt="Open #33073" /></a> |
| [**helm/helm**](https://github.com/helm/helm)<br /><sub>★ 30.8k · CNCF · K8s</sub> | fix(lint): copy albatross testdata before removing fail.yaml | <a href="https://github.com/helm/helm/pull/33072"><img src="https://img.shields.io/badge/Open-%2333072-238636?style=flat-square" alt="Open #33072" /></a> |
| [**cloudwego/eino**](https://github.com/cloudwego/eino)<br /><sub>★ 14.0k · Go LLM/Agent</sub> | fix(adk): allow resuming ParallelAgent cancelled before spawning sub-agents | <a href="https://github.com/cloudwego/eino/pull/1528"><img src="https://img.shields.io/badge/Open-%231528-238636?style=flat-square" alt="Open #1528" /></a> |
| [**cloudwego/eino**](https://github.com/cloudwego/eino)<br /><sub>★ 14.0k · Go LLM/Agent</sub> | fix(adk/filesystem): close upstream stream and stop forwarding on reader close | <a href="https://github.com/cloudwego/eino/pull/1527"><img src="https://img.shields.io/badge/Open-%231527-238636?style=flat-square" alt="Open #1527" /></a> |
| [**mark3labs/mcp-go**](https://github.com/mark3labs/mcp-go)<br /><sub>★ 9.3k · Go MCP SDK</sub> | fix(server): wait for stdio notification handler to exit on shutdown | <a href="https://github.com/mark3labs/mcp-go/pull/1490"><img src="https://img.shields.io/badge/Open-%231490-238636?style=flat-square" alt="Open #1490" /></a> |
| [**mark3labs/mcp-go**](https://github.com/mark3labs/mcp-go)<br /><sub>★ 9.3k · Go MCP SDK</sub> | fix(server): include Mcp-Session-Id header when initialize upgrades to SSE | <a href="https://github.com/mark3labs/mcp-go/pull/1489"><img src="https://img.shields.io/badge/Open-%231489-238636?style=flat-square" alt="Open #1489" /></a> |
| [**google/adk-go**](https://github.com/google/adk-go)<br /><sub>★ 9.1k · Google Agent Kit</sub> | fix(plugininternal): gate OnAgentErrorCallback panic details on span capture | <a href="https://github.com/google/adk-go/pull/2933"><img src="https://img.shields.io/badge/Open-%232933-238636?style=flat-square" alt="Open #2933" /></a> |
| [**google/adk-go**](https://github.com/google/adk-go)<br /><sub>★ 9.1k · Google Agent Kit</sub> | fix(remoteagent): omit standalone metadata parts from foreign events | <a href="https://github.com/google/adk-go/pull/2932"><img src="https://img.shields.io/badge/Open-%232932-238636?style=flat-square" alt="Open #2932" /></a> |
| [**cloudwego/eino-ext**](https://github.com/cloudwego/eino-ext)<br /><sub>★ 848 · Eino Extensions</sub> | fix(document/parser/pdf): scope font cache per page | <a href="https://github.com/cloudwego/eino-ext/pull/1100"><img src="https://img.shields.io/badge/Open-%231100-238636?style=flat-square" alt="Open #1100" /></a> |
| [**cloudwego/eino-ext**](https://github.com/cloudwego/eino-ext)<br /><sub>★ 848 · Eino Extensions</sub> | feat(openai): support configurable request path suffix | <a href="https://github.com/cloudwego/eino-ext/pull/1079"><img src="https://img.shields.io/badge/Open-%231079-238636?style=flat-square" alt="Open #1079" /></a> |
<!-- OSS-PRS:END -->

</details>

## Industry experience

**3SBio** · AI Agent Engineering Intern · December 2026 – present

I work on tool calling and retrieval for internal AI assistants. My work includes mapping records from multiple sources into a shared schema and validating structured data before it enters the model’s context.
