# Foldline quarterly review · synthetic client brief

I lead operations analysis at a fictional B2B collaboration service. Sales reports growing recurring revenue while customer success sees existing accounts shrink. Build an offline dashboard that lets leadership decide where to follow up. Supply TypeScript source, reproducible build instructions and test evidence. The following requests are cumulative.

## V1 · Overview
Start at Q4 2026 with all regions and plans. Give us a short summary of where we stand against target before the meeting. Follow it immediately with six cards for ARR, NRR, CAC payback, gross margin, active account retention and ticket SLA compliance. Show actual, units, attainment and year-over-year and quarter-over-quarter differences. Preserve missing values and treat shorter payback as better. Use three columns at 1440×900 and 1280×720 and two at 768×1024 and 390×844. Make selection clear, keep text at least 12 CSS pixels with 4.5:1 contrast, avoid horizontal scrolling and keep labels unobstructed.

## V2 · Investigation
Sales asked whether a single renewal book could change our conclusion. Filter by 2026 quarter, region and plan. Select a metric to inspect four trailing quarters and the selected target, starting with NRR. Stack closing ARR by plan. Support mouse, keyboard and touch. Rank region-plan pairs by attainment, missing last. Show the weakest valid segment and recompute without it where possible. Plot both results on one scale with a target marker. Label this a sensitivity check and avoid causal claims. Explain isolated payback points when reports are missing. Open one record in a right drawer with formula, target and inputs. Escape closes it.

## V3 · Action
We need to assign follow-ups before the meeting ends. Let us open the weakest record by keyboard from the summary, verify numerator and denominator and return to it with Escape. Separate card counts from segment counts. Explain rounded alerts with a three-decimal comparison. Flag attainment strictly below 90%, 95% (default) or 100% using color and text or symbols. Refresh counts immediately. Export all filtered source rows, including unreported records, to UTF-8 CSV regardless of alert settings. Empty selections clear stale content. Reset all filters in one action. Show keyboard focus and respect reduced motion.

## Language update / 双语补充
Default to English, support instant Simplified Chinese switching and retain state. Preserve the presented precision and show sub-precision direction. Keep every quarterly target at least 44 × 44 CSS pixels during drawer resize.
首次默认英语，可即时切换简体中文，保留操作状态。微小变化保留方向，抽屉缩放时季度触点不小于 44 × 44 CSS 像素。

---

# 折线云经营会委托单 · 合成场景

我是企业协作软件「折线云」的经营分析负责人。季度会上，销售说年化收入在增长，客户成功团队却说老客在流失。请用附件做一个可直接打开的中文经营总览，让负责人先判断是否达标，再定位最值得回访的区域和产品线。品牌、委托、数据均属虚构。交付一页离线静态作品、TypeScript 源码、构建方法和复算证据。以下迭代累积生效。

## V1 · 总览
默认 2026Q4、全部区域与产品，请在首屏摘要说明离目标还有多远，摘要后紧接六张卡。按字典分别呈现 ARR、NRR、CAC 回收期、毛利率、活跃留存率、工单 SLA，包含实际值、单位、达成率、同比及环比变化。回收期越短越好。缺数不得按零处理。桌面 1440×900 和 1280×720 三列两行，平板 768×1024 和手机 390×844 两列纵向滚动。以原创建议稿为参考，突出当前指标，收敛颜色，手机可简化微图。字号至少 12px，正文与背景至少 4.5:1，轴标和图例互不遮挡，不能横向滚屏。

## V2 · 追问
销售追问，单个区域的一档产品会改变我们对续费的判断吗？季度限 2026 年，区域和产品线都能选全部或单项，三者联动。点击任一卡，左侧展示截至当季的四季折线及本期目标虚线，默认 NRR。按产品线堆叠显示同期四个 ARR 快照。鼠标、触摸和键盘可查每季数据。右侧按所选 KPI 的达成率从低到高排区域×产品，缺数在末。显示最低项及剔除它后的综合结果（可计算时），用同一标尺标出实值、剔除值和本期目标，标明敏感性测算，说明回收期孤点和缺报，避免把相关性当因果。点行展开右侧抽屉，查看唯一命中记录、目标、公式与原始金额或计数。Esc 可关。

## V3 · 行动
散会前要定回访名单，请让分析师用键盘从摘要直达当前最弱记录，先核对分子和分母，再看原始字段。区分卡片与切片的预警数量，舍入到阈值仍报警时附三位小数比较。预警线为达成率 90%、95%（默认）、100% 以下。切换即时改变卡片和列表的文字或符号、颜色与计数。按当前季和维度导出 UTF-8 CSV 原始行，阈值只影响标记。请保留未报送行供追查。未报送单切片要能见到空态、清空旧图和列表，一键重置恢复全部默认项。键盘焦点可见，减少动态效果偏好生效，不用远端字体或接口。

验收以 02_inputs/dictionary.md 为业务口径，04_rubric/rubric.md 为测试清单。
