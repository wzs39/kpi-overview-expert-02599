# Foldline v2 · Offline verification / 离线验证

Windows 11 · Python 3.13.1 · Playwright 1.62.0 · Chromium 151.0.7922.34 · TypeScript 5.9.3. Open `03_reference_app/index.html` via `file://`. The app uses local files only. The browser tests disable network access. No hardware touch device or other browser engine was tested.

## Verification / 验证路径

| Command from root | Expected evidence / 核对点 |
|---|---|
| `python 04_rubric/check.py` | SHA256SUMS covers all files except itself and Git metadata. Run before writing anything. |
| `python 04_rubric/decimal_check.py` | CSV → Decimal, 95 keys, 80 filters × 2 lags × 6 cards × 4 fields, 3,840 exact matches. Three SVGs parsed and checked for forbidden embeds. |
| `python 04_rubric/polish.py` | Read-only browser pass on shipped JS. Both locales show 0 visible charts, 0 rows and 6 placeholders for Q1 West Lite. Reset restores 12 rows. Export retains 11 blanks in 14 or 16 columns. |
| `python 04_rubric/replay.py` | Fresh disposable archive only. Preflight checks the original. Rebuild from source after removing six generated files. [Command log and byte comparisons](replay.log). [Earlier edition](original-replay.log). |
| `python 04_rubric/check.py --scan` | Eight text rules and PNG chunk allowlist. Zero hits. This cannot establish ownership or inspect every pixel for private data. |

`browser.py` and `languages.py` capture evidence and compare the rendered values in English and Simplified Chinese. `polish.py --capture` adds ten screenshots. Use copies for screenshot generation. State changes include touch, reduced motion, language changes inside an open drawer, keyboard access to the weakest row, Escape and focus restoration. The two counts at a 100% threshold cover five of six cards and one of twelve NRR segments.

## Edge cases / 边界

四个达成率均显示 100.0%，按未舍入值严格小于阈值预警。Q1 华南、Q2 华东的活跃留存分别为 99.963%、99.976%，Q3 华北与 Q4 华东旗舰的 SLA 分别为 99.993%、99.969%。前三项是区域汇总。抽屉和排行保留汇总说明，单条核算按原记录展示。双语各检查四处可见文本和 aria-label，以及 90、95、100 三个阈值上下及相等九种情形。

华南旗舰 Q4 柱高为 83/0/0px。全零 12 层均为 0px，混合柱总高最大误差小于 0.036px。1440、1280、768 双语实测卡高及主数、达成、同比、环比相对基线极差为 0px。可见文字至少 12px，交互触点至少 44px，折线图触点 46px。截图和数值验证仅覆盖所列平台与样本。

## Screenshot index / 共 23 张 PNG

- `1440en.png`, `1440overview.png`, `1280en.png`, `1280overview.png`, `768en.png`, `768overview.png`, `390en.png`, `390overview.png` are full pages captured at 1440×900, 1280×720, 768×1024 and 390×844.
- `1440drawer.png`, `390drawer.png`, `390enDrawer.png`, `390CAC.png`, `320enMissing.png` cover drawer and narrow screens.
- `1280x800`, `empty`, `threshold`, `drawer`, `gap` each have `-en.png` and `-zh-CN.png` variants at 1280×800. Threshold and gap use full-page capture. The gap screenshot shows the isolated Q1 dot and the single keyboard focus ring on Q2.
