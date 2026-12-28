# Input and calculation contract

The key is quarter (calendar), area and tier. East, South, North and West map to 华东、华南、华北、西部. Enterprise, Standard and Lite map to 旗舰版、标准版、轻享版. Source amounts are integer CNY. Use 48 current and 47 prior-year rows. Every sum below covers the selected reported rows in one quarter only.

|Metric|Calculation|Target|
|---|---|---|
|ARR|12 × sum of closing monthly recurring revenue (mrr) / 10,000. One displayed unit equals CNY 10,000.|400 per reported segment|
|NRR|100 × Σclosing / Σopening. Fix the paying cohort at the same quarter end one year ago. Include expansion, contraction and zero for churn, exclude new accounts.|105%|
|CAC payback|Σspend for new customers / ΣnewGP from their first full month of gross profit|10 months|
|Gross margin|100 × (Σrevenue recognized − Σcost direct costs) / Σrevenue|80%|
|Active retention|100 × Σkept / Σactive. Count previously active accounts still completing collaboration tasks this quarter.|92%|
|Ticket SLA|100 × Σmet on-time first responses / Σtickets due this quarter|97%|

Compare independent snapshots one or four quarters apart, including prior-year Q4 for Q1. Subtract before rounding. Rate changes are percentage points. Attainment is actual divided by target times 100, reversed for payback. Apply thresholds before rounding. Round absolute values half up to one decimal then restore sign, without negative zero. Arrows mark small nonzero changes rounded to 0.0. Hover or read the accessible label for more precision. Only exact zero is neutral for valid changes. Lower payback is favorable.

All eleven measures blank means unreported. Exclude such rows from aggregates. A missing required input invalidates only dependent metrics. A zero denominator yields no ratio. A zero numerator with positive denominator is valid, but zero payback has undefined reverse attainment. Break lines across gaps. Sort by attainment, then area and tier in dictionary order, missing last. Q1 West Standard lacks a prior-year baseline, Q1 West Lite is unreported, Q2 North Standard lacks newGP, Q4 North Standard has no eligible tickets. Synthetic renewal stress affects South Enterprise in Q3 and Q4.

CSV uses UTF-8 BOM, quoted fields, doubled internal quotes and CRLF. Preserve the original 14 fields in both languages. English adds region_en and plan_en. Use the original fields for joins. The file name includes quarter, region, plan and locale.

英语导出在原始 14 列之后附加 region_en 和 plan_en，原始键不变。小于半个显示步长的非零差值显示 0.0 和升降箭头，方向按原值判定，悬停或辅助技术可读更高精度。

---

# 输入契约

facts.json 为 UTF-8 对象数组，facts.csv 为同序同字段表，空格不参与编码，空字段对应 null。quarter（自然季度）、area（华东、华南、华北、西部）、tier（旗舰版、标准版、轻享版）为唯一键。订单归属固定。2026 年 48 个主键，2025 年 47 个基期键。数值为非负整数。金额均人民币元。generate.py 使用确定公式构造产品单价、规模、波动，并在华南旗舰版后两季注入续约损失与获客压力，不需要随机种子。

|指标|字段和计算，Σ 仅跨当前季所选有效行|目标|
|---|---|---|
|ARR 万元|期末订阅月收入 Σmrr ×12 /10000，不跨季相加|每个有效切片 400 万元，相加|
|NRR %|一年前季末付费存量为固定群组，Σclosing（同群本季末月收入，含扩缩容，流失计零，排除新签）/ Σopening（一年前季末月收入）×100|105%|
|CAC 回收期 月|当季拉新支出 Σspend / 同批新客首个完整月毛利 ΣnewGP|10 月|
|毛利率 %|当季（Σrevenue 确认收入 − Σcost 直接成本）/ Σrevenue ×100|80%|
|活跃留存 %|Σkept（上季活跃且本季活跃户）/ Σactive（上季活跃户）×100，活跃指季内完成协作任务|92%|
|工单 SLA %|Σmet（按约定时限首次响应单数）/ Σtickets（当季到期应考核单数）×100|97%|

各群组快照独立提供。同比为当季减去年同季，环比减上一日历季，Q1 回溯去年 Q4。两边独立取有效行。百分率变化单位 pp，其他用原单位。达成率为实际/目标 ×100%，CAC 用目标/实际 ×100%。严格低于阈值预警，介于阈值与 100% 之间观察，至少 100% 达标。下降仅 CAC 为好，零变化中性。用未舍入值计算和判定，最后绝对值四舍五入至一位再恢复符号，零无负号。前端浮点半边界加 1e-9（放大十倍后），以本数据集精确分数结果逐项验证。

2025Q1 西部标准版无基期。2026Q1 西部轻享版全空，聚合剔除。2026Q2 华北标准版 newGP 缺失，任何覆盖该行的 CAC 都缺数。2026Q4 华北标准版无工单，合并贡献零单。空集、分母零或缺比较期对应结果用 —，缺失点断线，缺数不预警。

## 补充边界

11 个量全空才视为未报送。部分字段为空时，依赖该字段的指标在覆盖该行的范围内不可算，其他指标照算。汇总分母零时无比率，分母为正且分子为零时实际值为零，CAC 实际为零时反向达成不可算。切片达成升序，零有效，缺数末置，同值或同缺按字典区域、产品顺序。CSV 固定按 quarter、area、tier、mrr、opening、closing、spend、newGP、revenue、cost、active、kept、tickets、met 顺序，导出带 UTF-8 BOM、双引号包裹、内部双引号加倍、CRLF 分行，空字段代表 null。剔除最低项仅为当前筛选范围的敏感性分析。
