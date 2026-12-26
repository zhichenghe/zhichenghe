# Zhicheng He · 贺治诚

Undergraduate in Data Science and Big Data Technology, East China Normal University  
School of Data Science and Engineering · Class of 2029 · [Email](mailto:zhichenghe40@gmail.com)

My research interests are **LLM alignment, AI tutoring, and reliable tool use**.

## Research questions

**When does an AI tutor mistake confidence for evidence?** I plan to compare feedback on identical mathematical solutions presented with different levels of confidence or appeals to authority. I want to measure two errors separately — endorsing incorrect reasoning and rejecting a valid solution. I also want to test whether tutors can offer supportive hints without giving away the answer.

**Can an agent recover from an interruption without repeating an action?** I built a Go and PostgreSQL workflow engine with step-level checkpoints. In tests with duplicate requests, service failures, and worker restarts, I tracked both completion and repeated tool calls. A task can finish successfully even when the agent performs the same action twice.

## Research software and open source

[**mcp-guard-go**](https://github.com/zhichenghe/mcp-guard-go) · I built this Go library and proxy to validate tool inputs, handle duplicate requests, and isolate concurrent workloads in agents that use the Model Context Protocol.

### Selected merged pull requests

| Upstream PR | Contribution |
| :--- | :--- |
| [![Helm #33074 · Merged](https://img.shields.io/badge/Helm_%2333074-Merged-8250DF?style=flat-square&logo=helm&logoColor=white)](https://github.com/helm/helm/pull/33074) | **CNCF Helm** · Disabled HTTP keep-alive in the registry test client. |
| [![mcp-go #1491 · Merged](https://img.shields.io/badge/mcp--go_%231491-Merged-8250DF?style=flat-square&logo=go&logoColor=white)](https://github.com/mark3labs/mcp-go/pull/1491) | **mark3labs/mcp-go** · Made SSE session tool updates atomic for concurrent readers. |

## Industry experience

**3SBio (三生制药)** · AI Agent Engineering Intern · December 2026 – present

- Develop AI assistants that help pharmaceutical teams track hospital access and check data quality.
- Build retrieval pipelines that combine structured business records with relevant passages from internal documents.
- Validate tool inputs against schemas and enforce business rules before agents execute actions.
