# Assignment 6: Claude Code and Codex（编程 Agent 实战：可执行 Hook 与项目规则工程化）

- **官方原题链接**：https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/6-coding-agents/
- **定制对象**：Kenshin Shen（GitHub `kenshin-ai-101`）
- **核心目标**：跳过入门级静态网页，直接选用进阶项 **Option 4（Make a rule executable with hooks）+ Option 2（项目级 `CLAUDE.md` 规范）**，把 Kenshin 公众号与 GitHub 仓库最看重的三条硬规则（零密钥泄露、数字必须附来源链接、禁用 AI 套话）做成**可自动执行的 Claude Code Hook**，并在终端真实运行验证。

---

## Part 1: Tutorial Group Work — Find Your Mini Squad（项目兴趣名片）
> **Kenshin Shen** — Finance-to-AI / 美股与 BTC 研究 + 中文公众号内容生产线 + 独立开发（GitHub `kenshin-ai-101`，含 iOS 哈苏风格相机 App）— 正在构建「从一手研究到公众号成稿的事实审计 AI 管线」，欢迎对 Agent Evals、内容真实性核查或财经数据工作流感兴趣的同学交流！

---

## Part 2: Individual AI Tool Work — 用 Claude Code Hook 把口头规则变成可执行门禁（Deliverable）

### 1. 选用的工具与具体任务
- **工具**：Claude Code（终端 Agent，配合 `CLAUDE.md` 与 `PostToolUse` Hook）。
- **任务（Option 4）**：过去我们在 `CLAUDE.md` 里写“不要硬编码 API Key”“每个财务数字必须带出处链接”“别写 AI 套话”，但正如 Week 1 所见，纯自然语言提示词在长上下文里经常会被模型忘掉。本次我们把这三条规则写进可执行脚本 `hooks/verify_article_claims.py` 并绑定到 `settings.hooks.json`，每当 Claude Code 调用 `Write` 或 `Edit` 修改 Markdown 文稿后自动运行，违规即返回 **Exit Code 2** 阻断并把精确报错喂回给 Agent 强制修复。

### 2. 开场提示词（Opening Prompt — Deliverable）
```text
请阅读本仓库的 CLAUDE.md。我不再满足于只用自然语言提醒你“不要漏掉出处链接、不要泄露 API Key、不要写 AI 套话”，我要把这三条规则做成 Claude Code 的可执行 PostToolUse Hook。
请在 08-claude-code-and-codex/ 下完成：
1. 编写 hooks/verify_article_claims.py：接收文件路径参数，扫描（a）常见 API Key 正则（sk-/ghp_/AIza），（b）含金额或百分比但同段缺少 Markdown URL/来源标注的段落，（c）禁用 AI 套话列表。发现任何违规则打印清晰错误并返回退出码 2；全部通过返回 0。
2. 生成可直接放入 .claude/settings.json 的 settings.hooks.json 配置。
3. 准备 sample_bad.md（故意触发全部 3 类违规）和 sample_good.md（合规样本），并在终端实际运行脚本验证阻断与放行效果。
```

### 3. 实际产出文件与真实运行验证
- 项目规则文件：`08-claude-code-and-codex/CLAUDE.md`
- 可执行 Hook 脚本：`08-claude-code-and-codex/hooks/verify_article_claims.py`
- Claude Code Hook 配置：`08-claude-code-and-codex/settings.hooks.json`

#### 终端真实运行结果
```text
# 测试违规样本 sample_bad.md（退出码 2 — 成功阻断）
HOOK BLOCKED (sample_bad.md) — 3 violation(s):
  - [SECRET LEAK] Possible OpenAI/Anthropic API key detected in sample_bad.md
  - [AI CLICHE] Generic cliché detected: '在当今快速发展的时代'
  - [UNCITED CLAIM] Paragraph 1 has numeric/financial claim without source link: '在当今快速发展的时代，五大云巨头在 2026 Q3 花掉了 230.4B 美元，占现金流 116%，大家赶紧跑吧！...'

# 测试合规样本 sample_good.md（退出码 0 — 放行）
HOOK PASSED (sample_good.md) — 0 violations.
```

**关于 Agent 工作方式的关键观察**：一旦把软规则变成返回退出码 2 的硬 Hook，Agent 的行为模式就从“祈祷它记得指令”变成了**确定性闭环（Deterministic Guardrail）**——哪怕模型一时疏忽写出了没带链接的数据段落，Hook 会在毫秒级把它拦下来并给出具体行号/段落预览，逼迫 Agent 补齐真实来源或改写。

---

## Part 3: Non-AI Tool Work — What Went Wrong?（踩坑与意外边界记录 — Deliverable）

在亲手测试 `verify_article_claims.py` 的过程中，我立刻发现了一个出乎意料的**误报/漏报边界问题（为下周 Assignment 7 Evals 埋下直接伏笔）**：第一，正则规则只检查“同段落有没有 `https://` 链接”，但如果作者故意贴了一个**完全不相关甚至编造的假 URL**，或者把数字写在 Markdown 表格里、把出处统一放在表格下方一行，这个纯正则 Hook 就会分别出现**假阴性（漏放假链接）**和**假阳性（误拦合法表格）**；第二，像“230.4B 美元”这种不带 `$` 符号的写法，如果段落里恰好没有 `%`，仅匹配 `$\d+` 的简单正则就会漏检。这清楚暴露了纯确定性规则的上限——它极其擅长拦截密钥泄露这类硬语法错误，但“链接是否真的支撑该论断”这类语义问题，必须交由下周的 LLM Eval 评测器与人工复核共同解决。

---

## Part 4: Reflection — Building and Directing（构建者与指挥家角色反思 — Deliverable）

在写 `CLAUDE.md` 和调试 Hook 脚本的过程中，我清晰地感受到自己在**“构建者（Builder）”**与**“指挥家（Conductor）”**两种角色间的切换：当 Agent 帮我快速搭好脚本骨架、正则表达式和 JSON 配置模板时，我像指挥家一样负责定义验收标准、设计正反测试用例（`sample_bad.md` / `sample_good.md`）并审查退出码是否符合 Claude Code 规范；但当我发现正则无法区分“真引用”与“假链接”、以及需要权衡“误报太烦人导致开发者关掉 Hook”这一真实工程取舍时，我必须重新坐回构建者的位置，亲手拆解边界条件。如果要把这套 Hook 开源到 `kenshin-ai-101` 让其他创作者复用，我在发布前一定会补齐三件事：一是增加对 Markdown 表格与脚注引用的兼容解析，二是补充一键安装与卸载说明，三是明确声明该 Hook 只是“第一道语法防线”，绝不能替代作者对财报一手来源的核验责任。
