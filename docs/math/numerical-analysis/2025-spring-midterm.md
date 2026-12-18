---
title: "2025 年春季学期数值分析期中试卷"
---

# 2025 年春季学期数值分析期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-analysis/2025-spring-midterm-answers) / [试题+答案](/math/numerical-analysis/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2025-spring-midterm.pdf)

</div>

1. 对 Hermite 插值数据 $f(0) = 1$，$f'(0) = 1$，$f''(0) = 0$，$f(1) = 1$，$f'(1) = 0$ 写出 Newton 差商表，并写出插值函数。

2. 在 $[-2, 1]$ 区间上求函数 $f(x) = |x|$ 的最佳一致逼近线性多项式函数。

3. 求自然三次样条函数，使其插值数据 $(-1, 1)$，$(0, -1)$ 和 $(2, 1)$。

4. 考虑如下数值积分公式：

   $$
   \int_{-1}^{1} f(x)\,\mathrm{d} x \approx w_0 f(-\alpha) + w_1 f(\alpha),
   $$

   其中 $0 < \alpha \le 1$。

   - (1) 当要求数值积分公式对线性多项式准确成立时，证明 $w_0 = w_1 = 1$ 与 $\alpha$ 的选择无关。
   - (2) 求 $\alpha$ 的特殊取值，使得数值积分公式对 $2$ 次多项式准确成立。

5. 考虑权函数为 $w(x) = -\ln(x)$ 的加权 $L_2$ 空间。

   - (1) 构造 $(0, 1)$ 区间上的 $0, 1, 2$ 次正交多项式。
   - (2) 给出 $(0, 1)$ 区间上的 $1$ 点和 $2$ 点 Gauss 积分公式的积分节点和权重。

6. 当 $u(x) \in H_{per}^{r}[0, 2\pi]$ 时，对其三角函数逼近

   $$
   \mathcal{P}_{2N} u(x) = \sum_{|n| \le N} \hat{u}_n e^{inx},
   $$

   估计 $\|u - \mathcal{P}_{2N} u\|_{L^2[0, 2\pi]}$。

7. 设函数 $f \in \mathcal{C}[-a, a]$ 是一个偶函数，证明该函数的最佳一致逼近也是偶函数。
