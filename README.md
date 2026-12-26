<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
    <img alt="Zhicheng He — AI Agent & Go Systems Engineer" src="./assets/banner-light.svg" width="100%" />
  </picture>

  <br /><br />

  <p>
    <img src="https://img.shields.io/badge/3SBio-AI_Agent_Intern-0E7490?style=flat-square" alt="AI Agent Intern @ 3SBio" />
    <img src="https://img.shields.io/badge/ECNU_%28985%29-DaSE_%C2%B7_GPA_3.72-1F6FEB?style=flat-square&logo=academia&logoColor=white" alt="ECNU DaSE" />
    <a href="https://github.com/zhichenghe/mcp-guard-go">
      <img src="https://img.shields.io/badge/OSS-mcp--guard--go_v0.4.0-8250DF?style=flat-square&logo=go&logoColor=white" alt="mcp-guard-go v0.4.0" />
    </a>
    <a href="mailto:zhichenghe40@gmail.com">
      <img src="https://img.shields.io/badge/Gmail-zhichenghe40%40gmail.com-24292F?style=flat-square&logo=gmail&logoColor=white" alt="Gmail" />
    </a>
    <a href="mailto:2295832638@qq.com">
      <img src="https://img.shields.io/badge/QQ_Mail-2295832638%40qq.com-334155?style=flat-square&logo=minutemailer&logoColor=white" alt="QQ Mail" />
    </a>
  </p>

  <sub>
    <a href="#industry-experience">3SBio Experience</a> &nbsp;·&nbsp;
    <a href="#open-source">Open Source</a> &nbsp;·&nbsp;
    <a href="#mcp-guard-go">mcp-guard-go</a> &nbsp;·&nbsp;
    <a href="#flagship-architecture">Flagship Engine</a> &nbsp;·&nbsp;
    <a href="#technical-stack">Tech Stack</a>
  </sub>
</div>

---

### Merged PRs · 已合并贡献精选

| Upstream PR | Contribution |
| :--- | :--- |
| [![Helm #33074 · Merged](https://img.shields.io/badge/Helm_%2333074-Merged-8250DF?style=flat-square&logo=helm&logoColor=white)](https://github.com/helm/helm/pull/33074) | **CNCF Helm** · Disabled HTTP keep-alive in the registry test client. |
| [![mcp-go #1491 · Merged](https://img.shields.io/badge/mcp--go_%231491-Merged-8250DF?style=flat-square&logo=go&logoColor=white)](https://github.com/mark3labs/mcp-go/pull/1491) | **mark3labs/mcp-go** · Made SSE session tool updates atomic for concurrent readers. |

### Snapshot · 个人概览

| | |
| :--- | :--- |
| **Current Role** | AI Agent Engineering Intern @ **3SBio** (Listed Pharma, AI Digital Intelligence Dept.) · `2026.12 – Present` |
| **Engineering Focus** | **AI Agent Systems** (ReAct state machines, Context Engineering, Hybrid RAG, MCP Guardrails) & **High-Concurrency Go Backend Infrastructure** |
| **Education** | B.S. in Data Science & Big Data Technology, **East China Normal University (ECNU, 985 / Double First-Class)** · Core GPA **3.72**, University Scholarship (`2025 – 2029`) |
| **Open Source** | Author of [**`mcp-guard-go`**](https://github.com/zhichenghe/mcp-guard-go) (`v0.4.0`, zero-dep Go library + sidecar proxy) · Upstream contributor to **CNCF Helm**, **CloudWeGo Eino**, **mark3labs/mcp-go**, and **Google ADK-Go** |
| **Availability** | Open to **AI Agent / Go Backend Engineering Internships** in **Shanghai** (immediate start · 上海随时到岗) |

---

<a id="industry-experience"></a>

### Industry Experience · 实习经历

#### 3SBio (Listed Pharmaceutical Enterprise · 三生制药) — AI Digital Intelligence Dept.
<sub>**AI Agent Engineering Intern · AI Agent 开发实习生** (`2026.12 – Present`) · `AI Agent` · `Go` · `MCP / Tool Calling` · `Hybrid RAG` · `MDM` · `PostgreSQL` · `Redis`</sub>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/enterprise-scope-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/enterprise-scope-light.svg" />
    <img alt="3SBio Enterprise AI Agent Engineering Scope" src="./assets/enterprise-scope-light.svg" width="100%" />
  </picture>
</div>

<br />

- **Multi-Scenario Agent Orchestration**: Core engineering contributor across **6 enterprise business domains** (*Smart Visit, Hospital Access, AI Coaching, GEO Monitoring, Data Governance, Bonus & Points*), building internal workflow orchestration, Context Engineering, and tool-calling pipelines.
- **Unified MDM Entity Context**: Integrated heterogeneous enterprise feeds (`制药-PMO`, `国建-PMO`, `SFE`, external batches) into a unified **MDM Schema** spanning **6 data domains & 23 asset categories** (`HCO / Dept / HCP / Product / Territory`) for high-consistency Agent context injection.
- **Deterministic MCP Tooling & Hybrid RAG**: Encapsulated sensitive operations (visit cadence, hospital access tracking, flow anomaly checks, bonus audit) into schema-validated **MCP tools** with deterministic rule guardrails; built a hybrid *"Structured Metrics + Knowledge Retrieval"* RAG pipeline with async data-contract validation to block dirty context.
- **Low-Latency Go Agent Backend**: Developed high-availability **Go** Agent services and async scheduling APIs, optimizing context assembly and tool latency via **Redis multi-level caching** and **PostgreSQL composite indexes**.

<details>
<summary><strong>中文实习详情 · Chinese Details</strong></summary>

- **多场景 Agent 内部研发与编排**：核心参与企业级 AI 平台 **6 大业务场景**（智能拜访、医院准入、AI 陪练、GEO 监测、数据治理、奖金积分）的 Agent 编排、上下文工程与工具调用链路落地。
- **Agent 数据底座与实体上下文构建**：打通 `制药-PMO`、`国建-PMO`、`SFE` 等多源异构数据，参与统一 **MDM Schema** 建设（覆盖 **6 大数据域、23 类核心资产**），为 Agent 推理提供高一致性实体上下文。
- **MCP 工具封装与防脏上下文治理**：将高敏业务能力抽象为标准化 MCP / Function Calling 工具并施加确定性规则护栏；构建「结构化指标 + 知识库检索」混合 RAG，并通过异步清洗与数据契约校验防止脏数据污染 Prompt。
- **Agent 后端服务化与低延迟响应**：基于 **Go** 开发高可用 Agent 后端与异步任务调度接口，结合 **Redis 多级缓存**与 **PostgreSQL 组合索引**优化多场景并发下的上下文组装与调用延迟。

</details>

---

<a id="open-source"></a>

### Open Source & Upstream Impact · 开源项目与社区贡献

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/oss-impact-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/oss-impact-light.svg" />
    <img alt="Open Source Impact Telemetry" src="./assets/oss-impact-light.svg" width="100%" />
  </picture>
</div>

<br />

<a id="mcp-guard-go"></a>

#### Featured Open-Source Library · 原创开源库

> **[`zhichenghe/mcp-guard-go`](https://github.com/zhichenghe/mcp-guard-go)** &nbsp;
> [![CI](https://github.com/zhichenghe/mcp-guard-go/actions/workflows/ci.yml/badge.svg)](https://github.com/zhichenghe/mcp-guard-go/actions/workflows/ci.yml)
> [![Go Reference](https://pkg.go.dev/badge/github.com/zhichenghe/mcp-guard-go.svg)](https://pkg.go.dev/github.com/zhichenghe/mcp-guard-go)
> [![Release](https://img.shields.io/badge/Release-v0.4.0-1F6FEB?style=flat-square)](https://github.com/zhichenghe/mcp-guard-go/releases/latest)
> ![Zero Dependencies](https://img.shields.io/badge/deps-zero_%28stdlib%29-1A7F37?style=flat-square)
> ![Benchmark](https://img.shields.io/badge/pipeline-723_ns%2Fop-8250DF?style=flat-square)
> ![Fuzzing](https://img.shields.io/badge/fuzz-817k%2B_%C2%B7_-race_clean-0E7490?style=flat-square)
>
> **Zero-dependency full-duplex security & multi-tenant reliability middleware + standalone sidecar proxy (`mcp-guard-proxy`) for MCP (`JSON-RPC 2.0`) and AI Agent tool-calling pipelines.**
> <sub>面向 Go MCP 与 AI Agent 工具调用链路的零外部依赖全双工护栏库与独立 Sidecar 代理（兼容 Python FastMCP / TypeScript / Go / Rust MCP 服务端）。</sub>

| Layer | Capabilities & Verified Benchmarks |
| :--- | :--- |
| **Ingress Guardrails** | Tool Policy ACL (**`110 ns/op`**) · FastMCP/Pydantic/Zod `inputSchema` validation (`anyOf`/`oneOf`/nullable) · Singleflight + TTL Idempotency (**`202 ns/op`**) · Token-Bucket Rate Limiting · Bounded-Memory Session Budgets · Per-Tenant Bulkhead · 3-State Circuit Breakers + Timeouts + Full-Jitter Retries |
| **Egress & MCP Spec** | Secret/PII Redaction & Context-Size Cap **before caching** (**`4.94 µs/op`** full pipeline) · Live Streamable HTTP **SSE** · `result.isError: true` awareness · JSON-RPC 2.0 batch support · Zero-dep **Prometheus `/metrics`** + `slog` audit hooks |
| **Deployment & Proof** | Drop-in **HTTP Server Middleware / Client `RoundTripper` / `stdio`** + standalone **`cmd/mcp-guard-proxy`** sidecar (`SIGTERM` graceful drain, `/healthz`) · **`go test -race` 80.3% coverage** & **`817k+` fuzz executions** clean |

```bash
# Go library (zero external dependencies)
go get github.com/zhichenghe/mcp-guard-go

# Standalone sidecar proxy in front of any Python / TypeScript / Rust / Go MCP server
go install github.com/zhichenghe/mcp-guard-go/cmd/mcp-guard-proxy@latest
mcp-guard-proxy --listen :8080 --upstream http://127.0.0.1:3000 --config guard.example.json
```

#### Upstream Pull Requests · 上游社区 PR 贡献 <sub>*(auto-synced daily)*</sub>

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

---

<a id="flagship-architecture"></a>

### Flagship Architecture · 核心系统架构

#### High-Reliability Distributed AI Agent Async Orchestration & Tool-Calling Engine
<sub>**高可靠分布式 AI Agent 异步编排与工具调用引擎** · Architecture & Core Development (`2026.06 – 2026.08`) · `Go stdlib` · `PostgreSQL` · `SSE` · `MCP (JSON-RPC 2.0)` · `Bulkhead` · `Docker`</sub>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-light.svg" />
    <img alt="Distributed AI Agent Orchestration Engine Architecture" src="./assets/architecture-light.svg" width="100%" />
  </picture>
  <br /><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/project-metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/project-metrics-light.svg" />
    <img alt="Agent Orchestration Engine Benchmark Metrics" src="./assets/project-metrics-light.svg" width="100%" />
  </picture>
</div>

<br />

Engineered from scratch on **Go stdlib + PostgreSQL** for long-running multi-step AI Agents and multi-tenant tool execution — eliminating LLM rate-limit jitter, duplicate token burn after restarts, and noisy-neighbor cascading stalls:

- **Peak-Shaving Ingress & Lock-Free Scheduling**: Decoupled request intake via *idempotent persistence + instant `202 Accepted` + Worker Pool + SSE streaming* (**92k QPS**, **P99 2.12ms**). Replaced single-row locks with PostgreSQL `FOR UPDATE SKIP LOCKED` batch claiming and partial indexes, scaling 16-worker throughput (1.5ms DB RTT) from `565/s` to **`52,034/s` (92.1×)**.
- **Durable Checkpoints & Tool Idempotency**: Built a ReAct multi-step state machine with **step-level durable checkpoints**, integrating OpenAI-compatible (`/v1/chat/completions`) and **MCP (`JSON-RPC 2.0`)** tool gateways with idempotency keys and `MaxSteps` / token-budget guardrails.
- **Rate-Limit Resilience & Tenant Isolation**: Implemented exponential backoff with **Full Jitter** + DLQ batch replay for LLM `429/503` spikes; designed per-tenant **Bulkhead** concurrency quotas and 3-state circuit breakers, holding healthy tenants at `200/200` completion (**tool P99 < 1ms**) under slow-tool flooding.
- **Two-Phase Graceful Shutdown & Chaos Verification**: Split claim vs. execution contexts (drain claims first, flush active checkpoints before exit), `go test -race` clean. Under `30% 429/503` faults + `30` duplicate requests + mid-flight restarts: **`200/200` (100%)** completion, **0 duplicate tool calls** (`198` steps resumed).

<details>
<summary><strong>中文架构亮点 · Chinese Summary</strong></summary>

- **接入削峰与无锁并发调度**：通过「幂等落库 + `202 Accepted` 即时响应 + Worker Pool + SSE 流式推送」解耦长耗时推理路径（**92k QPS**，**P99 2.12ms**）；以 PostgreSQL `FOR UPDATE SKIP LOCKED` 批量认领 + 部分索引替代单行锁，16 协程（1.5ms DB RTT）调度吞吐从 `565/s` 提升至 **`52,034/s`（92.1×）**。
- **断点持久化与工具幂等**：实现步骤级持久化 Checkpoint 的 ReAct 状态机，统一接入 OpenAI 协议与 MCP (`JSON-RPC 2.0`) 工具网关，结合幂等键与步数/Token 预算护栏防止死循环与重复副作用。
- **抗限流重试与多租户舱壁隔离**：引入 Full Jitter 指数退避与死信队列批量重放抗 LLM `429/503` 抖动；以租户级 Bulkhead 配额与三态熔断器隔离慢工具故障，保障健康租户 **`200/200` 完成（工具调用 P99 < 1ms）**。
- **两阶段优雅停机与混沌演练**：隔离认领与执行 `context`，停机前先停领再落盘当前步 Checkpoint；在 `30% 429/503` 注入 + `30` 并发重放 + 中途强重启下实现 **`200/200`（100%）完成、0 重复调用（198 步断点续跑）**。

</details>

---

<a id="technical-stack"></a>

### Technical Stack & Principles · 技术栈与工程实践

| Domain | Core Stack & Systems Depth |
| :--- | :--- |
| **AI Agent & Protocols** | ![MCP](https://img.shields.io/badge/MCP_%28JSON--RPC_2.0%29-0F172A?style=flat-square) ![OpenAI](https://img.shields.io/badge/OpenAI_Protocol-10A37F?style=flat-square) ![ADK-Go](https://img.shields.io/badge/Google_ADK--Go-1F6FEB?style=flat-square&logo=google&logoColor=white) ![Eino](https://img.shields.io/badge/CloudWeGo_Eino-1D4ED8?style=flat-square&logo=go&logoColor=white) <br /> ReAct State Machines · Context Engineering · Hybrid RAG · Tool Calling & Deterministic Guardrails |
| **Go & Concurrency** | ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Gin](https://img.shields.io/badge/Gin-008ECF?style=flat-square&logo=go&logoColor=white) ![SSE](https://img.shields.io/badge/SSE_Streaming-334155?style=flat-square) ![gRPC](https://img.shields.io/badge/gRPC_%2F_Protobuf-244C5A?style=flat-square) <br /> GMP Scheduler · Escape Analysis · GC Tuning · Channel & Context · `net/http` · `httputil.ReverseProxy` |
| **Database & Cache** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) <br /> B+Tree & Partial Indexes · MVCC · `FOR UPDATE SKIP LOCKED` · ZSET Delay Queue · Lua Atomic Scripts · Multi-Level Cache |
| **Systems & Verification** | ![Linux](https://img.shields.io/badge/Linux-334155?style=flat-square&logo=linux&logoColor=white) ![Docker](https://img.shields.io/badge/Docker_%2F_Compose-2496ED?style=flat-square&logo=docker&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![Shell](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white) <br /> Virtual Memory · CPU Cache Locality · I/O Multiplexing · `pprof` Flamegraphs · `go test -race` · Go Fuzzing · `wrk` Chaos Benchmarks |

> **Engineering Tenets · 工程信条**
> - **Verify Concurrency Rigorously**: Gate every concurrent path with `go test -race`, Go fuzz testing, and chaos-injected fault benchmarks.
> - **Debug from First Principles**: Trace latency cliffs and edge bugs directly through `pprof` flamegraphs, execution plans, and upstream source code.
> - **Ship Zero-Bloat Abstractions**: Prefer clean Go stdlib foundations, bounded memory, and deterministic contracts over fragile framework magic.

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
  <sub>Open to AI Agent &amp; Go Backend Internships in Shanghai &nbsp;·&nbsp; <a href="mailto:zhichenghe40@gmail.com">zhichenghe40@gmail.com</a> &nbsp;·&nbsp; <a href="mailto:2295832638@qq.com">2295832638@qq.com</a></sub>
</div>
