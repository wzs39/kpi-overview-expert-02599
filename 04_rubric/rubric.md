# Acceptance tests

Score each row 2 for pass or 0 for fail. Full score and passing score are 100. Start unassessed. Apply the same criteria in both languages. Use the logs, screenshots and scripts in this package and manually verify visual criteria. Oracle keys combine quarter, region, plan and lag (1 for QoQ, 4 for YoY). The six arrays follow card order and contain current, prior, difference and attainment. Require exact displayed precision.

|ID|Pass condition|Status|
|---|---|---|
|1|48 unique 2026 keys|Unassessed|
|2|47 unique 2025 baseline keys|Unassessed|
|3|CSV and JSON match field by field|Unassessed|
|4|Independent Python calculation exits 0|Unassessed|
|5|TypeScript build exits 0|Unassessed|
|6|No HTTP requests on local launch at all four sizes|Unassessed|
|7|No console errors at all four sizes|Unassessed|
|8|Actuals match the oracle for all six cards across 80 filter sets|Unassessed|
|9|Year-over-year changes match for all 480 cases|Unassessed|
|10|Quarter-over-quarter changes match for all 480 cases|Unassessed|
|11|Attainment matches for all 480 cases|Unassessed|
|12|Q4 ARR uses the closing snapshot only and equals 5760.7 in CNY 10,000 units|Unassessed|
|13|Weighted Q4 NRR is 97.8%|Unassessed|
|14|Both Q4 payback increases are unfavorable|Unassessed|
|15|West Standard has no Q1 year-over-year comparison|Unassessed|
|16|North Standard Q4 SLA shows no value or dangling unit|Unassessed|
|17|Overall Q2 payback shows no value or dangling unit|Unassessed|
|18|West Lite Q1 keeps six cards and a full-width reset prompt with no visible charts or diagnostic rows|Unassessed|
|19|Reset restores Q4 overall NRR with 12 rows|Unassessed|
|20|Every card selects its trend|Unassessed|
|21|Default dashed target is 105%|Unassessed|
|22|Every quarterly CAC hit area measures at least 44 × 44 CSS pixels|Unassessed|
|23|Tapping each point shows its quarter|Unassessed|
|24|Focusing each point and pressing Enter shows its quarter|Unassessed|
|25|Q2 payback identifies missing monthly gross profit from new customers|Unassessed|
|26|The line breaks at Q2 payback|Unassessed|
|27|Resizing preserves the inspected quarter|Unassessed|
|28|Four ARR bars each have three layers and label the CNY 10,000 scale|Unassessed|
|29|A single-plan tooltip shows only the selected plan|Unassessed|
|30|All 12 zero layers measure 0 px, South Enterprise Q4 measures 83/0/0 px and mixed totals are within 1 px|Unassessed|
|31|Only South Enterprise triggers the default NRR alert|Unassessed|
|32|Thresholds of 90, 95 and 100 flag 0, 2 and 5 cards respectively|Unassessed|
|33|Equality never alerts. All four shortfalls rounded to 100.0% show three decimals and accessible labels on card, summary, ranking and drawer|Unassessed|
|34|Bars share a scale above target and show a 100% marker|Unassessed|
|35|Zero attainment precedes positive values and missing values come last|Unassessed|
|36|Partial input gaps affect only dependent metrics|Unassessed|
|37|The shared axis shows 97.8%, target 105% and 107.7% after exclusion with a non-causal explanation. Filters recompute it and singletons omit comparison|Unassessed|
|38|The summary opens South Enterprise directly|Unassessed|
|39|All 11 drawer measures match the record|Unassessed|
|40|Escape closes the drawer|Unassessed|
|41|The drawer identifies unreported records|Unassessed|
|42|CSV preserves the selected source values|Unassessed|
|43|An unreported row exports 11 blank measures|Unassessed|
|44|CSV handles reordered keys, quotes and commas|Unassessed|
|45|Three desktop columns, two tablet and phone columns, width spread at most 1 px. At 1280 English cards have equal heights and value and change baselines within 2 px|Unassessed|
|46|No horizontal scrolling or obscured ticks or legends at the four test sizes|Unassessed|
|47|Visible default text is at least 12 CSS pixels|Unassessed|
|48|Seven text color pairs achieve at least 4.5:1 contrast|Unassessed|
|49|Lite bars achieve at least 3:1 against white|Unassessed|
|50|The SHA manifest verifies|Unassessed|


---

# 二元验收

满分 100，及格线 100，初始未评。每项通过得 2 分，否则 0 分。核对 evidence/replay.log、截图、browser.py 和 metrics.py，未自动覆盖的项目按题面手测。

|序号|独立通过条件|状态|
|---|---|---|
|1|2026 年 48 个唯一主键|未评|
|2|2025 年 47 个唯一基期键|未评|
|3|CSV 与 JSON 逐字段一致|未评|
|4|独立 Python 复算退出码 0|未评|
|5|TypeScript 构建退出码 0|未评|
|6|四视口 file 打开零 HTTP 请求|未评|
|7|四视口控制台零错误|未评|
|8|80 组条件六卡实际值逐一与真值相同|未评|
|9|80 组条件六卡同比逐一与真值相同|未评|
|10|80 组条件六卡环比逐一与真值相同|未评|
|11|80 组条件六卡达成率逐一与真值相同|未评|
|12|Q4 ARR 仅当季 5760.7 万元|未评|
|13|Q4 NRR 加权 97.8%|未评|
|14|Q4 CAC 两项增加均标不利|未评|
|15|Q1 西部标准版同比缺失|未评|
|16|Q4 华北标准版 SLA 缺失且无单位占位|未评|
|17|Q2 全量 CAC 缺失且无单位占位|未评|
|18|西部轻享版 Q1 保留六卡、无可见图和诊断行、跨列提示含重置|未评|
|19|重置恢复 Q4 全量 NRR 及 12 行|未评|
|20|六卡均可切换趋势|未评|
|21|默认目标虚线 105%|未评|
|22|CAC 四季各有至少 44×44 CSS 像素触点|未评|
|23|逐季触摸显示相应季度|未评|
|24|逐季聚焦按 Enter 显示相应季度|未评|
|25|CAC Q2 明示新客月毛利缺报|未评|
|26|CAC Q2 两侧不连线|未评|
|27|缩放保留所查季度|未评|
|28|四根 ARR 柱各三层且标万元|未评|
|29|单产品提示仅显示已选产品|未评|
|30|全零 12 层均为 0px，Q4 华南旗舰为 83/0/0px，混合柱总高误差至多 1px|未评|
|31|默认仅华南旗舰版 NRR 预警|未评|
|32|阈值 90、95、100 对应 0、2、5 张预警卡|未评|
|33|相等不报警，四例舍入 100.0% 的不足值在卡、摘要、排行、抽屉有三位原值及可访问说明|未评|
|34|超额条形共用尺度并标 100% 线|未评|
|35|零达成排在正达成之前且缺失末置|未评|
|36|局部空字段仅使依赖指标不可算|未评|
|37|默认同轴显示实值 97.8%、目标 105%、剔除后 107.7%，注明非因果，筛选重算且单条无对照|未评|
|38|首屏明细直达华南旗舰版|未评|
|39|抽屉 11 个原始量逐字段一致|未评|
|40|Esc 可关闭抽屉|未评|
|41|未报送抽屉明确提示|未评|
|42|当前切片 CSV 原值一致|未评|
|43|未报送行导出 11 个空字段|未评|
|44|CSV 乱序键和引号逗号可还原|未评|
|45|桌面三列、平板手机双列，同排宽差至多 1px，1280 英文卡等高且主数及同比环比基线差至多 2px|未评|
|46|四视口无横滚及刻度图例遮挡|未评|
|47|默认可见文字至少 12 CSS 像素|未评|
|48|七组文字对比度至少 4.5:1|未评|
|49|轻享版柱色对白底至少 3:1|未评|
|50|文件 SHA 校验通过|未评|

ground_truth.json 的键为 季度|区域|产品线|滞后季数。1 代表环比，4 代表同比。每项按 ARR、NRR、CAC、毛利、活跃、SLA 排列，每行依次为本期、基期、差值、达成率，单位见字典。比较不允许容差或从展示值反推。
