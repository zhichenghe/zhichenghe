<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img alt="Zhicheng He Banner" src="./assets/banner-light.svg" width="100%" />
  </picture>

  <br /><br />

  <p>
    <img src="https://img.shields.io/badge/ECNU_(985)-DaSE_Undergrad-1F6FEB?style=flat-square&logo=academia&logoColor=white" alt="ECNU DaSE" />
    <img src="https://img.shields.io/badge/Intern-3SBio_AI_Agent-0E7490?style=flat-square" alt="AI Agent Intern @ 3SBio" />
    <img src="https://img.shields.io/badge/Location-Shanghai%2C%20China-24292F?style=flat-square" alt="Shanghai, China" />
    <a href="mailto:2295832638@qq.com">
      <img src="https://img.shields.io/badge/Email-2295832638%40qq.com-334155?style=flat-square&logo=minutemailer&logoColor=white" alt="Email" />
    </a>
  </p>
</div>

---

### About Me · 关于我

- **Education / 教育背景**：B.S. in **Data Science and Big Data Technology**, School of Data Science and Engineering (**DaSE**), **East China Normal University (ECNU, 985 / Double First-Class)** (`2025.09 – 2029.06`) · Core GPA **3.72**, University Scholarship · 华东师范大学（985/双一流）数据科学与工程学院本科在读，核心绩点 3.72，获校级奖学金。
- **Core Focus / 技术聚焦**：**AI Agent Engineering** (ReAct state machines, Context Engineering, RAG, MCP / Tool Calling, Guardrails) & **High-Concurrency Go Backend Systems** · 专注于 **AI Agent 工程化** 与 **Go 高并发后端架构**。
- **CS Foundations / 底层基础**：Computer Systems, Data Structures & Algorithms, Operating Systems, Computer Networks, Database Internals, Distributed Systems · 扎实掌握计算机系统、操作系统、计算机网络、数据库内核与分布式系统原理。
- **Open to Work / 实习意向**：Looking for **AI Agent / Go Backend Engineering Internships** in **Shanghai** (available immediately) · 寻找上海 **AI Agent / Go 后端开发实习**（随时到岗）。

---

### Experience · 实习经历

#### 3SBio (Listed Pharmaceutical Enterprise) — AI Digital Intelligence Dept. · AI Agent Engineering Intern
**三生制药（主板上市药企）— AI 数智部门 · AI Agent 开发实习生** (`2026.12 – Present`)  
`AI Agent` · `Go` · `MCP / Tool Calling` · `RAG / Context Engineering` · `MDM` · `PostgreSQL` · `Redis`

- **Multi-Scenario Agent Orchestration / 多场景 Agent 内部研发与编排**：Core contributor to the enterprise AI platform's Agent engineering across **6 business domains** (*Smart Visit, Hospital Access, AI Coaching, GEO Monitoring, Data Governance, Bonus & Points*), delivering internal workflow orchestration, Context Engineering, and tool-calling pipelines.
- **Agent Data Foundation & Entity Context / Agent 数据底座与实体上下文构建**：Integrated heterogeneous data sources (`制药-PMO`, `国建-PMO`, `SFE`, external market batches) and helped design a unified **MDM Schema** covering **6 data domains and 23 asset categories** (`HCO / Department / HCP / Product / Territory`), supplying high-consistency entity profiles and structured context injection for Agent reasoning.
- **MCP Tooling & Deterministic Guardrails / MCP 工具封装与确定性护栏**：Abstracted high-sensitivity workflows (visit cadence advice, hospital access tracking, flow anomaly verification, bonus calculation & audit) into standardized **MCP / Function Calling** tools with strict Schema validation and deterministic rule guardrails to ensure accuracy and controllability.
- **Hybrid RAG & Anti-Dirty-Context Governance / RAG 知识增强与防脏上下文治理**：Built a hybrid **"Structured Metrics + Knowledge Base Retrieval"** RAG pipeline for product knowledge, inventory/flow, and GEO evidence; designed async data cleaning and contract checks between manual sheets and automated calculations to prevent dirty data from polluting prompts or results.
- **Low-Latency Agent Backend / Agent 后端服务化与低延迟响应**：Built high-availability **Go** Agent backend services and async task-scheduling APIs, optimizing context assembly and tool execution latency with **Redis multi-level caching** and **PostgreSQL composite indexes** under concurrent multi-scenario traffic.

---

### Featured Project · 核心项目架构

#### High-Reliability Distributed AI Agent Async Orchestration & Tool-Calling Engine
**高可靠分布式 AI Agent 异步编排与工具调用引擎** · Architecture & Core Development (`2026.06 – 2026.08`)  
`Go` · `net/http` · `SSE` · `PostgreSQL` · `MCP (JSON-RPC 2.0)` · `Bulkhead` · `Docker`

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/project-metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/project-metrics-light.svg" />
    <img alt="Agent Orchestration Engine Benchmark Metrics" src="./assets/project-metrics-light.svg" width="100%" />
  </picture>
</div>

<br />

Built from scratch with the **Go standard library + PostgreSQL** for long-running multi-step AI Agents and multi-tenant tool execution — solving LLM rate-limit jitter, duplicate token burn after process restarts, and noisy-neighbor slow-tool cascading failures:

- **Peak-Shaving Ingress & Lock-Free Scheduling / 接入削峰与无锁并发调度**：Decoupled the critical path via *idempotent persistence + instant `202 Accepted` + Worker Pool + SSE streaming* (**92k QPS**, **P99 2.12ms**). Replaced single-row locks with PostgreSQL `FOR UPDATE SKIP LOCKED` batch claiming and partial indexes, lifting 16-worker scheduling throughput (1.5ms DB RTT) from `565/s` to **`52,034/s` (92.1×)**.
- **Durable Checkpoint & Tool Idempotency / 断点持久化与工具幂等**：Implemented a ReAct multi-step state machine with **step-level durable checkpoints**, integrating OpenAI-compatible (`/v1/chat/completions`) and **MCP (`JSON-RPC 2.0`)** tool gateways with idempotency keys and `MaxSteps` / token-budget Guardrails to prevent runaway loops and duplicate side effects.
- **Rate-Limit Resilience & Tenant Isolation / 抗限流重试与多租户舱壁隔离**：Built exponential backoff with **Full Jitter** + DLQ batch replay for LLM `429/503` spikes; designed per-tenant **Bulkhead** concurrency quotas and half-open circuit breakers, keeping healthy tenants at `200/200` completion (**tool call P99 < 1ms**) under sustained slow-tool blocking.
- **Two-Phase Graceful Shutdown & Chaos Testing / 两阶段优雅停机与混沌演练**：Separated claim vs. in-flight execution `context` (stop claiming first, then flush current-step checkpoints), verified race-free with `go test -race`. Under `30% 429/503` faults + `30` duplicate requests + mid-flight restarts, achieved **`200/200` (100%)** completion with **0 duplicate tool calls** (`198` steps resumed from checkpoints).

---

### Open Source & Projects · 开源项目与社区贡献

#### Original Open-Source Library · 原创开源库

- [**zhichenghe/mcp-guard-go**](https://github.com/zhichenghe/mcp-guard-go) [![CI](https://github.com/zhichenghe/mcp-guard-go/actions/workflows/ci.yml/badge.svg)](https://github.com/zhichenghe/mcp-guard-go/actions/workflows/ci.yml) [![Go Reference](https://pkg.go.dev/badge/github.com/zhichenghe/mcp-guard-go.svg)](https://pkg.go.dev/github.com/zhichenghe/mcp-guard-go)  
  Zero-dependency deterministic guardrails & multi-tenant reliability middleware for Go MCP (`JSON-RPC 2.0`) and AI Agent tool execution — JSON Schema validation, in-flight singleflight + TTL idempotency, per-tenant Bulkhead, 3-state circuit breaker, and session step/token budgets (`870 ns/op` full pipeline, `go test -race` clean).  
  面向 Go MCP 与 AI Agent 工具调用的零外部依赖护栏与多租户隔离中间件库。

#### Upstream Community Contributions · 社区 PR 贡献

| Project | Contribution | PR |
| :--- | :--- | :--- |
| [**cloudwego/eino**](https://github.com/cloudwego/eino) | Fix upstream stream & goroutine leak in streaming execute middleware on reader close / error / EOF | [#1527](https://github.com/cloudwego/eino/pull/1527) |
| [**google/adk-go**](https://github.com/google/adk-go) | Fix remote agent event handling by omitting standalone metadata parts from foreign events | [#2932](https://github.com/google/adk-go/pull/2932) |
| [**cloudwego/eino-ext**](https://github.com/cloudwego/eino-ext) | Support configurable request path suffix in OpenAI model extension | [#1079](https://github.com/cloudwego/eino-ext/pull/1079) |

---

### Technical Skills · 专业技能

| Domain | Stack & Capabilities |
| :--- | :--- |
| **AI Agent & Protocols** | ![MCP](https://img.shields.io/badge/MCP_(JSON--RPC_2.0)-0F172A?style=flat-square) ![OpenAI Protocol](https://img.shields.io/badge/OpenAI_Compatible-10A37F?style=flat-square) ![ADK-Go](https://img.shields.io/badge/Google_ADK--Go-4285F4?style=flat-square&logo=google&logoColor=white) ![CloudWeGo Eino](https://img.shields.io/badge/CloudWeGo_Eino-1D4ED8?style=flat-square&logo=go&logoColor=white) <br /> ReAct State Machines · Context Engineering · RAG · Tool Calling & Guardrails |
| **Go & Concurrency** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Gin](https://img.shields.io/badge/Gin-008ECF?style=flat-square&logo=go&logoColor=white) ![SSE](https://img.shields.io/badge/SSE_Streaming-334155?style=flat-square) ![gRPC](https://img.shields.io/badge/gRPC_%2F_Protobuf-244C5A?style=flat-square) <br /> GMP Scheduler · Escape Analysis · GC · Channel & Context · `net/http` · `httputil.ReverseProxy` |
| **Database & Cache** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) <br /> B+Tree & Partial Indexes · MVCC · `FOR UPDATE SKIP LOCKED` · ZSET Delay Queue · Lua Atomic Scripts · Multi-Level Caching |
| **Systems & Tooling** | ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Docker](https://img.shields.io/badge/Docker_%2F_Compose-2496ED?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![Shell](https://img.shields.io/badge/Shell-4EAA25?style=flat-square&logo=gnubash&logoColor=white) <br /> Virtual Memory · CPU Cache Locality · I/O Multiplexing · `pprof` Flamegraphs · `go test -race` · `wrk` |

---

### Engineering Practice · 工程实践

- **Test-Driven & Verifiable / 测试驱动与工程规范**：Concurrency unit tests, `go test -race` race detection, controlled-variable load benchmarks, clean interface contracts, and containerized delivery via Docker Compose.
- **Root-Cause & Systems Mindset / 根因排障与底层思维**：Pinpointing concurrency bugs and latency cliffs via `pprof` flamegraphs, network analysis, and reading primary English docs & upstream open-source codebases directly.
- **High-Leverage Execution / 高效研发与交付**：Strong domain abstraction, AI-assisted edge-case testing & code review workflows, reliable delivery under pressure.

---

### Contribution Activity · 贡献动态

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zhichenghe/zhichenghe/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/zhichenghe/zhichenghe/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Grid Snake Animation" src="https://raw.githubusercontent.com/zhichenghe/zhichenghe/output/github-contribution-grid-snake.svg" />
  </picture>
</div>

---

<div align="center">
  <sub>Open to AI Agent &amp; Go Backend Internships in Shanghai · Reach out at <a href="mailto:2295832638@qq.com">2295832638@qq.com</a></sub>
</div>
