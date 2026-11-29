# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.1] - 2026-11-29

### 修复
- 带引号的换行单元格转换为 `<br>`,不再破坏 Markdown 表格行结构
- 反斜杠先加倍再转义竖线,避免组合字符被错误解析
- API 与命令行统一忽略 UTF-8 BOM
- 命令行标准输入统一为 UTF-8 strict,输出与帮助信息在非 UTF-8 控制台下保持可读

### 改进
- 单元测试增至 20 项,补充多行单元格、组合转义、BOM 与 cp1252 控制台回归
- sdist 包含更新日志与测试,新增真实发行包已安装冒烟
- CI 构建 wheel/sdist,并在三系统 × Python 3.9/3.11/3.13 下仓库外离线安装真实 wheel

## [1.0.0] - 2026-11-28

### 新增
- CSV → Markdown 管道表格转换:表头自动识别(可 `--no-header` 关闭并生成「列N」)
- 分隔符自动嗅探(逗号/分号/制表符/竖线,`-d` 可指定)
- 单元格竖线安全转义(`\|`);短行补空、长行截断(以表头列数为准)
- `--aligns` 每列对齐(left / center / right)
- `--json` 输出;文件或标准输入
- 15 个单元测试;GitHub Actions 三系统 × 三 Python 版本 CI
