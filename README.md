# USTC 历年试卷库

中国科学技术大学（USTC）[历年试卷](https://minsecrus.github.io/ustc-course/)与[笔记、练习](https://minsecrus.github.io/ustc-course/materials/)。每份试卷由一份 LaTeX 源码生成在线阅读页与 PDF。

- 无答案的卷：`试题` PDF + 在线阅读页；
- 有答案的卷：`试题`、`纯答案`、`试题+答案`（一题一答）三个 PDF + 三个在线阅读页。

图形一律用 TikZ / circuitikz / pgfplots 矢量重绘。

## 收录现状

| 学科 | 课程数 | 试卷数 | 其中附答案 |
| :--- | :---: | :---: | :---: |
| 数学类 | 70 | 894 | 431 |
| 物理类 | 23 | 271 | 115 |
| 计算机与电子类 | 19 | 143 | 67 |
| 入学、招生与资格考试 | 8 | 56 | 23 |
| 政治类 | 3 | 5 | 2 |
| 其他课程 | 2 | 6 | 3 |
| **合计** | **125** | **1375** | **641** |

“附答案”包含仅有部分手写作答的试卷。2025 年秋季学期计算机程序设计期末 A 卷仅附部分批注。

全部 19 个课程组的规划清单（共 1375 份）均已完成，每份试卷都有统一规范的单一源 `.tex` 及构建出的 PDF。

另收录 **47 篇课程资料**，关联 19 门课程。含 17 篇课程笔记、11 篇复习提纲、7 篇专题练习、7 篇习题解答和 5 篇导读。跨课程引用共用一个阅读地址，资料数量单独统计。可从首页「笔记与练习」按关键词和类型筛选，也可以在相关课程的试卷表格上方展开「课程资料」。

Evans 第 5、6、7、8、12 章可在笔记和习题解答之间切换，第 9 章仅有笔记。手写稿经过节编，量子力学长篇笔记提供导读和习题定位。2020 年版修课指南仅作历史参考。各篇注明整理范围、出处和已知缺项。

## 仓库结构

```text
ustc-course/
├── courses/<discipline>/<course>/
│   ├── meta.json                 # 课程信息与试卷清单
│   ├── latex/<name>/<name>.tex   # 单一源 .tex（及图片资源）
│   ├── pdf/<name>.pdf            # 试题
│   ├── pdf/<name>-answers.pdf        # 纯答案（有答案时）
│   └── pdf/<name>-with-answers.pdf   # 试题+答案（有答案时）
├── materials/<group>/
│   ├── index.json                # 资料清单，含课程关联和出处
│   ├── <slug>.tex                # 自包含的课程资料
│   └── pdf/<slug>.pdf            # 单份阅读版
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

## 维护课程资料

在 [materials](materials/) 的分组目录内添加一份独立的 `.tex`，沿用统一导言区，用 `\ExamTitle` 标题和普通章节组织正文。每篇只生成一份 PDF，无需设置试卷的题答模式。图片用 TikZ 重绘。请勿加入原始扫描件、外部正文依赖或个人联系方式。

在同目录的 `index.json` 数组中登记全站唯一的 `slug`、与正文一致的 `title`、对应课程路径数组 `courses`、资料类别 `kind`、简介 `summary` 和署名与整理说明 `credit`。跨课程资料可列出多个课程，首项用于总目录分组。通用选课指南的课程数组可为空。见[示例清单](materials/guides/index.json)。

在仓库根目录使用 Python、PyMuPDF、XeLaTeX、Pandoc 与现有 TikZ 转换工具。新建或修改资料后，可单独更新资料和课程索引，保留已有试卷阅读页及插图。

```bash
python scripts/build_materials.py                 # 全部资料，也可在末尾指定一个或多个 slug
python scripts/generate_vitepress_docs.py --skip-pages
python scripts/check_materials.py                 # 核对目录、课程关联、PDF、插图和链接
python scripts/check_md_leaks.py                  # 需先安装站点依赖
```

生成的阅读页在 `docs/materials/`，目录数据和侧栏在 `docs/.vitepress/`。更正正文请修改源文件后重新生成。站点的 PDF 和源码链接指向所配置的仓库分支，尚未发布的资料可直接打开本地文件。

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

> 本仓库资料仅供学习参考，请勿用于商业用途。转录难免有误，欢迎提 Issue 指正。
