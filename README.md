# USTC 历年试卷库

中国科学技术大学（USTC）历年考试试卷。每份试卷由**一份统一规范的 LaTeX 源码**生成全部输出：

- 无答案的卷：`试题` PDF + 在线阅读页；
- 有答案的卷：`试题`、`纯答案`、`试题+答案`（一题一答）三个 PDF + 三个在线阅读页。

图形一律用 TikZ / circuitikz / pgfplots 矢量重绘。

## 收录现状

| 学科 | 课程数 | 试卷数 | 其中附答案 |
| :--- | :---: | :---: | :---: |
| 数学类 | 25 | 332 | 244 |
| 物理类 | 7 | 122 | 57 |
| 计算机与电子类 | 4 | 69 | 26 |
| **合计** | **36** | **523** | **327** |

已收录：数学分析 A1/A2/A3/B1/B2/B3、全国大学生数学竞赛（第 1–17 届）、几何与拓扑（拓扑学、微分几何、黎曼几何、微分流形等）、组合与计算数学、理论力学、电动力学、热力学与统计物理、量子力学、固体物理、计算物理、信号与系统、数字电路、模拟电路、电路基本理论。

其余课程（线性代数、复变/复分析、实分析与泛函、微分方程、概率统计、代数、普通物理、计算机软件类、入学考试等）仍在整理中。

## 仓库结构

```text
ustc-course/
├── courses/<discipline>/<course>/
│   ├── meta.json                 # 课程信息与试卷清单
│   ├── latex/<name>/<name>.tex   # 单一源 .tex（及图片资源）
│   ├── pdf/<name>.pdf            # 试题
│   ├── pdf/<name>-answers.pdf        # 纯答案（有答案时）
│   ├── pdf/<name>-with-answers.pdf   # 试题+答案（有答案时）
│   └── raw/                      # 原始扫描件 / 原卷备份
├── docs/                         # VitePress 站点（不含任何 PDF，文件直链本仓库）
├── scripts/                      # 构建、检查与站点生成脚本
└── _latex_unified_preamble.tex   # 全库统一导言区
```

试卷命名：`<学年起始年>-<fall|spring|summer>-<midterm|final|...>[-变体]`，如 `2021-fall-midterm-h`；竞赛为 `cmc-<届>-<prelim|final>-<math|nonmath>`。

## 单一源结构与编译

每份 `.tex` 以 `_latex_unified_preamble.tex` 开头，正文结构为：

```latex
\ExamHasAnswerstrue          % 仅当有答案
\begin{document}
\ExamTitle{2021 年秋季学期实分析（H）期中试卷}
\begin{enumerate}
\item
\begin{examq}
题干……
\end{examq}
\begin{examans}
本题答案……
\end{examans}
\end{enumerate}
\end{document}
```

一键构建某份试卷的全部 PDF（需 XeLaTeX，MiKTeX / TeX Live 均可）：

```bash
python scripts/build_unit.py courses/<discipline>/<course>/latex/<name>/<name>.tex
```

也可直接用 `xelatex` 指定模式：`xelatex -jobname=<name>-answers "\def\ExamMode{answers}\input{<name>.tex}"`（模式：`questions` / `answers` / `full`）。

## 在线站点

```bash
npm install
python scripts/generate_vitepress_docs.py --repo Minsecrus/ustc-course --branch main
npm run docs:dev      # 本地预览
npm run docs:build    # 构建（公式由浏览器端 KaTeX 渲染）
```

`main` 分支上 `docs/` 有改动时，GitHub Actions 会自动构建并部署到 GitHub Pages（`.github/workflows/deploy-docs.yml`）。

## 资料来源与致谢

- [USTC 数学课程往年试卷（ustcmathexam.github.io）](https://ustcmathexam.github.io/)
- [USTC 物理课程往年试卷（ustcphyexam.github.io）](https://ustcphyexam.github.io/)
- [USTC 学习资料（zhangjy9610.me）](https://www.zhangjy9610.me/USTCdata.html#exams)
- 历届同学整理的课程资料与数学分析现行版 LaTeX 试卷。

> 本仓库资料仅供学习参考，请勿用于商业用途。转录难免有误，请以 `raw/` 中的原卷为准，欢迎提 Issue 指正。
