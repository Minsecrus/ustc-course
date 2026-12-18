---
title: "2026 年秋季学期数学分析 B3 第 15 章课堂小测验试卷"
---

# 2026 年秋季学期数学分析 B3 第 15 章课堂小测验试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2026-fall-quiz-ch15.pdf) · [⬇️ 下载 PDF（39 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2026-fall-quiz-ch15.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2026-fall-quiz-ch15/2026-fall-quiz-ch15.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2026-fall-quiz-ch15.pdf)

</div>

满分 20 分

1. （6 分）设实值连续的 $2\pi$ 周期函数列 $\{f_n\}$ 在 $\mathbb{R}$ 上一致收敛于 $f$。证明：对每个固定的频率，$f_n$ 的 Fourier 系数收敛于 $f$ 的相应系数。这里采用记号

   $$
   \begin{aligned}
   a_k(h)&=\frac1\pi\int_{-\pi}^{\pi}h(x)\cos kx\,\mathrm{d} x\qquad(k\ge0),\\
   b_k(h)&=\frac1\pi\int_{-\pi}^{\pi}h(x)\sin kx\,\mathrm{d} x\qquad(k\ge1).
   \end{aligned}
   $$

2. （6 分）设实值函数列 $\{f_n\}\subset C([0,1])$ 一致等度连续，且

   $$
   \int_0^1|f_n(x)|\,\mathrm{d} x\to0.
   $$

   证明：$f_n$ 在 $[0,1]$ 上一致收敛于零。

3. （8 分）设 $\{f_n\}\subset C([0,1])$ 为实值函数列，一致等度连续，且对每个整数 $k\ge0$，都有

   $$
   \lim_{n\to\infty}\int_0^1x^kf_n(x)\,\mathrm{d} x=0.
   $$

   下文 $\|h\|_\infty=\sup_{x\in[0,1]}|h(x)|$。题设没有预先假定 $\{f_n\}$ 一致有界。

   - (1) （4 分）证明 $\{f_n\}$ 一致有界。
   - (2) （4 分）证明 $f_n$ 在 $[0,1]$ 上一致收敛于零。
