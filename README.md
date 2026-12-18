> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit csv2md** — 本仓库保留为历史参考。

# csv2md

> 零依赖的 CSV → Markdown 表格转换器:分隔符自动嗅探、竖线安全转义、列对齐可调。
> 给写文档的人用的:从 Excel/数据库导出的 CSV,一条命令进 Markdown。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-20%20passing-success)

## ✨ 特性

- 📋 **标准 Markdown 管道表格**:表头 + 对齐行 + 数据行
- 🍴 **分隔符自适应**:逗号 / 分号 / 制表符 / 竖线自动嗅探,`-d` 可指定
- 🛡 **安全转义**:反斜杠先加倍、竖线转义为 `\|`,单元格换行转换为 `<br>`
- 🧱 **参差行列容错**:短行补空、长行截断(以表头列数为准)
- 🎨 **列对齐可调**:`--aligns left,center,right`
- 🚰 **管道友好**:文件缺省读标准输入;`--json` 结构化输出
- 🧪 **20 个单元测试**(输入→输出锚定);真实 wheel 三系统 × 三 Python 版本 CI

## 📦 安装

```bash
git clone https://github.com/JAKE1266/csv2md.git
cd csv2md
PYTHONPATH=src python -m csv2md --help

pip install .                 # 或安装为命令(获得 csv2md 命令)
```

## 🚀 快速上手

```bash
csv2md data.csv
csv2md data.tsv -d ";" --aligns "left,center,right"
some_command | csv2md
```

### 效果预览

```
$ csv2md data.csv
| 名称 | 数量 |
| --- | --- |
| 键盘 | 3 |
| 鼠标 | 5 |
```

渲染后:

| 名称 | 数量 |
|------|------|
| 键盘 | 3 |
| 鼠标 | 5 |

## ❓ 常见问题

**Q: 单元格里含竖线或换行会破坏表格吗?**
不会。`|` 自动转义为 `\|`,换行转换为 `<br>`;原有反斜杠会先加倍,避免组合字符被错误解析。

**Q: 行的列数不一致怎么办?**
以表头列数为准:短行自动补空单元格,长行截断多余部分。

**Q: 从 Excel 导出的 CSV 带 BOM 怎么办?**
API、文件输入和标准输入都会忽略开头的 UTF-8 BOM,不会把 BOM 带进表头。

**Q: 想发布到 PyPI?**
`csv2md` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
csv2md/
├── .github/workflows/ci.yml   # CI:真实 wheel/sdist × 三系统 × Python 3.9-3.13
├── src/csv2md/
│   ├── core/convert.py        # 纯函数:CSV → Markdown(嗅探/转义/对齐)
│   └── cli.py                 # 命令行入口
├── tests/                     # 20 个单元测试与已安装冒烟
├── MANIFEST.in                # sdist 测试与更新日志清单
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--align-auto` 按内容推断数值列右对齐
- [ ] Markdown → CSV 反向转换

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
