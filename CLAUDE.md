# USTC 历年试卷库 — 工作约定

## 不复审
- 每项任务只用一个 agent 完成。不设复审、critic、对抗验证之类的第二个 agent，也不做"先执行一遍、再让另一个 agent 复查一遍"的双重流程。
- 规划和转录工作流里只保留执行步骤。质量靠本地脚本检查：`scripts/build_unit.py`（构建与缺字/超宽检查）、`scripts/lint_unit.py`、`scripts/check_batch.py`、`scripts/audit.py`。

## 原始试卷文件不发布
- 原始 PDF / 扫描件 / 照片 / Word 只在本地源目录里作为转录依据，绝不复制进 `courses/`，也不提交（`.gitignore` 已忽略 `courses/*/*/raw/`）。
- 网站和 `meta.json` 里不出现任何指向或提及原始文件的内容（链接、文件名、"原卷 / 合集 / 扫描件"之类的入口）。只发布我们自己的 `.tex` 和编译出的 PDF。
- `.tex` 注释里也不写原始文件名。

## 规范所在
- 试卷收录范围、命名、单一源 `.tex` 结构（`\ExamTitle` + 每题 `examq` / `examans`）：`.handoff/CONVENTIONS.md`
- 转录执行步骤：`.handoff/WORKER_GUIDE.md`
- 统一导言区：`_latex_unified_preamble.tex`（每份 `.tex` 逐字以它开头）
