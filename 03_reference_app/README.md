# 离线运行
直接打开本目录 index.html，保留同目录 JS 与 CSS。构建时回到交付根目录，按根 README 准备 TypeScript 5.9.3 后执行以下 PowerShell 命令。

```powershell
python 02_inputs/generate.py
node ../node_modules/typescript/lib/tsc.js -p 03_reference_app
```
