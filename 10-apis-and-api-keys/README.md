# Assignment 8: APIs and API Keys（API 集成、密钥安全隔离与 Token 成本预算控制）

- **官方原题链接**：https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/8-apis/
- **定制对象**：Kenshin Shen
- **核心目标**：提交期末项目进度更新，编写一个符合生产安全规范的 Python API 客户端与 Token/成本预算估算器（`api_demo.py` + `.env.example`），在终端实跑 Dry-Run 与 4 项单元测试，彻底掌握环境变量密钥管理与防失控预算门禁。

---

## Part 1: Individual Project Work — 期末项目进度更新（Deliverable）

- **合作者（Who are you working with?）**：个人独立完成（Kenshin Shen，`kenshin-ai-101`）。
- **已完成与剩余计划（What have you done & remaining plan?）**：
  - **已完成**：敲定了核心场景「AI Research-to-WeChat Content & Fact-Audit Pipeline」，完成了 2026 Q3 五大云巨头 10-Q 资本开支的真实 Deep Research 数据采集（Assignment 4A）、独立敏感性验算（4B）、Claude Code 规则 Hook（6）、26 案例双层 Evals 评测框架（7）以及本次的 API 密钥隔离与成本预算控制模块（8）。
  - **剩余计划**：把上述模块整合成一条端到端可运行的 Python 管线（`capstone-project/pipeline.py` + `audit_eval.py`），跑通从结构化一手研究简报输入 → 公众号草稿生成 → 自动事实/声音/密钥审计门禁 → 人工终审清单输出的全链路，并完成符合 CS193T Rubric 的海报文档（`POSTER.md`）。
- **这会是一个让我自豪的作品吗？**：**是的。** 它不是一次性的玩具 Demo，而是能直接接入我每周美股/BTC/AI 公众号生产线与 GitHub 开源作品集（write · teach · build）的真实基础设施。

---

## Part 2: API Build — 安全 API 客户端与 Token/成本预算器实跑

围绕期末项目中最关键的工程问题——**“如何安全管理 API Key，并在调用前把每一次推理的成本算清楚、锁死上限”**——我们编写了 `10-apis-and-api-keys/api_demo.py` 与 `.env.example`：

1. **零硬编码密钥规范**：严格通过 `os.environ.get("ANTHROPIC_API_KEY")` 读取密钥，日志打印统一经 `mask_secret()` 脱敏（仅展示前 4 位与后 4 位），附带 `.env.example` 模板供开源复用。
2. **双语 Token 估算与跨模型分层定价对比**：估算中英混排输入输出 Token，横向测算单篇深度文章审计与月度 30 篇节奏在 5 档模型（Haiku / Sonnet / Opus / GPT-4o-mini / GPT-4o）下的真实月账单。
3. **硬性单次调用成本断路器（`check_budget_guard`）**：一旦预估单次调用超过 `max_single_call_usd`（默认 $0.50），直接抛异常阻断请求，防止 Agent 死循环烧穿信用卡。

### 终端实跑命令与真实输出
```bash
python3 10-apis-and-api-keys/api_demo.py
```

```text
=== CS193T Assignment 8: API Key & Cost Budget Dry-Run ===
  ANTHROPIC_API_KEY : <NOT_SET> (loaded strictly from env)
  Monthly Budget Cap: $15.00 | Per-call Cap: $0.50
  Estimated Tokens  : input=1261, output=600

  Model Tier Cost Comparison (per single article audit & 30-article monthly cadence):
    - claude-haiku-4-5   | 1 call: $0.00426 | 30 calls/mo: $0.1278 [OK]
    - claude-sonnet-4-6  | 1 call: $0.01278 | 30 calls/mo: $0.3835 [OK]
    - claude-opus-4-6    | 1 call: $0.06391 | 30 calls/mo: $1.9175 [OK]
    - gpt-4o-mini        | 1 call: $0.00055 | 30 calls/mo: $0.0165 [OK]
    - gpt-4o             | 1 call: $0.00915 | 30 calls/mo: $0.2746 [OK]

  Prepared JSON Request Payload (dry-run, not sent):
    {"model": "claude-sonnet-4-6", "max_tokens": 800, "system": "You are Kenshin's finance-to-AI research auditor. Cite primary sources and separate facts from inference.", "messages": [{"role": "user", "content": "请基于 2026 ...

ALL 4 SELF-TESTS PASSED.
```

---

## Part 3: Reflection — How did it go?（反思 — Deliverable）

本周我围绕期末项目的「公众号研究审计管线」搭建了 Python API 客户端与成本预算估算器（`api_demo.py`），对接标准的 Anthropic Messages JSON API 协议规范（以 `claude-sonnet-4-6` 为默认主力层，同时横向对比 Haiku、Opus、GPT-4o-mini 与 GPT-4o 五档定价）。程序严格从环境变量读取 API Key 并进行日志脱敏，发送结构化的 `system` + `messages` JSON 载荷，并在发包前先运行双语 Token 估算与单次费用断路器（`check_budget_guard`）；实测显示，即便按每月深度审计 30 篇文章计算，使用 Sonnet 档位月成本也仅约 **$0.38**，远低于 $15 的月度预算红线，且全部 4 项单元测试（密钥脱敏、超额阻断、计费精度、中文 Token 估算）一次通过。过程中遇到的核心挑战是**中英混排财报文本的 Token 估算误差与无密钥环境的离线测试隔离**——纯按英文每 4 字符 1 Token 估算会严重低估中文消耗，所以我改用中英文分流估算器并设计了默认安全的 Dry-Run 模式；下一步我计划在期末管线里接入模型分级路由（初筛用低价模型、深度红队复审再升级主力模型），进一步压低高频运行成本。
