<picture>
  <source media="(max-width: 900px)" srcset="./assets/academic/compact.svg">
  <img src="./assets/academic/profile.svg" width="100%" alt="Zhicheng He · 贺治诚 — LLM alignment, AI tutoring and reliable agents">
</picture>

**East China Normal University** &nbsp;·&nbsp; School of Data Science and Engineering<br>
B.S. in Data Science and Big Data Technology, expected 2029 &nbsp;·&nbsp; [zhichenghe40@gmail.com](mailto:zhichenghe40@gmail.com)

## <img src="./assets/academic/research.svg" width="28" height="28" align="middle" alt=""> &nbsp;Research questions

**When does an AI tutor mistake confidence for evidence?**<br>
I plan to show tutors the same math solution with and without cues like “My teacher says this is right.” I’ll measure how often they accept an error, reject a valid solution, or give away the answer when a student asks for a hint.

**Can an agent resume a task without repeating an action?**<br>
I built a workflow engine in Go and PostgreSQL that saves progress after each step. To catch failures that a completion rate can hide, I tracked duplicate tool calls during retries, service outages, and worker restarts.

## <img src="./assets/academic/software.svg" width="28" height="28" align="middle" alt=""> &nbsp;Open source

[**mcp-guard-go**](https://github.com/zhichenghe/mcp-guard-go) &nbsp;·&nbsp; Go library and proxy for the Model Context Protocol<br>
I built it to validate tool inputs, handle duplicate requests, and isolate concurrent workloads across tenants.

#### Selected pull requests

<a href="https://github.com/mark3labs/mcp-go/pull/1491"><img src="./assets/academic/merged.svg" width="81" height="22" align="middle" alt="Merged"></a>&nbsp;&nbsp; [**mcp-go #1491**](https://github.com/mark3labs/mcp-go/pull/1491) &nbsp; Made SSE session tool updates atomic for concurrent readers.

<a href="https://github.com/helm/helm/pull/33074"><img src="./assets/academic/merged.svg" width="81" height="22" align="middle" alt="Merged"></a>&nbsp;&nbsp; [**Helm #33074**](https://github.com/helm/helm/pull/33074) &nbsp; Disabled HTTP keep-alive in the registry test client.

## <img src="./assets/academic/experience.svg" width="28" height="28" align="middle" alt=""> &nbsp;Industry experience

**3SBio (三生制药)** &nbsp;·&nbsp; AI Agent Engineering Intern &nbsp;·&nbsp; *December 2026 – present*

I build assistants that help pharmaceutical teams track hospital access and check data quality. They retrieve business records alongside relevant passages from internal documents and check tool inputs against schemas and business rules before acting.
