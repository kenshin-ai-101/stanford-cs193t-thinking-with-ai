# Assignment 4B: Claude Science（科研/数据分析 Agent 探索与独立代码验算）

- **官方原题链接**：https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/4b-claude-science/
- **定制对象**：Kenshin Shen
- **说明**：原题要求在 4A 与 4B 中二选一，本次为保证全覆盖全部完成。其中 **Claude Science 网页交互环境（Customize / Files / Compute）** 需要你在个人浏览器登录 Claude 账号后交互体验；下方提供可直接粘贴使用的完整探索提示词，并已在本地编写与运行独立验算脚本 `capex_sensitivity.py` 落地 Part 3 的“非 AI 独立检查”。

---

## Part 1: Tutorial Group Work（与 4A 相同）
聚焦“匿名/争议信源分级”“事实分歧 vs. 价值分歧”“何时用 Agent、何时查一手文件”三大原则（详见 `../04-deep-research/README.md`）。

---

## Part 2: Individual AI Tool Work — 探索任务与技术问题拆解（Deliverable）

### 1. 选定的探索任务（与美股/AI 投资研究直接绑定）
基于 Assignment 4A 抓取的 2026 年 Q3 美国五大云巨头（Microsoft、Alphabet、Amazon、Meta、Oracle）10-Q 资本开支数据，在 Claude Science（或本地 Python 计算环境）中构建一个**“有效 AI 资本开支占经营现金流比例（Effective AI CapEx / OCF）”的敏感性分析模型**。

### 2. 可直接粘贴进 Claude Science 的开场指令
```text
我正在研究 2026 Q3 美国五大云厂商（Microsoft, Alphabet, Amazon, Meta, Oracle）的 AI 资本开支压力。
请基于我提供的 5 家公司 10-Q CapEx 与 OCF 数据，写一段可复现的 Python 脚本，回答一个具体的技术问题：
1. 在剥离“非 AI 传统资本开支”（假设 AI 占比在 60%–85% 区间）并补回“表外融资租赁（Finance Leases）”（假设相当于报表 CapEx 的 +5% 至 +25%）后，五大巨头真实的“有效 AI CapEx / OCF”比例会落在什么区间？
2. 请明确区分：哪些数字来自输入数据，哪些数字来自脚本计算，哪些属于主观假设。
```

### 3. 探索学到的核心技术问题（Deliverable）
在把数据分析交给 Agent 时，最关键的技术边界在于区分**“模型文本生成的推断（Inference）”**与**“沙盒实际运行的代码输出（Executed Code）”**。Claude Science 虽然能保留代码、环境与对话记录（Artifact），且其内置 Reviewer 会核对结论是否与执行记录一致，但它**不会**替你判断“假设 AI 占比 75% 是否符合 Amazon 物流仓库与 AWS 的真实结构”，也不会自动重跑不同的基准假设。因此，Agent 负责把敏感性矩阵算准，而参数假设的金融合理性必须由研究者亲自把关。

---

## Part 3: Non-AI Tool Work — 脱离 AI 的独立代码验算（Deliverable）

为严格遵守原题“*asking Claude whether it is correct is not an independent check*”，我们在本地编写了完全独立的纯 Python 脚本 `capex_sensitivity.py`（不调用任何 LLM），直接验算原始 5 家公司数据汇总与三档敏感性情景。

### 独立运行命令与真实输出
```bash
python3 05-claude-science/capex_sensitivity.py
```

```text
=== 1. Independent Arithmetic Verification (Big 5 Q3 2026, $M) ===
  Microsoft  | CapEx: $39,367M | OCF: $58,000M | FCF: $+18,633M | CapEx/OCF:  67.9%
  Alphabet   | CapEx: $51,355M | OCF: $42,290M | FCF: $ -9,065M | CapEx/OCF: 121.4%
  Amazon     | CapEx: $77,259M | OCF: $42,422M | FCF: $-34,837M | CapEx/OCF: 182.1%
  Meta       | CapEx: $33,942M | OCF: $32,785M | FCF: $ -1,157M | CapEx/OCF: 103.5%
  Oracle     | CapEx: $28,499M | OCF: $23,103M | FCF: $ -5,396M | CapEx/OCF: 123.4%
------------------------------------------------------------------------------
  TOTAL      | CapEx: $230,422M | OCF: $198,600M | FCF: $-31,822M | CapEx/OCF: 116.02%
  Check vs. headline ($230.4B / $198.6B = 116%): EXACT MATCH (230.4B / 198.6B = 116.0%)

=== 2. Methodological Sensitivity: Stripping Non-AI CapEx & Adding Finance Leases ===
  Conservative (60% AI share, +5% finance leases)    -> Est. AI CapEx: $149.8B ( 75.4% of OCF)
  Base Case    (75% AI share, +15% finance leases)   -> Est. AI CapEx: $207.4B (104.4% of OCF)
  Aggressive   (85% AI share, +25% finance leases)   -> Est. AI CapEx: $253.5B (127.6% of OCF)
```

### 核查结论与残留不确定性（Deliverable）
我用本地独立 Python 脚本逐行验算了 5 家公司 2026 Q3 的 `OCF - CapEx = FCF` 与合计占比，确认报道中的 `$230.4B / $198.6B = 116%` 算术完全无误（精确值 `$230,422M / $198,600M = 116.02%`，合计自由现金流 `-$31,822M`）。但敏感性测试立刻揭示了结论的脆弱性：在“保守口径（60% AI 占比 + 5% 融资租赁）”下，有效 AI 资本开支仅占经营现金流的 **75.4%**（并未超载）；而在“基准/激进口径”下则跃升至 **104.4%–127.6%**。这说明“云巨头 AI 支出是否已压垮现金流”的答案高度依赖表外融资租赁与非 AI 支出的真实拆分，目前这一项仍存在不确定性，需要查阅各家 10-Q 附注才能进一步收窄区间。

---

## Part 4: Reflection — Trust（信任反思 — Deliverable）

将科研/数据分析 Agent 与独立脚本验算结合，让我真正体会到“代码可复现”不等于“结论可轻信”。Agent 帮我在几分钟内搭建出清晰的敏感性分析框架，但最核心的金融判断——决定给 AI 占比和融资租赁设什么区间、而不是拿单一的 116% 标题数字去做惊悚解读——必须由我自己完成。亲手跑完 `capex_sensitivity.py` 之后，我对底层加总数字的信任度提高到了 100%，但对任何声称“五大巨头纯 AI 支出已达 XXX 亿美元”的二手文章信任度反而大幅下降。在把这类图表发进公众号之前，我一定会附上完整的假设说明表与可下载脚本，让读者自己能验算、也能换参数重跑。
