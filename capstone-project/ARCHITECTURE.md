# System Architecture: AI Research-to-WeChat Content & Fact-Audit Pipeline

- **作者**：Kenshin Shen（GitHub `kenshin-ai-101`）
- **课程项目**：Stanford CS193T: Thinking with AI (Autumn 2026) — Capstone Term Project
- **核心理念**：把整门课 11 份作业学到的关键工程机制（上下文策展、一手溯源、独立代码验算、最小权限、可执行 Hook、黄金评测集、API 预算断路器、保持个人声音）整合为一条**面向中文美股/BTC/AI 公众号生产线的可复用、可审计半自动 AI 管线**。

---

## 1. 五阶段系统架构（5-Stage Pipeline）

```text
[一手研究简报 JSON] + [人工裸写 200 字核心判断]
          │
          ▼
Stage 1: Source-Tier & Arithmetic Verifier (纯确定性 Python，零 LLM 幻觉)
  - 校验来源 URL 非占位符（阻断 example.com / localhost / 非 https）
  - 逐行验算 OCF - CapEx == FCF 与合计 CapEx/OCF 比例
          │
          ▼
Stage 2: Token & Cost Budget Pre-Flight Guard (API 预算断路器)
  - 中英混排双语 Token 估算 + 按模型档位核算单次费用
  - 超过 per_call_cap_usd ($0.50) 直接阻断，防止 Agent 死循环烧账单
          │
          ▼
Stage 3: Structured WeChat Draft Synthesis (人声优先 + 事实/推断物理分层)
  - 锁定「一、核心判断」槽位仅接受人类裸写底稿（绝不让 AI 代拟立场）
  - 自动生成带内联来源链接的「二、一手事实层」与「三、口径盲区与风险提示」
          │
          ▼
Stage 4: 4-Layer Fact, Secret, Voice & Anti-Sycophancy Audit Gate
  - Layer A: 密钥泄露扫描（sk- / ghp_ / AIza）
  - Layer B: 财务/百分比段落引用覆盖检查（无真实链接即阻断）
  - Layer C: 去“AI 味”套话拦截（禁止公关腔与模板开场）
  - Layer D: 反迎合与合规门禁（拦截无依据买卖/清仓建议）
          │
          ▼
Stage 5: Artifact Export & Human-in-the-Loop Sign-Off
  - 输出 sample_outputs/wechat_draft.md + audit_report.json
  - 强制附带「四、人工终审门禁清单」（抽检 SEC 10-Q 原件与融资租赁附注后才可发布）
```

---

## 2. 人工在环关口（Human-in-the-Loop Checkpoints）

| 关口位置 | 由谁负责？ | 为什么不能交给 AI？ |
| :--- | :--- | :--- |
| **Checkpoint 1：信息源准入（入库前）** | Kenshin（人工策展） | 防止 Assignment 3 投毒实验中的情绪化自媒体混入事实语料库。 |
| **Checkpoint 2：开头 200 字核心判断** | Kenshin（无 AI 裸写） | 保持个人声音与独立思考肌肉（Assignment 1/2/9 技能烟雾报警器）。 |
| **Checkpoint 3：发布前 SEC 原件抽检与终审** | Kenshin（对照清单勾选） | 确定性规则能拦截算术错误与缺失链接，但无法替代人对融资租赁附注与市场语境的最终问责（Accountability）。 |

---

## 3. Token / 成本预算模型（Cost & Budget Model）

- **默认分层路由策略**：
  - 确定性算术验算、格式排版、4 层基础审计门禁：**$0.00（纯本地 Python 执行）**。
  - 若扩展接入 LLM 语义红队复审（拦截类似 Assignment 7 中 `hidden_05` 的隐晦杠杆鼓吹）：
    - 单篇（~1,800 input / 1,200 output tokens）使用 `claude-sonnet-4-6` 约 **$0.02231 / 篇**；按月产 30 篇深度文章计，月账单仅约 **$0.67**，远低于 $15.00 月度预算上限。
    - 强制单次上限断路器 `per_call_cap_usd = $0.50`，杜绝异常重试导致账单失控。

---

## 4. 审计与问责机制（Audit & Accountability Safeguards）

- **每次运行必留存 `audit_report.json`**：完整记录输入文件、算术验算结果、费用预检、拦截明细与 `human_signoff_required: true` 标记。
- **永不自动发布到公众号**：本管线只输出本地审定草稿，严格遵守最小权限原则（Assignment 5A/5B），所有对外公开发布行为必须由作者本人审阅签字后手动执行。
