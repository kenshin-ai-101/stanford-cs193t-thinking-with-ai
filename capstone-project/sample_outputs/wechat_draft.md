# 2026 Q3 美国五大云巨头 AI 资本开支与自由现金流压力实测

> 作者：Kenshin Shen｜发布渠道：WeChat Public Account (write · teach · build)｜数据截止：2026-12-25
> 声明：本文基于公开 SEC 10-Q/10-K 追踪数据与独立脚本验算整理，严格区分事实与推断，不构成任何投资建议。

## 一、核心判断（人工裸写底稿，不可外包）

过去十年在金融市场里，我习惯把一切信号都压缩成赔率与现金流；但真正下场跑完 AI 工作流后再看 2026 年三季报，你会发现云巨头 CapEx 占经营现金流突破 116% 绝不是一句“AI 泡沫”就能概括的——真正决定风险边界的，是表外融资租赁与非 AI 资本开支的拆分口径。

## 二、一手事实层：2026 Q3 五大云巨头现金流全景

根据 [The Capex Report (2026-12-15)](https://www.thecapex.report/hyperscaler-capex) 汇总的最新 10-Q/10-K 数据，Microsoft、Alphabet、Amazon、Meta 与 Oracle 在最新共同财季合计资本开支达 **$230.4B**，而同期合计经营现金流（OCF）为 **$198.6B**，整体 CapEx/OCF 高达 **116.0%**，合计自由现金流为 **$-31.8B**；其中 Alphabet, Amazon, Meta, Oracle 共 4 家公司单季自由现金流转负，仅 Microsoft 保持正自由现金流。

拉长到过去四个季度（Q4 2025 – Q3 2026），[American Compute](https://www.amcompute.com/hyperscaler-capex) 的 10-Q 滚动统计显示五大巨头累计物业与设备支出已达 **$691.0B**。

| 公司 | 财季 | CapEx ($M) | OCF ($M) | FCF ($M) | CapEx / OCF |
| :--- | :--- | ---: | ---: | ---: | ---: |
| Microsoft | Sep 2026 | 39,367 | 58,000 | +18,633 | 67.9% |
| Alphabet | Sep 2026 | 51,355 | 42,290 | -9,065 | 121.4% |
| Amazon | Sep 2026 | 77,259 | 42,422 | -34,837 | 182.1% |
| Meta | Sep 2026 | 33,942 | 32,785 | -1,157 | 103.5% |
| Oracle | Aug 2026 | 28,499 | 23,103 | -5,396 | 123.4% |

横向对照风险资产资金面：据 [TradingView / Cointelegraph (2026-12-24)](https://www.tradingview.com/news/cointelegraph:22007d11c094b:0-bitcoin-etfs-draw-282m-on-christmas-eve-reversing-weekly-outflows/)，美国现货比特币 ETF 在平安夜单日净流入 **$282M**，逆转周度流出；2026 年平安夜美国现货比特币 ETF 单日净流入约 $282M，逆转周度流出；但单日资金流向波动大，与云巨头百亿级实体基建 CapEx 属于不同流动性层级，不构成直接因果。

## 三、口径盲区与风险提示（为什么不能只看标题数字）

- 公司级物业与设备采购（CapEx）包含 Amazon 物流仓库、办公楼与零售设施等非 AI 支出。
- 报表 CapEx 未计入通过融资租赁（Finance Leases）获取的数据中心算力设备，以及五大云巨头之外的算力基建支出。
- Oracle 财季截止日为 2026 年 8 月（非 9 月），跨公司对比需留意时间错位。

## 四、人工终审门禁清单（发布前必须逐项勾选）

- [ ] 已亲手抽检至少 2 家公司（建议 Amazon、Microsoft）的 SEC EDGAR 10-Q 原件与融资租赁附注。
- [ ] 已确认本文开头核心判断为本人独立撰写，未滑向情绪化标题党或无依据买卖建议。
- [ ] 已运行 audit_eval.py 且全部门禁结果为 PASS。
