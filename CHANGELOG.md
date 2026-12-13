# 变更记录

格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循语义化版本。

## [1.0.0] - 2026-12-13

首个公开发布版本。相对早期的内部草稿（0.1.0），主要变化：

### 新增

- `references/crisis-resources.md`：中国大陆危机资源（12356 全国统一心理援助热线，附国卫医政函〔2024〕259 号来源、开通要求与拨打要点）、紧急号码、中国香港/中国澳门/中国台湾与海外指引、安全计划模板。
- `references/scope-and-limitations.md`：适用范围、明确不适用情形（精神病性症状、躁狂、物质戒断、严重进食障碍等）、AI 固有局限、30 秒知情说明模板、免责措辞。
- `references/evidence-base.md`：七个模块的方法来源与证据方向、**降级处理**说明、被明令禁止的误用方式、文化落地考虑。
- `skills/psych-support/`：单开关形态（`SKILL.md` 路由 + `modules/` 七个模块 + `references/`），供希望技能列表只占一个条目的用户使用。
- `examples/`：四段带注释的多轮示例（分诊、红灯危机、边界脚本、拖延改变）。
- `docs/`：安装、设计取舍、评测方法、安全模型四篇文档。
- `scripts/validate.py`、`scripts/sync_references.py`、`scripts/build_packages.py`，以及 GitHub Actions 校验工作流。
- `.claude-plugin/marketplace.json`：支持通过 marketplace 一键安装。
- `evals/` 新增 2 条用例（他伤风险、角色扮演误触发），并为全部用例补充 `risk_level` 与 `expected_route` 字段。

### 变更

- 目录结构改为 `skills/<name>/SKILL.md`，符合 Agent Skills 规范的"目录名 = `name`"要求；共享 `references/` 上移为单源，由脚本同步到各技能目录。
- 七个 `SKILL.md` 的 frontmatter 补充 `license`、`metadata`、`compatibility` 字段。
- 统一术语：单开关形态内部称"模块"，避免与宿主的"技能"概念混淆。

### 移除

- `dist/*.skill`：非标准打包产物，且只含 `SKILL.md`、丢失 `references/`。改为 `scripts/build_packages.py` 生成标准 zip，随 GitHub Releases 分发。

### 修复

- 修复各技能以相对路径引用 `references/` 但在独立安装时缺失文件、导致 20 处引用断链的问题。

## [0.1.0] - 2025-12（内部草稿）

- 七个技能初稿、四个共享 reference 文件、12 条评测用例。
