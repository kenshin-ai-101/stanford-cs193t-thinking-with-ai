# CS193T Poster Session Showcase（36″ × 24″ 海报内容全案）

> 本页面严格按照斯坦福 CS193T [Final Project Rubric](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/final_project/rubric)（Technical / Ethics Reflection / Context 三维满分 4 分标准）与 TA Alice Kim 的 [Poster Template A](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/final_project/posters) 六大板块设计，可直接排版导入 36″ × 24″ PowerPoint / Keynote 展示，并附 3–5 分钟口头演讲提纲。

---

## 海报主标题
**AI Research-to-WeChat Content & Fact-Audit Pipeline：面向金融转型 AI 创作者的可审计内容生产系统**  
*Kenshin Shen (`kenshin-ai-101`) ｜ Stanford CS193T: Thinking with AI (Autumn 2026)*

---

### 1. Motivation & Context（痛点、目标用户与场景契合度）
- **真实痛点**：在美股财报与 AI 行业深度写作中，创作者面临双重陷阱——纯手动查表耗时 4+ 小时；而直接把选题丢给大模型写稿，又极易混入**数字幻觉、口径混淆（如把公司总 CapEx 当成纯 AI 支出）、投毒二手源、AI 公关套话**，甚至在赶稿施压下失守个人观点。
- **目标用户**：坚持「write · teach · build」的金融/科技垂直创作者与研究型投资者。
- **为什么用 AI、AI 绝不做什么**：让 AI 与脚本承担**结构化整理、跨源算术验算与四重合规门禁**；把**信息源准入、开头 200 字核心判断、最终事实背书与对外发布权**100% 留给人类。

### 2. System Features & Architecture（系统特性与五阶段工作流）
1. **Source-Tier & Arithmetic Verifier**：自动校验来源域名（拦截 `example.com` 等占位假链接），独立验算 `OCF - CapEx = FCF` 与合计 `CapEx / OCF`。
2. **Cost Pre-Flight Guard**：中英双语 Token 估算 + 单次费用断路器（`$0.50` 上限），单篇 Sonnet 级复审成本仅 **$0.02231**。
3. **Human-Thesis-First Synthesis**：物理隔离「人工裸写核心判断」「带内联链接的一手事实层」「口径盲区风险提示」。
4. **4-Layer Deterministic Audit Gate**：自动拦截密钥泄露（`sk-`/`ghp_`）、无链接数字段落、AI 套话、无依据买卖建议。
5. **Audit Trail & Sign-Off**：生成 `wechat_draft.md` + `audit_report.json`，并强制附带 SEC 10-Q 原件抽检清单。

### 3. Design Process（源自 CS193T 全学期工具栈的演进）
- **Week 2–3（Prompting & Context）**：用「Interview Me」收敛需求，通过投毒实验确立“事实层 vs. 情绪层”物理隔离。
- **Week 4（Deep Research & Claude Science）**：基于 2026 年 12 月真实 SEC 10-Q 追踪数据（Big 5 Q3 CapEx **$230.4B** vs. OCF **$198.6B** = **116.02%**）建立独立 Python 敏感性验算，揭示 AI 占比与表外融资租赁会使真实压力在 **75.4% – 127.6%** 间剧烈摆动。
- **Week 6–8（Hooks, Evals & APIs）**：把软规则做成 Claude Code 可执行 Hook，并构建 26 案例黄金/隐藏测试集与安全 API 成本估算器。

### 4. Quantitative Evaluation Results（实测结果与失效分析）
- **端到端管线与对抗测试（`capstone-project/audit_eval.py`）**：**6/6 全部通过（0 Errors）**——在真实 2026 Q3 五大云巨头数据上稳定 `PASS`，并 100% 阻断篡改 FCF 算术、伪造 `example.com` 链接、密钥泄露、无引用数字段落、AI 套话与无依据“卖出/清仓”建议。
- **CS193T Eval Arena 复现评测（`09-evals-grading-the-graders/eval_grader.py`）**：
  - 开发集（N=20）：Balanced Accuracy 从 Baseline **60.0%** 提升至 **100.0%**（Cohen's Kappa `0.200 → 1.000`）。
  - 未见隐藏集（N=6）：Balanced Accuracy 从 **50.0%** 提升至 **83.3%**（**+33.3 pts**）；**诚实暴露 1 例失效**：隐晦的语义迎合（不含关键词却鼓吹高倍杠杆期权）逃过了纯正则门禁，证明生产环境必须采用“确定性门禁 + 语义复审 + 人工终审”的混合防御。

### 5. Ethical Considerations & Tradeoffs（伦理反思、利益相关方与问责）
- **受益与潜在伤害**：读者获得可溯源、口径透明的高质量金融科技分析；若滥用或跳过人工终审，错误财报解读或隐性投资建议可能误导散户决策。
- **把伦理转化为代码设计**：
  - 拒绝“全自动发布公众号”——最小权限隔离，人永远保留最终发布问责权；
  - 强制暴露方法论局限（非 AI CapEx 与融资租赁盲区），防止为了流量制造虚假恐慌；
  - 保留人类裸写核心判断槽位，防止创作者退化为“AI 传声筒”。
- **剩余局限与广泛影响**：如果财经内容行业普遍采用类似但**缺少事实门禁**的自动化管线，信息生态将被流畅而失真的“合成研报”淹没；本项目的价值正是示范如何在提效的同时把**可核查性与认知所有权**写进工程架构。

### 6. Future Work & Portfolio Positioning（下一步与个人作品集定位）
- 将本管线开源至 GitHub `kenshin-ai-101`，作为 Kenshin「从金融转型 AI」的代表性开源工程作品（Portfolio Anchor）。
- 接入可选的轻量级 LLM-as-a-Judge 语义复审层专门捕捉隐晦迎合，并增加 SEC EDGAR 10-Q 链接存活状态自动巡检。

---

### 附：3–5 分钟 Poster Session 口头演讲提纲
1. **30 秒开场（痛点）**：展示 2026 Q3 五大云巨头“CapEx 占经营现金流 116%”这一真实案例——AI 30 秒就能写成爆款恐慌文，但它不会告诉你里面混了仓库、漏了融资租赁。
2. **90 秒系统演示（架构）**：走一遍五阶段管线与 `pipeline.py` 实跑输出，强调“人类裸写开头 + 确定性算术验算 + 4 层审计门禁 + $0.02 预算断路器”。
3. **60 秒评测与诚实复盘**：汇报 `6/6` 对抗测试通过与隐藏集 `83.3%` 得分，主动指出纯规则漏掉隐晦语义迎合的那 1 个案例。
4. **60 秒伦理与个人定位**：总结 CS193T 给我的最大改变——从“把 AI 当代笔”转向“当可审计 AI 系统的总指挥”。
