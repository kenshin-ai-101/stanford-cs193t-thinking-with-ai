# Assignment 4A: Deep Research（深度研究：任务定向、真实检索与一手溯源核查）

- **官方原题链接**：https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/4a-deep-research/
- **定制对象**：Kenshin Shen
- **核心目标**：针对真实关注的美股/AI 选题，设计高质量 Deep Research 开场指令，运行真实联网检索获取 2026 年最新一手披露数据，随后脱离 AI 独立核查核心论点与关键来源的可靠性。

---

## Part 1: Tutorial Group Work — 嘉宾反应与 Deep Research 审视框架

原题以“AI 工程师决定是否加入军事科技实验室”的 Deep Research 案例为切入点，提炼出三条可复用到任何投资/科技研究的审视原则：
1. **匿名或争议信源的处理**：凡是基于单一匿名信源或存在重大数字出入（如案例中 $54.6B vs. $1B）的论断，只能做“对冲式引用（Hedged Claim）”，不可当既定事实转述，升级置信度前必须追到原始披露文件。
2. **区分“事实分歧”与“价值分歧”**：Deep Research 擅长帮人收敛**事实分歧**（例如具体花了多少钱、哪些公司签了合同），但无法替人解决**价值分歧**（例如风险偏好、伦理立场、长期赔率取舍）。
3. **何时用 Deep Research vs. 何时直奔一手源**：用 Deep Research 快速画地图、找线索、列反方观点；一旦涉及核心数字或决定性判断，必须亲自点开一手文件（SEC 10-Q/10-K、官方数据表）复核。

---

## Part 2: Individual AI Tool Work — 运行真实 Deep Research

### 1. 使用工具
本次结合 **实时联网深度检索（WebSearch + 一手财务数据页面抓取）** 模拟并执行 ChatGPT Deep Research / Claude Research 的标准研究流（并在下文中全部采用 2026 年 12 月真实检索到的可验证网址与数据）。

### 2. 开场研究指令（Opening Research Prompt — Deliverable）
```text
我正在为我的中文美股与 AI 行业观察公众号撰写一篇深度分析，并评估 2026 年末美股云厂商的资本开支周期风险。
请研究以下具体问题：截至 2026 年最新季度财报（10-Q/10-K），美国五大云巨头（Microsoft、Alphabet、Amazon、Meta、Oracle）的资本开支（CapEx）与经营现金流（Operating Cash Flow）之间的缺口有多大？它们的自由现金流（FCF）和长期债务出现了怎样的变化？这些公司层面的总 CapEx 口径在多大程度上能代表“纯 AI 算力支出”，又存在哪些统计盲区？

我的背景与约束：我具备金融与美股投资背景，同时在转向 AI 应用构建；我不需要泛泛的“AI 改变世界”套话，只关心可核查的财务事实、统计口径边界与多空核心分歧。
信源偏好：优先采用基于 SEC 10-Q/10-K 整理的一手财务追踪数据集、公司官方财报披露与 2025–2026 年的权威财经数据站，明确排除情绪化自媒体预测。
输出要求：产出一份约 800–1000 字的结构化研究简报，包含（1）五大巨头最新单季与过去四季度 CapEx/OCF/FCF 数据对比表；（2）资产负债表与长期债务变化；（3）统计口径盲区（如非 AI 支出与融资租赁表外项目）；（4）多空双方最核心的争论点。
硬性规则：所有关键数字必须标注真实可访问的出处链接；严格区分“财报事实”与“分析推断”；主动暴露数据口径冲突或信息缺口。
```

### 3. 研究开始前的澄清补充（Follow-up Clarification）
- 补充要求 1：「时间口径请锁定在 2026 年 9 月底（Oracle 为 2026 年 8 月底/11 月底）已披露的最新共同财季，不要混入卖方分析师对 2027 年的预测数字。」
- 补充要求 2：「请额外对照同期比特币现货 ETF（Spot Bitcoin ETF）在 2026 年末的资金流向结构，作为“风险资产机构资金配置”的横向参考，但不要强行制造因果关联。」

### 4. 真实检索汇总的核心研究简报（含真实已核验链接）

- **最新共同财季全景（截至 2026 年 9 月季度；Oracle 为 2026 年 8 月季度）**：根据基于各公司最新 10-Q/10-K 整理的 [The Capex Report（2026-12-15 更新）](https://www.thecapex.report/hyperscaler-capex)，Microsoft、Alphabet、Amazon、Meta 与 Oracle 五大巨头单季资本开支合计 **$230.4B**，同比激增 **+118%**，而同期合计经营现金流（OCF）为 **$198.6B**——这意味着五大巨头单季资本开支已达到经营现金流的 **116%**，其中 **四家（Alphabet、Amazon、Meta、Oracle）的自由现金流为负**：
  - **Microsoft（Sep 2026）**：CapEx $39,367M｜OCF $58,000M｜FCF **+$18,633M**（占 OCF 68%，YoY +103.0%）
  - **Alphabet（Sep 2026）**：CapEx $51,355M｜OCF $42,290M｜FCF **-$9,065M**（占 OCF 121%，YoY +114.4%，长期债务增加 $26,937M）
  - **Amazon（Sep 2026）**：CapEx $77,259M｜OCF $42,422M｜FCF **-$34,837M**（占 OCF 182%，YoY +120.1%，长期债务增加 $44,231M）
  - **Meta（Sep 2026）**：CapEx $33,942M｜OCF $32,785M｜FCF **-$1,157M**（占 OCF 104%，YoY +80.3%）
  - **Oracle（Aug 2026）**：CapEx $28,499M｜OCF $23,103M｜FCF **-$5,396M**（占 OCF 123%，YoY +235.2%）
- **过去四季度累计规模（Q4 2025 – Q3 2026）**：据 [American Compute（2026 Hyperscaler CapEx）](https://www.amcompute.com/hyperscaler-capex) 汇总各公司 10-Q 披露，五大巨头过去四个季度合计物业与设备采购高达 **$691.0B**（Amazon $215.2B、Alphabet $159.8B、Microsoft $135.9B、Meta $104.4B、Oracle $75.7B）。
- **横向风险资产对照（Spot Bitcoin ETF）**：据 [The Block Spot Bitcoin ETF Flows](https://www.theblock.co/data/etfs/spot-bitcoin-etf-flows) 与 [TradingView / Cointelegraph（2026-12-24）](https://www.tradingview.com/news/cointelegraph:22007d11c094b:0-bitcoin-etfs-draw-282m-on-christmas-eve-reversing-weekly-outflows/)，美国现货比特币 ETF（以 BlackRock IBIT、Fidelity FBTC 为代表）在 2026 年平安夜单日净流入约 **$282M**，逆转此前周度流出，体现合规包装下机构资金仍具弹性，但其资金体量与科技巨头单季 $230B 级别的实体基建资本开支分属完全不同的流动性层级。
- **关键口径边界（非 AI 混淆与表外盲区）**：The Capex Report 明确披露，上述数字为公司级“物业与设备采购（Purchases of property and equipment）”，既**多算了** Amazon 物流仓库/办公楼等非 AI 支出，又**漏算了**通过**融资租赁（Finance Leases）**获取的数据中心设备，以及五大巨头之外的算力基建投资。

---

## Part 3: Non-AI Tool Work — 独立拆解与核查 Deep Research 报告（Deliverable）

### Step 1：用 1–2 句话概括报告的核心论点
截至 2026 年三季度，美国五大云巨头已进入“资本开支超载经营现金流”的激进扩建阶段（合计 CapEx 达 OCF 的 116%，除微软外其余四家单季 FCF 均转负且部分公司大幅举债）；然而在将其直接解读为“AI 资本开支泡沫”前，必须剥离非 AI 传统基建并补计表外融资租赁，否则会产生严重口径失真。

### Step 2：描述两份最核心的信息来源

1. **来源一**
   - **简称**：The Capex Report — Hyperscaler Capital Spending (Dec 2026)
   - **来源类型**：基于 SEC 10-Q / 10-K 原始财报整理的垂直财务数据追踪站
   - **获取位置**：https://www.thecapex.report/hyperscaler-capex （数据更新至 2026-12-15）
   - **核心贡献**：提供了五大云厂商同一最新财季的 CapEx、OCF、FCF 与长期债务变动对照表，并给出了至关重要的“方法论免责声明”（指出包含非 AI 仓库/办公楼、且不含融资租赁），直接防止了文章以偏概全。

2. **来源二**
   - **简称**：American Compute — Hyperscaler Capex by Company (2026)
   - **来源类型**：科技算力基建行业数据库（逐季追踪 10-Q 原始文件）
   - **获取位置**：https://www.amcompute.com/hyperscaler-capex
   - **核心贡献**：提供了 Q3 2025 至 Q3 2026 连续 5 个季度的时序明细与过去四季度 $691.0B 的滚动总量，用于交叉核验 The Capex Report 的单季数据（例如 Amazon Q3 2026 为 $77.3B vs. $77,259M，两者精准吻合）并揭示加速斜率。

### Step 3：来源可靠性独立反思
经过手动点开两份原始网页并逐项比对数字，我确认报告中的关键财务数字（如 Amazon 单季 $77.3B、Alphabet $51.4B、Microsoft $39.4B）不仅**能直接溯源到真实存在的网页**，而且两家独立数据站基于同一批 SEC 10-Q 文件的统计高度一致。但我也发现一个容易被 AI 简报淡化的隐性问题：Oracle 的财年截止日与其他四家不同（其最新共同季为 Aug 2026，且 10-Q 披露时间在 11 月底），且如果只看二次整理站而不去 SEC EDGAR 打开 Amazon/Microsoft 的现金流量表附注，我们依然无法精确拆分出“融资租赁（Finance Leases）”里究竟藏了多少隐性算力负债——这正是下一步在正式发稿前必须人工直查 SEC 原件的原因。

---

## Part 4: Reflection — Trust（信任边界反思 — Deliverable）

Deep Research 最大的价值，是在几分钟内帮我把散落在五家公司财报追踪站和加密 ETF 数据里的 2026 年最新数字拉齐成一张可横向对比的底表，并第一时间暴露出“CapEx/OCF 突破 116%”这一极具写作价值的反常识线索。即便如此，过程中最关键的判断仍然必须由我自己做出——例如决定**不把 2026 年总 CapEx 直接写成“纯 AI 支出”**，以及主动把“融资租赁表外盲区”单列为一节风险提示，避免为了公众号流量去迎合极端唱空情绪。我对这份研究结果持**“结构可信、数字需终审”**的有条件信任态度：在公开发布前，我的下一步动作是用 SEC EDGAR 原文件抽检其中至少两家（Amazon 和 Microsoft）的 10-Q 现金流量表原行与融资租赁附注，并用 Python 脚本独立验算一次汇总与敏感性区间（见 Assignment 4B），确保每一个公开发出的数字都经得起专业读者拷问。
