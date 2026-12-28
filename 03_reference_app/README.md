# Offline build

Open index.html alongside data.js, locale.js, app.js and style.css. From the repository root with the tools in the root README installed, run the following. Both languages share the same calculations. Add source phrase mappings in locale.ts and rebuild.

```powershell
python 02_inputs/generate.py
node ../node_modules/typescript/lib/tsc.js -p 03_reference_app
```

两种语言共用同一计算逻辑，语言资源位于 locale.ts，修改后需重新编译。

---

# 离线运行
直接打开本目录 index.html，保留同目录 JS 与 CSS。构建时回到交付根目录，按根 README 准备 TypeScript 5.9.3 后执行以下 PowerShell 命令。

```powershell
python 02_inputs/generate.py
node ../node_modules/typescript/lib/tsc.js -p 03_reference_app
```
