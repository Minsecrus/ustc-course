---
title: "2023 年春季学期数值分析期末试卷（回忆版）"
---

# 2023 年春季学期数值分析期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-analysis/2023-spring-final-answers) / [试题+答案](/math/numerical-analysis/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2023-spring-final.pdf)

</div>

1. 叙述多项式插值误差插值定理并给出定理的证明。

2. 

   $$
   f(x) = |x + 2|,\quad x \in [-3, 0],
   $$

   构造一次多项式在连续函数范数意义下逼近 $f$。

3. 证明对任意的二阶光滑 $f$，存在一个 $y$，使得

   $$
   \int_0^1 x f(x)\,\mathrm{d} x = \frac{1}{2} f\Bigl(\frac{2}{3}\Bigr) + \frac{1}{72} f''(y).
   $$

4. 考虑积分公式

   $$
   \int_0^1 f(x)\,\mathrm{d} x = \frac{1}{N}\Bigl(a_0\bigl(f(x_0) + f(x_{N-1})\bigr) + a_1\bigl(f(x_1) + f(x_{N-2})\bigr) + \sum_{i=2}^{N-3} f(x_i)\Bigr),
   $$

   其中 $x_i = i/N$。

   问最多可以如何选择 $a_0$ 和 $a_1$ 使得精度达到多少阶，并且计算出精度最高的时候的 $a_0$ 和 $a_1$。

5. 考虑空间 $V_h = \{v : v|_{I_j} \in P^k(I_j),\ 1 \le j \le N\}$，其中 $I_j = (x_{j-1}, x_j)$，$1 \le j \le N$，$x_j = jh$，$h = \frac{1}{N}$。
   $P^k(I_j)$ 是定义在区间 $I_j$ 上次数不超过 $k$ 的多项式。假设函数 $u \in C^{(k+2)}[0, 1]$，$u(x)$ 在空间 $V_h$ 的投影 $u_h$ 满足

   $$
   \|u - u_h\|_2 \le \|u - v\|_2,\quad v \in V_h.
   $$

   1. 证明存在依赖于 $u(x)$ 的导数的常数 $C$，使得 $\|u - u_h\|_2 \le C h^{k+1}$。
   2. 设 $\phi(x) \in C^{(k+2)}[0, 1]$，证明存在依赖于 $u(x)$ 和 $\phi(x)$ 的常数 $C$，使得

      $$
      \Bigl|\int_0^1 \bigl(u(x) - u_h(x)\bigr)\phi(x)\,\mathrm{d} x\Bigr| \le C h^{2k+2}.
      $$

6. 考虑单步法

   $$
   y_{n+1} = y_n + a h f(x_n, y_n) + b h f\bigl(x_n + r h,\ y_n + r h f(x_n, y_n)\bigr).
   $$

   1. 证明上述方法相容当且仅当 $a + b = 1$。
   2. 证明上述方法的精度不超过 $2$ 阶。
   3. 选择一组系数是 $a, b, r$ 保证该单步方法是二阶的，并且把这个二阶单步方法写成欧拉向前格式的线性组合形式。
   4. 用上一问的格式来求解常微分方程组

      $$
      y' = -\lambda y,\quad y(0) = 1,
      $$

      证明 $y_n$ 有界的充要条件是 $h\lambda \le 2$。
   5. 考虑常微分方程组

      $$
      \begin{pmatrix} y_1'(x) \\ y_2'(x) \end{pmatrix}
      = \begin{pmatrix} 0 & 400 \\ -10 & -1004 \end{pmatrix}
      \begin{pmatrix} y_1(x) \\ y_2(x) \end{pmatrix},
      $$

      采用第三问的方法求解，$h = 0.01$ 是否是合适的步长？说说你选取步长的方法。
