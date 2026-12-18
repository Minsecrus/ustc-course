# USTC 历年试卷库 — 工作约定

## 不复审
- 每项任务只用一个 agent 完成。不设复审、critic、对抗验证之类的第二个 agent，也不做"先执行一遍、再让另一个 agent 复查一遍"的双重流程。
- 规划和转录工作流里只保留执行步骤。质量靠本地脚本检查：`scripts/build_unit.py`（构建与缺字/超宽检查）、`scripts/lint_unit.py`、`scripts/check_batch.py`、`scripts/audit.py`。

## 规范所在
- 试卷收录范围、命名、单一源 `.tex` 结构（`\ExamTitle` + 每题 `examq` / `examans`）：`.handoff/CONVENTIONS.md`
- 转录执行步骤：`.handoff/WORKER_GUIDE.md`
- 统一导言区：`_latex_unified_preamble.tex`（每份 `.tex` 逐字以它开头）
