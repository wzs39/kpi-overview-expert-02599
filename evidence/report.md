# Bilingual regression notes

Run the root README procedure on a disposable copy. The replay builds once for both locales and runs browser.py for the original Chinese flow and languages.py for the bilingual matrix. The raw first-release log is original-replay.log. Current results are in replay.log. Screenshots named by width with en show English, overview shows Chinese. The four main sizes are 1440×900, 1280×720, 768×1024 and 390×844. Additional tests cover breakpoints from 320 to 1161 CSS pixels. These are offline Playwright Chromium simulations, not physical devices or other engines. Text checks cover tested states and do not assess screen reader pronunciation.

The prior review measured 21.66 CSS pixels for a CAC hit area after narrowing a window with the drawer open. The former resize guard skipped chart layout. A ResizeObserver now recalculates the plot from its actual width without replacing the drawer. The new transparent targets measure 46 × 46 CSS pixels, including the missing quarter. Keyboard focus and selection are tested across resize and language changes.

Of 960 comparison slots, 16 nonzero values round to 0.0. The dictionary requires raw comparisons and one displayed decimal. For Q1 2026 overall QoQ, payback fell about 0.04103 months (favorable), margin fell about 0.02732 pp (unfavorable) and SLA rose about 0.02188 pp (favorable). Arrows and accessible higher-precision labels preserve direction without negative zero. No threshold or oracle values changed.

The scanner checks text for eight patterns and screens PNG chunk types. It cannot detect all private information or read image pixels. No remote platform or external similarity check is part of replay.

## 双语复测

共用同一构建，browser.py 重放中文流程，languages.py 覆盖双语与临界宽度。原版原始输出保留在 original-replay.log。原先抽屉打开时跳过尺寸更新，盲验记录触点缩至 21.66 像素。现按容器实际宽度独立重绘，触点实测 46×46 像素。960 个比较位中 16 个非零值舍入成 0.0，按未舍入值判方向。2026Q1 全量环比，回收期约降 0.04103 月为有利，毛利率约降 0.02732 个百分点为不利，工单达标率约升 0.02188 个百分点为有利。未修改原始输入、真值或阈值。

---

# 自测记录

从独立复制目录重建，浏览器 context 离线并监测 HTTP(S)、控制台 error 与页面异常。命令、版本、输出与退出码见 replay.log。无头 Chromium 以 CSS 像素模拟视口，未在实体手机或其他引擎验证。

|视口|证据|交互结果|
|---|---|---|
|1440×900|1440overview.png、1440drawer.png|全量 1920 值校验及下述流程通过|
|1280×720|1280overview.png|同一流程通过|
|768×1024|768overview.png|同一流程通过|
|390×844|390overview.png、390drawer.png|同一流程通过|

概览截图为整页，抽屉截图为当前视口。逐尺寸检查列数、宽差、页面宽度、刻度边框，核对默认预警首行及 CAC 方向，键盘查看折线，点击堆叠柱，调高阈值，筛选华南旗舰版、核对原值和导出，再切换西部轻享版 Q1、重置及切换六指标。截图人工检查图例、轴标、卡片。首轮手机曾记录无效 SVG 宽度，加入尺寸下限后复测无错误。

metrics.py 校验七组文字色。check.py --scan 搜索文本内邮箱、手机号、身份证形态、Windows 用户路径和常见密钥模式，检查正反斜杠 Windows 用户路径和现有摘要，PNG 按块类型白名单拒绝额外元数据，不解析像素，排除 Git 元数据。正则未命中不能排除所有隐私风险。以上记录限本地自测。

v1.1.0 增补四季触摸与键盘、缺报原因、首屏入口、缩放、未报送导出和内存注入反例。SLA 0/100 排在 722/1000 前，两者均先于 0/0，剔除后 72.2%。局部 closing 与 cost 缺失、四季零 MRR、乱序带引号字段均在页面内模拟，不更改输入。截图已复看桌面与手机。基线独立保存，重放扫描读取当时已有清单，生成最终摘要后再执行扫描和校验。

## v1.1.1
四视口重放并复看截图，390CAC.png 为点按 Q2 缺数点时的局部截图。数字与单位保持同一行，触控框仍为 44×44 CSS 像素。部分缺报注入样例前三季各两段 60 万元，末季仅可画 120 万元，另一段 mrr 为空且 opening 为 1000。统一尺度下四柱高度均为 100%，末季总值仍缺报。零支出、新客月毛利 10 元时，回收期为 0.0 个月，反向达成率分母为零。两项均在浏览器与独立真值脚本中断言，未修改内置事实或真值。

## Segment bar alignment / 诊断条对齐

The label used to determine each bar’s origin. A shared grid now fixes the label, plot, value and action columns. Missing explanations wrap below the bar. No rate was rounded for plotting. The table shows English Q4 West Lite and North Enterprise (both 101.5%) in CSS pixels. The marker is the left edge of the 100% pseudo-element. The baseline is a9a05f8. Run python 04_rubric/languages.py to verify current geometry across all 12 rows, both locales and 14 widths before and after switching.

原先标签长度会改变绘图区起点。现用统一网格，缺数原因另起一行。下表为英文默认 Q4 的西部轻享版和华北旗舰版条尾与目标线左缘坐标，单位为 CSS 像素。修复后两条条尾及目标线的差值均为零。未修改数据和达成率。

|Width 宽度|Old ends 原条尾|Old markers 原基线|New ends 新条尾|New markers 新基线|
|---|---|---|---|---|
|1440|1127.547 / 1156.781|1125.281 / 1154.500|1183.781 / 1183.781|1181.625 / 1181.625|
|1280|1037.906 / 1067.125|1035.704 / 1064.922|1089.813 / 1089.813|1087.750 / 1087.750|
|768|430.922 / 460.141|427.359 / 456.578|577.453 / 577.453|573.235 / 573.235|
|390|224.922 / 249.969|223.141 / 248.188|265.750 / 265.750|264.141 / 264.141|
|320|186.344 / 194.906|184.891 / 193.859|202.734 / 202.734|201.672 / 201.672|

## Reproducible captures / 截图复现

Before this change two independent replays of a9a05f8 changed only the 1440 drawer image (125027 bytes to 129337 and 129341 bytes). The affected rectangle was the background NRR card. Repeating the selection and opening the drawer showed a live transform transition, translateY −0.521449 px, then none 55 ms later. Fonts were loaded and the same drawer control retained focus. The normal 180 ms hover transition remains enabled in the product. The browser test waits for fonts, pending transitions and two frames, checks focus and the settled transform, then compares two complete PNG captures. Playwright disables animations only during capture. No image is excluded from SHA256SUMS.

原版两轮复验只有抽屉背景 NRR 卡片像素变化。实测打开时位移仍为 −0.521449 像素，55 毫秒后归零，字体与焦点状态一致。现等待字体、过渡结束和两帧布局，核对焦点和位移，再比较两次完整截图。仅截图期间禁用动画，成品保留动效。重放不改清单。

Waiting alone still left a 3 × 6 px difference in the rounded corner of the previously animated card in one concurrent replay. The evidence browser now requests reduced motion before navigation to prevent that compositing transition from starting. languages.py retains normal motion. No production animation was removed.

仅等待动画完成时，并发复测仍在圆角处观察到 3 × 6 像素范围的差异。browser.py 现从导航前就选择减少动效，避免触发动画合成，languages.py 仍验证正常动效环境。
