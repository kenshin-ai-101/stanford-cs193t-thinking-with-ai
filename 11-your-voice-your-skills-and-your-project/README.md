# Assignment 9: Your Voice, Your Skills, and Your Project（保持个人声音、技能沉淀与学期总复盘）

- **官方原题链接**：https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/9-voice-skills/
- **定制对象**：Kenshin Shen
- **核心目标**：跳出工具本身回看整个学期的成长，明确哪些声音与技能必须留在自己身上，整理期末项目的同伴互评（Pair Share）演示清单与 GitHub 安全发布前自检清单，并提交学期最终反思。

---

## Part 1: Group Discussion — 保持你的声音与技能（结构化自检）

1. **起点 vs. 现在**：学期初我最关心的是“怎么用更聪明的 Prompt 让 AI 帮我省时间”；跑完 11 份作业后最大的认知转变是：**真正拉开差距的不是 Prompt 技巧，而是上下文策展（Assignment 3）、独立核查（4A/4B）、最小权限与可执行门禁（5A/5B/6）、以及可量化的 Evals 闭环（7）**。
2. **习惯的真实改变**：以前遇到美股财报或新技术选题，习惯直接问大模型“帮我写个大纲”；现在固定改为“先自己做 200 字裸写判断 → 策展不超过 6 份一手数据源 → 跑敏感性验算脚本 → 用 Hook/Eval 门禁自查”。
3. **个人声音与主导权**：在「2026 Q3 云巨头资本开支」研究里，最像我自己的决定不是文章的华丽修辞，而是坚持拆开“公司总 CapEx”与“纯 AI CapEx”的口径陷阱，并拒绝把负自由现金流简单渲染成“泡沫崩盘”。
4. **增强的技能 vs. 需警惕退化的技能**：
   - **明显增强**：跨工具编排能力（把搜索、Python 验算、Hook、Eval 串成系统）、快速写验收测试与预算估算的工程纪律。
   - **需要警惕退化**：脱离 AI 时的手写长文耐力与从零手写底层代码细节的流畅度——必须坚持 Week 1/2 设下的“每周一次无 AI 裸写 30 分钟”与“每周抽检手改代码”两个烟雾报警器。

---

## Part 2: Pair Share — 期末项目 3 分钟互评展示脚本

- **我在做什么、给谁用？**：**「AI Research-to-WeChat Content & Fact-Audit Pipeline」**，服务于像我一样从金融/专业领域转型 AI、坚持“write · teach · build”的中文深度内容创作者与研究型投资者。
- **已完成的可运行模块**：端到端 Python 管线（`capstone-project/pipeline.py`）与自动化评测套件（`audit_eval.py`），覆盖一手结构化简报摄入、草稿生成、零密钥泄露/引用完整性/去 AI 套话/反迎合四重审计门禁、Token 成本预算估算与人工终审清单输出。
- **最想听同伴反馈的问题**：*“在事实审计门禁里，目前为了零漏报我把所有无链接数字都标为阻断项；如果你是创作者，怎样的报错提示和人工复核界面才能让你觉得‘被保护了’而不是‘太烦人想关掉它’？”*
- **下一步最具体动作**：在公开推送到 GitHub `kenshin-ai-101` 前，跑一遍完整的密钥泄露扫描与外部链接有效性检查，并撰写一页式公开展示海报（`capstone-project/POSTER.md`）。

---

## Part 3: Optional Tool Activity — GitHub 发布前安全检查清单

针对 Kenshin 的 GitHub 仓库（`kenshin-ai-101`）与未来静态站/作品集部署，执行以下发布前 5 步安全门禁：
1. 运行 `git status` 与 `git diff`，确认没有任何 `.env`、个人密钥、浏览器 Cookie 或真实券商/银行文件被暂存。
2. 确认 `.gitignore` 包含 `.env`、`__pycache__/`、`*.local.json` 等敏感或临时文件。
3. 运行 `08-claude-code-and-codex/hooks/verify_article_claims.py` 扫描所有待发布 Markdown，确保零 `sk-` / `ghp_` / `AIza` 模式泄露。
4. 编写清晰的中文 `README.md`，注明“所有示例均采用环境变量读取密钥、默认 Dry-Run、且不构成投资建议”。
5. 提交语义化 Commit Message（如 `feat(cs193t): add research-to-wechat fact-audit pipeline and eval suite`）。

---

## Part 4: Reflection — Looking Back on the Quarter（学期终极反思 — Deliverable）

回看整个 CS193T 学期的 11 份实操作业，从 Week 1 试图靠“写得更严厉的提示词”阻止模型胡编乱造，到 Week 6–8 亲手写出 Claude Code 可执行 Hook、双层 Evals 评测器和 API 成本断路器，我最大的收获是彻底摆脱了对单次对话的盲信，建立起**“以人为指挥家、以独立验算为底线”**的系统级 AI 协作观。这期间 AI 真正帮我学到了东西的瞬间，是在 Assignment 4B 和 7 里通过亲手写 Python 敏感性脚本与隐藏测试集，直观看到一个看似铁板钉钉的“116% CapEx/OCF”标题数字会如何随融资租赁假设剧烈摆动、以及一个开发集满分的评测器如何漏掉隐晦的语义迎合；而最警惕的瞬间，则是在做文本润色时，模型极其流畅的“高级感表达”差点让我跳过对原始 10-Q 附注的追问。面向未来，我给期末项目定下的具体下一步是把当前管线接入我真实的每周公众号生产流并持续扩充黄金错题本，同时长期坚持一条雷打不动的个人习惯——**每一篇公开发布的文章，开头 200 字核心判断永远无 AI 裸写，每一个关键数字永远经由独立脚本或一手原件验算后才放行。**
