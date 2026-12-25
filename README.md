# Stanford CS193T: Thinking with AI (Autumn 2026) — 完整 11 份作业与期末项目交付总览

- **定制对象**：Kenshin Shen（金融转型 AI｜美股与 Bitcoin 投资者｜公众号「write · teach · build」创作者｜GitHub `kenshin-ai-101`）
- **官方课程主页**：https://web.stanford.edu/class/cs193t/
- **官方作业总表**：https://web.stanford.edu/class/cs193t/assignments/
- **原始官方链接与抓取索引**：[`sources.md`](./sources.md)（含课程主页、作业总表与全部官方作业链接）
- **完成日期**：2026-12-25

---

## 一、全部 11 份实操作业完成清单

| # | 官方作业名称 | 目录与主文档 | 核心产出 / 可运行代码 | 关键收获与运行方式 |
| :-: | :--- | :--- | :--- | :--- |
| 01 | **Assignment 1: AI Foundations** | [`01-ai-foundations/README.md`](./01-ai-foundations/README.md) | 抗施压零幻觉开场 Prompt、3 轮压力测试分析、个人 AI Honor Code、3 条技能退化“烟雾报警器” | 仅靠严厉口头提示无法根治模型讨好退让与幻觉，必须靠外部验证与工作流隔离。 |
| 02 | **Assignment 2: Models + Prompting** | [`02-models-prompting/README.md`](./02-models-prompting/README.md) | 跨模型预算任务评测、「How am I perceived?」写作声音诊断与 +10% 风格微调、「Interview Me」深度访谈实战 | 用“先访谈后写 Scope of Work”把模型从通用粗线推向高度定制细线。 |
| 03 | **Assignment 3: Managing Sources + Context** | [`03-managing-sources-context/README.md`](./03-managing-sources-context/README.md) | 上下文全景拆解、5 份互补云巨头知识库策展、Poison the Well 投毒实验、反迎合持久化指令实验 | 更多上下文 ≠ 更好上下文；必须把“一手事实层”与“市场情绪样本层”物理隔离。 |
| 04 | **Assignment 4A: Deep Research** | [`04-deep-research/README.md`](./04-deep-research/README.md) | **真实 2026-12 联网检索**（五大云巨头 Q3 CapEx $230.4B / OCF $198.6B + 现货 BTC ETF 平安夜 $282M 流入）与一手溯源核查 | 暴露“公司总 CapEx ≠ 纯 AI CapEx”及融资租赁表外盲区，所有 URL 均经真实核验。 |
| 05 | **Assignment 4B: Claude Science** | [`05-claude-science/README.md`](./05-claude-science/README.md) | 可运行脚本 [`capex_sensitivity.py`](./05-claude-science/capex_sensitivity.py)（脱离 AI 的独立算术验算与 3 档敏感性分析） | 实跑验算 `$230,422M / $198,600M = 116.02%`，并揭示有效 AI CapEx/OCF 在 **75.4%–127.6%** 间波动。 |
| 06 | **Assignment 5A: ChatGPT Work / Claude Cowork** | [`06-chatgpt-work-claude-cowork/README.md`](./06-chatgpt-work-claude-cowork/README.md) | 3 个高危 Agent 场景缓解方案、“Three Things”选题、最小权限目录副本 Cowork 提示词与动作核查 SOP | 严禁永久删除与自动外发；以操作系统底层状态（`git status`/`diff`）而非 Agent 口头汇报为准。 |
| 07 | **Assignment 5B: ChatGPT in Chrome / Claude in Chrome** | [`07-browser-agents-chrome/README.md`](./07-browser-agents-chrome/README.md) | 公开只读 3 标签页比对任务提示词、防间接提示词注入（Prompt Injection）清单、独立人工核查流程 | 浏览器 Agent 绝不运行在已登录网银/券商/邮箱的 Profile 中，仅限公开只读或草稿预填。 |
| 08 | **Assignment 6: Claude Code and Codex** | [`08-claude-code-and-codex/README.md`](./08-claude-code-and-codex/README.md) | [`CLAUDE.md`](./08-claude-code-and-codex/CLAUDE.md)、可执行 Hook [`hooks/verify_article_claims.py`](./08-claude-code-and-codex/hooks/verify_article_claims.py)、[`settings.hooks.json`](./08-claude-code-and-codex/settings.hooks.json) | 实跑验证对 `sample_bad.md` 拦截 3 类违规（Exit 2），对 `sample_good.md` 放行（Exit 0）。 |
| 09 | **Assignment 7: Evals: Grading the Graders** | [`09-evals-grading-the-graders/README.md`](./09-evals-grading-the-graders/README.md) | 20 案例黄金集 [`golden_dataset.json`](./09-evals-grading-the-graders/golden_dataset.json) + 评测脚本 [`eval_grader.py`](./09-evals-grading-the-graders/eval_grader.py)（含 6 案例隐藏测试集） | 实跑得分：Dev **100.0%** vs. Baseline 60.0%；Hidden **83.3%** vs. 50.0%（+33.3 pts），诚实定位隐晦语义迎合盲区。 |
| 10 | **Assignment 8: APIs and API Keys** | [`10-apis-and-api-keys/README.md`](./10-apis-and-api-keys/README.md) | 安全 API 客户端与成本预算估算器 [`api_demo.py`](./10-apis-and-api-keys/api_demo.py) + [`.env.example`](./10-apis-and-api-keys/.env.example) | 零硬编码密钥、日志脱敏、单次费用断路器、5 档模型月成本对比；4/4 单元测试通过。 |
| 11 | **Assignment 9: Your Voice, Your Skills, and Your Project** | [`11-your-voice-your-skills-and-your-project/README.md`](./11-your-voice-your-skills-and-your-project/README.md) | 保持声音与技能复盘、Pair Share 展示脚本、GitHub 发布前 5 步安全自检、学期终极反思 | 固化“开头 200 字无 AI 裸写 + 关键数字独立验算”两大长期职业习惯。 |

---

## 二、期末项目（Capstone Term Project）

- **项目名称**：**AI Research-to-WeChat Content & Fact-Audit Pipeline**
- **项目目录**：[`capstone-project/`](./capstone-project/)
  - 系统架构与成本/问责模型：[`capstone-project/ARCHITECTURE.md`](./capstone-project/ARCHITECTURE.md)
  - CS193T Poster Session 海报与演讲提纲：[`capstone-project/POSTER.md`](./capstone-project/POSTER.md)
  - 端到端可运行管线：[`capstone-project/pipeline.py`](./capstone-project/pipeline.py)
  - 自动化对抗与单元测试套件：[`capstone-project/audit_eval.py`](./capstone-project/audit_eval.py)
  - 真实输入样本：[`capstone-project/sample_inputs/hyperscaler_capex_brief.json`](./capstone-project/sample_inputs/hyperscaler_capex_brief.json)
  - 实跑生成产出：[`capstone-project/sample_outputs/wechat_draft.md`](./capstone-project/sample_outputs/wechat_draft.md) 与 [`audit_report.json`](./capstone-project/sample_outputs/audit_report.json)

---

## 三、一键复现全部可运行脚本（均已实跑验证零报错）

```bash
# 1. Assignment 4B: 独立算术与敏感性验算
python3 05-claude-science/capex_sensitivity.py

# 2. Assignment 6: Claude Code 可执行内容/密钥审计 Hook
python3 08-claude-code-and-codex/hooks/verify_article_claims.py 08-claude-code-and-codex/hooks/sample_good.md
python3 08-claude-code-and-codex/hooks/verify_article_claims.py 08-claude-code-and-codex/hooks/sample_bad.md

# 3. Assignment 7: Evals 黄金集 + 隐藏集双层评测
python3 09-evals-grading-the-graders/eval_grader.py

# 4. Assignment 8: API 密钥隔离、双语 Token 成本预算器与单元测试
python3 10-apis-and-api-keys/api_demo.py

# 5. Capstone Project: 端到端公众号研究审计管线 + 6/6 对抗评测套件
python3 capstone-project/pipeline.py
python3 capstone-project/audit_eval.py
```
