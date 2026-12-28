# Foldline · KPI overview 02599 · bilingual edition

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

Run the integrity check before changing anything. Use a disposable copy for replay because it rewrites screenshots, generated data, JavaScript and logs. In PowerShell, with Python 3.13 and Node 24 available, run the following from the copy. Only initial tool installation may require network access.

```powershell
python 04_rubric/check.py
npm install --prefix .. --no-audit --no-fund typescript@5.9.3
python -m pip install playwright==1.62.0
python -m playwright install chromium
$env:TSC_JS=(Resolve-Path ../node_modules/typescript/lib/tsc.js).Path
python 04_rubric/replay.py
python 04_rubric/check.py --scan
```

SHA256SUMS excludes itself and Git metadata. Rebuilt images and logs may differ across platforms. The reference package contains the original replay log separately.

## 双语版补充

首次打开默认为英语，页首和抽屉均可切换，浏览器禁用存储时选择仅在当前页面生效。新增 locale.ts、locale.js、languages.py、wireframe.en.svg、英文截图与 original-replay.log。以下保留原版说明。

---

# 折线云 · 经营总览 02599 | v1.1.1 交付版本

直接双击 **03_reference_app/index.html**，无需服务器、联网、包安装或构建。建议使用现代 Chromium。先看默认 Q4 的 NRR，再点击华南旗舰版查看同群原值。点卡切指标，点图查季度。

## 交付树

- 01_prompt/brief.md 为合成中文委托及三轮需求
- 02_inputs/ 包含 facts.json、facts.csv、dictionary.md、generate.py、wireframe.svg、palette.svg
- 03_reference_app/ 包含 README.md、index.html、style.css、app.ts、tsconfig.json 和离线产物 app.js、data.js
- 04_rubric/ 包含 rubric.md、rubric.json、ground_truth.json、独立 truth.py 及 metrics.py、browser.py、check.py、replay.py
- evidence/ 包含交互报告 report.md、原始 replay.log 和七张 PNG
- 根目录另有来源及许可 PROVENANCE_AND_LICENSE.md、查重说明 UNIQUENESS_CHECK.md、逐文件清单 SHA256SUMS 和换行策略 .gitattributes

## 从干净副本复测

先在未改动的根目录执行 `python 04_rubric/check.py`。SHA256SUMS 按相对路径列出全部文件，仅排除自身与 Git 内部元数据。复制到独立空目录后操作，日志和截图会被覆盖。不要把依赖放入交付目录。实测 Windows 11、Python 3.13.1、Node 24.18.0，工具安装示例供新环境准备，已有依赖可直接跳过。安装可能需要网络，本次使用本机缓存和已有浏览器。

```powershell
npm install --prefix .. --no-audit --no-fund typescript@5.9.3
python -m pip install playwright==1.62.0
python -m playwright install chromium
```

在副本的根目录执行以下命令，按实际工具目录指定 TSC_JS。本机干净副本与 node_modules 同处隔离测试区，路径为 ../node_modules/typescript/lib/tsc.js。

```powershell
$env:TSC_JS=(Resolve-Path ../node_modules/typescript/lib/tsc.js).Path
python 04_rubric/replay.py
```

重放依次运行版本查询、生成、复算、编译、指标校验、无头浏览器和扫描。单步命令见 evidence/replay.log，日志中的 $TSC_JS 在 PowerShell 请用 $env:TSC_JS。单独构建执行 `python 02_inputs/generate.py` 和 `node $env:TSC_JS -p 03_reference_app`。不要对交付原件重新生成摘要。只有制作新版本才执行 `python 04_rubric/check.py --write`。截图随系统字体和浏览器版本可能变化。
