# Foldline · KPI overview 02599 · v2

| Edition / 版本 | Snapshot / 固定入口 | Evidence / PNG |
|---|---|---|
| v1.1.1 | [d7205a5](https://github.com/wzs39/kpi-overview-expert-02599/tree/d7205a55baf10ac55aee3a2f4c14b9e4b05a58ef) | 7 |
| Bilingual / 双语 | [43bdf37](https://github.com/wzs39/kpi-overview-expert-02599/tree/43bdf371d3268245c5ceb9bee6b02cd774a4b0a5) | 13 |
| v2 / 本版 | [Offline app / 离线入口](03_reference_app/index.html) · [SHA256SUMS](SHA256SUMS) | [23](evidence/report.md) |

双击 **03_reference_app/index.html** 即可离线使用。首次打开为英语，页首与明细抽屉均可切换简体中文。摘要按当前范围重新定位最低达成切片，用 Tab、Enter 查原始行，Esc 返回。

Open **03_reference_app/index.html** directly in a modern browser. No server, network or installation is required to use the dashboard. English is the first-run default. Switch to 简体中文 in the header or details drawer. When local storage is unavailable, the selection lasts until reload. Storage for local files can vary by browser and path.

Start with Q4 NRR. Open South Enterprise from the summary to inspect the two revenue snapshots. The exclusion comparison describes sensitivity, not causation. Use Tab and Enter to inspect a point and Escape to close details.

## Buyer checklist / 买家验收索引

|Criterion / 标准|Evidence / 文件与验证|
|---|---|
|1. One assignment, four parts / 单题四部分|[Brief 题面](01_prompt/brief.md) · [Inputs 素材](02_inputs/dictionary.md) · [App 成品](03_reference_app/index.html) · [Rubric 评分](04_rubric/rubric.md)|
|2. Clean launch and behavior / 干净启动与操作|Open index.html offline. 按下文准备隔离副本后运行 `python 04_rubric/replay.py` · [Report 报告](evidence/report.md)|
|3. Visual, functional and exact numeric checks / 视觉、功能、定量|[50 binary checks 二元判据](04_rubric/rubric.json) · [Oracle 真值](04_rubric/ground_truth.json) · `python 04_rubric/languages.py`|
|4. Sources and usage rights / 来源及训练改写许可|[Order-specific terms 订单许可](PROVENANCE_AND_LICENSE.md) · `python 04_rubric/check.py --scan` checks privacy patterns only, not ownership. 扫描不证明权属。|
|5. Expert KPI scenario and comparison limits / 场景与查重边界|[Traceable case 案例](UNIQUENESS_CHECK.md) · `python 04_rubric/metrics.py` · `python 04_rubric/check.py` verifies original bytes before replay. 请先核对未改动副本。|

## Files and reproduction

Read 01_prompt/brief.md, then 02_inputs/dictionary.md. The latter folder includes CSV, JSON, generation code, a bilingual palette and separate English and Chinese wireframes. The offline implementation and locale resources live in 03_reference_app. The tests, exact oracle and dual-format scorecard are in 04_rubric. See evidence/report.md for reproduction limits, PROVENANCE_AND_LICENSE.md for terms and UNIQUENESS_CHECK.md for comparison scope.

Run the integrity check before changing anything. Use a freshly extracted archive without .git for replay because it rewrites screenshots, generated data, JavaScript and logs. In PowerShell, with Python 3.13 and Node 24 available, run the following from the copy. Only initial tool installation may require network access.

```powershell
python 04_rubric/check.py
python 04_rubric/decimal_check.py
npm install --prefix .. --no-audit --no-fund typescript@5.9.3
python -m pip install playwright==1.62.0
python -m playwright install chromium
$env:TSC_JS=(Resolve-Path ../node_modules/typescript/lib/tsc.js).Path
python 04_rubric/replay.py
python 04_rubric/check.py --scan
```

SHA256SUMS excludes itself and Git metadata. Rebuilt images and logs may differ across platforms. The reference package contains the original replay log separately.

## 干净复测

先在原件执行 `python 04_rubric/check.py`、`python 04_rubric/check.py --scan` 和 `python 04_rubric/decimal_check.py`。按上方示例准备工具后，在原件可只读执行 `python 04_rubric/polish.py`。请在独立解压副本中执行 replay.py，依赖放到副本之外。重放先检查原件清单、扫描、Decimal 和离线交互，随后删除副本的六件生成物，从源代码重建，再对照保留的原字节。日志与截图随浏览器和系统字体可能有差异。旧版原始日志单独保留在 evidence/original-replay.log。
