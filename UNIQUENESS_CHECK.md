# Comparison scope · B1-Dashboard-KPI-Overview-Expert-#02599

This bilingual revision continues the same assignment. It preserves the original 95-key synthetic dataset, scoring semantics and calculations. Compare the brief, SVGs, locale resources, source and test files using SHA256SUMS. The CSV and JSON intentionally share data. Compiled output mirrors source. English and Chinese describe the same dashboard and are not separate assignments.

The combination of subscription cohort retention, reverse payback and segment exclusion defines the scenario. No external order corpus or platform index was available. No cross-platform similarity percentage is claimed.

## Reproduce the operating question

1. Read 01_prompt/brief.md and 02_inputs/generate.py. A growing installed base raises closing ARR even as renewals weaken. The synthetic base increases by seven per quarter within each segment. Monthly plan prices are CNY 4,900, 1,350 and 620. A deterministic quarter/region/plan offset adds variation. Only South Enterprise receives stress factors 7 and 22 in Q3 and Q4 2026. They lower retained cohort revenue while raising acquisition spend.
2. Open the dashboard and select Q4 2026. ARR rises by 230.8 units of CNY 10,000 while NRR falls by 6.5 percentage points. The unweighted segment mean of 103.641% would mask the 97.8% weighted result. Run `python 04_rubric/metrics.py` and compare the Q4 arrays in 04_rubric/ground_truth.json.
3. Set the alert threshold to 100%, inspect the Q4 point, filter South and Enterprise, and open the row. The same record in 02_inputs/facts.csv has opening CNY 749,700 and closing CNY 409,336. Their ratio rounds to 54.6%, or 52.0% of target. Export preserves those fields. Reset to compare 107.7% without that segment. This tests weighting, fixed cohorts, filter context and sensitivity, not causal inference. See 04_rubric/languages.py and evidence/replay.log.
4. Verify SHA256SUMS before replay. It identifies the exact local materials, not their uniqueness relative to unavailable corpora.

---

# B1-Dashboard-KPI-Overview-Expert-#02599

|对象|本地可核查依据|边界|
|---|---|---|
|文件|专用目录内新写 brief、SVG、app.ts、truth.py、browser.py，摘要见 SHA256SUMS|编译产物、JSON 与 CSV 同源属于有意重复|
|数据表|季度×区域×产品，95 个唯一键，存量续费、活跃户及工单分母，含缺报与零工单|不导入其他订单表格|
|题面|从经营会问题到两个迭代追问，要求反向回收期、同群与剔除分析|下方仅核对获准的本地样本|

## Local comparison / 本地跨单核对

Compared v2 as identified by the accompanying SHA256SUMS against the 22 tracked files of order #23867 at Git commit `a1c835665655ee045952fd5e69b4fdbf202c5c7c`. Only this local sample was available. The ratios below use exact set intersections over unions. No external question bank, platform search or semantic comparison was used.

本单 #11610 v2 由随附清单固定，基线 `43bdf371d3268245c5ceb9bee6b02cd774a4b0a5`。对照 #23867 只读上述提交的 Git 对象，不读取其工作区改动。运行 `python 04_rubric/compare.py <local-road-repository>`，无须联网。未接外部题库，不推断其他订单或语义相似性。任一集合为空时脚本报错，结果记为未验证。

|对象|本单去重数|对照去重数|交集 / 并集|
|---|---:|---:|---:|
|完整文件 SHA-256|60|22|0 / 82|
|字段名|14|5|0 / 19|
|完整数据行|95|6|0 / 101|
|归一题面非空行|20|21|0 / 41|
|归一题面全文|1|1|0 / 2|

- 整文件逐字节哈希，含清单、证据、隐藏配置和道路 ZIP，排除 `.git`。ZIP 作为单文件，内部不再展开计数。
- 道路没有同类经营 CSV。取 `gt_procedural_road_14854/TASK_DECOMPOSITION.md` 第四题实测表，与 `02_inputs/facts.csv` 对照。表头取斜杠前英文，NFKC、大小写折叠、仅留字母数字。数据去表头和 Markdown 分隔行，单元格 NFKC、大小写折叠、去首尾空白，按原列序组成元组，再去重忽略行序。两表列数不同，整行无交集是结构使然。同类业务表重合度未验证。
- 题面取完整 `01_prompt/brief.md` 与上述练习文档。逐行 NFKC、大小写折叠、仅留字母数字，剔除空行去重。全文按同一规则处理后另算。

## 场景复核路径

1. 对照 01_prompt/brief.md 与 02_inputs/generate.py。各切片规模每季加 7，三档月价分别为 4900、1350、620 元，叠加季度、区域、产品确定性扰动。仅华南旗舰版在 2026 年第三、四季注入 7 和 22 的冲击系数，使同群收入下降、拉新费用增加。
2. 默认 Q4 的 ARR 环比增 230.8 万元，但 NRR 降 6.5 个百分点。运行 python 04_rubric/metrics.py 可见简单平均 103.641% 掩盖了收入加权后的 97.8%。按 04_rubric/ground_truth.json 核对。
3. 把阈值调到 100%，查看 Q4 点，筛选华南旗舰版、打开抽屉并导出。02_inputs/facts.csv 的 opening 为 749700 元，closing 为 409336 元，对应 NRR 54.6%，目标达成 52.0%。重置后查看剔除后的 107.7%，仅作敏感性分析。核验脚本为 04_rubric/languages.py，输出见 evidence/replay.log。
4. SHA256SUMS 供确认本地材料版本，无法证明与未获取的外部题库无重复。
