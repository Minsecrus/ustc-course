---
title: "2025 年春季学期数值分析期中试卷参考解答"
---

# 2025 年春季学期数值分析期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-analysis/2025-spring-midterm) / **答案** / [试题+答案](/math/numerical-analysis/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2025-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2025-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2025-spring-midterm.pdf)

</div>

1. red!75!black{（共 $15'$）}

   $$
   \begin{array}{cc|cccc}
   0 & 1 & 1 & 0 & -1 & 2 \\
   0 & 1 & 1 & -1 & 1 & \\
   0 & 1 & 0 & 0 & & \\
   1 & 1 & 0 & & & \\
   1 & 1 & & & &
   \end{array}
   \qquad \Rightarrow \qquad
   \begin{aligned}
   p(x) &= 1 - x - x^3 + 2x^3(x - 1) \\
   &= 1 - x - 3x^3 + 2x^4.
   \end{aligned}
   $$

   red!75!black{【评分标准：差商表 $10'$，插值函数 $5'$。】}

   【注：原件手写稿此处笔误将 $+x$ 写作 $-x$；按左侧差商表及 $f'(0) = 1$，正确的插值函数应为 $p(x) = 1 + x - x^3 + 2x^3(x - 1) = 1 + x - 3x^3 + 2x^4$。】

2. red!75!black{（共 $15'$）}设 $p(x) = ax + b$ 为 $f(x)$ 的最佳一致逼近线性多项式函数，则

   $$
   p(-2) - f(-2) = p(1) - f(1) = f(0) - p(0)
   \qquad \text{\textcolor{red!75!black}{（$10'$）} }
   $$

   在 $-2, 0, 1$ 处取到。

   $$
   \Rightarrow\quad a = -\frac{1}{3},\quad b = \frac{2}{3},
   \qquad p(x) = -\frac{1}{3}x + \frac{2}{3}.
   \qquad \text{\textcolor{red!75!black}{（$5'$）} }
   $$

3. red!75!black{（共 $15'$）}

   $$
   p(x) = \begin{cases}
   p_0(x), & x \le 0, \\
   p_1(x), & x \ge 0,
   \end{cases}
   \qquad
   \begin{aligned}
   p_0(x) &= a_0 x^3 + b_0 x^2 + c_0 x + d_0, \\
   p_1(x) &= a_1 x^3 + b_1 x^2 + c_1 x + d_1.
   \end{aligned}
   $$

   由 $p(x)$ 为三次样条，有

   $$
   p_0''(0) = p_1''(0) \implies b_0 = b_1,
   $$

   $$
   p(-1) = 1,\quad p(0) = -1,\quad p(2) = 1.
   $$

   又 $p(x)$ 为自然三次样条 $\implies p_0''(-1) = p_1''(2) = 0$，且 $p_0'(0) = p_1'(0)$。red!75!black{【评分标准：$0$ 处、$-1$ 处、$2$ 处条件各 $4'$（共 $4' + 4' + 4'$）。】}

   $$
   \Rightarrow\quad
   \begin{cases}
   a_0 = \dfrac{1}{2}, \\[4pt]
   b_0 = \dfrac{3}{2}, \\[4pt]
   c_0 = -1, \\
   d_0 = -1,
   \end{cases}
   \quad
   \begin{cases}
   a_1 = -\dfrac{1}{4}, \\[4pt]
   b_1 = \dfrac{3}{2}, \\[4pt]
   c_1 = -1, \\
   d_1 = -1,
   \end{cases}
   $$

   $$
   \Rightarrow\quad
   p(x) = \begin{cases}
   \dfrac{1}{2}x^3 + \dfrac{3}{2}x^2 - x - 1, & x \in [-1, 0], \\[6pt]
   -\dfrac{1}{4}x^3 + \dfrac{3}{2}x^2 - x - 1, & x \in [0, 2].
   \end{cases}
   \qquad \text{\textcolor{red!75!black}{（结果 $3'$）} }
   $$

4.

   - (1) 只需要考虑取 $f(x) = 1, x$，

     $$
     \int_{-1}^{1} 1\,\mathrm{d} x = w_0 + w_1, \qquad
     \int_{-1}^{1} x\,\mathrm{d} x = w_0(-\alpha) + w_1 \alpha.
     $$

     解得 $w_0 = w_1 = 0$。【注：原件此处笔误，由上述方程组应解得 $w_0 = w_1 = 1$。】
   - (2) 在 (1) 的基础上，只需要考虑取 $f(x) = x^2$，

     $$
     \int_{-1}^{1} x^2\,\mathrm{d} x = (-\alpha)^2 + \alpha^2.
     $$

     解得 $\alpha = 1/\sqrt{3}$。

5.

   - (1) 如下等式在计算中是有用的：

     $$
     \int_{0}^{1} x^n (-\ln x)\,\mathrm{d} x = \frac{1}{(n + 1)^2}.
     $$

     先取 $0$ 次多项式 $\phi_1(x) = 1$，那么 $1$ 次多项式为

     $$
     \phi_2(x) = x - \frac{\int_{0}^{1} x \cdot 1 (-\ln x)\,\mathrm{d} x}{\int_{0}^{1} 1 \cdot 1 (-\ln x)\,\mathrm{d} x} = x - \frac{1}{4}.
     $$

     $2$ 次多项式为

     $$
     \begin{aligned}
     \phi_3(x) &= x^2 - \frac{\int_{0}^{1} x^2 \cdot x (-\ln x)\,\mathrm{d} x}{\int_{0}^{1} 1 \cdot 1 (-\ln x)\,\mathrm{d} x}
     - \frac{\int_{0}^{1} x^2 \cdot (x - 1/4)(-\ln x)\,\mathrm{d} x}{\int_{0}^{1} (x - 1/4)^2 (-\ln x)\,\mathrm{d} x}\left(x - \frac{1}{4}\right) \\
     &= x^2 - \frac{1}{9} - \frac{5}{7}\left(x - \frac{1}{4}\right) \\
     &= x^2 - \frac{5}{7}x + \frac{17}{252}.
     \end{aligned}
     $$

     【注：原件此处第一项分子笔误印作 $x^2 \cdot x$，按正交化公式及后文数值 $1/9$ 应为 $\int_{0}^{1} x^2 \cdot 1 (-\ln x)\,\mathrm{d} x$。】

   - (2) $1$ 点的积分节点为 $\phi_2(x)$ 的根，即 $x_1 = 1/4$，权重为

     $$
     w_1 = \int_{0}^{1} (-\ln x)\,\mathrm{d} x = 1.
     $$

     $2$ 点的积分节点为 $\phi_3(x)$ 的根，即

     $$
     x_1 = \frac{5}{14} + \frac{\sqrt{106} }{42}, \qquad
     x_2 = \frac{5}{14} - \frac{\sqrt{106} }{42}.
     $$

     对应权重为

     $$
     \begin{aligned}
     w_1 &= \int_{0}^{1} \frac{x - x_2}{x_1 - x_2}(-\ln x)\,\mathrm{d} x = \frac{1}{2} - \frac{9}{4\sqrt{106} }, \\
     w_2 &= \int_{0}^{1} \frac{x - x_1}{x_2 - x_1}(-\ln x)\,\mathrm{d} x = \frac{1}{2} + \frac{9}{4\sqrt{106} }.
     \end{aligned}
     $$

6. 任取 $0 \le q \le r$，有

   $$
   \begin{aligned}
   \|u - \mathcal{P}_{2N} u\|^2
   &= \Bigl\|\sum_{|n| > N} \hat{u}_n e^{inx}\Bigr\|^2
   = 2\pi \sum_{|n| > N} |\hat{u}_n|^2 \\
   &\le 2\pi \sum_{|n| > N} \frac{1}{n^{2q} } |n^q \hat{u}_n|^2
   \le \frac{2\pi}{N^{2q} } \sum_{|n| > N} |n^q \hat{u}_n|^2
   = \frac{2\pi}{N^{2q} } \sum_{|n| > N} \bigl|\widehat{u^{(q)} }_n\bigr|^2 \\
   &\le \frac{1}{N^{2q} } \|u^{(q)}\|^2.
   \end{aligned}
   $$

   综上，

   $$
   \|u - \mathcal{P}_{2N} u\| \le \frac{1}{N^q} \|u^{(q)}\|, \qquad \forall\, 0 \le q \le r.
   $$

7. 若 $p(x)$ 是 $f(x)$ 的最佳一致逼近，记 $\|p - f\| = C = \min_{g \in V} \|f - g\|$，有

   $$
   \max_{x \in [-a, a]} |p(x) - f(x)| = C.
   $$

   取换元 $y = -x$，有

   $$
   C = \max_{y \in [-a, a]} |p(-y) - f(-y)| = \max_{y \in [-a, a]} |p(-y) - f(y)|.
   $$

   因此 $p(-x)$ 也为 $f(x)$ 的最佳一致逼近，由唯一性知 $p(x) = p(-x)$，$p(x)$ 为偶函数。
