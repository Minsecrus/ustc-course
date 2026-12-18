---
title: "2024 年秋季学期数学分析 A1 期末试卷"
---

# 2024 年秋季学期数学分析 A1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2024-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a1/2024-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2024-fall-final.pdf)

</div>

本试卷共 7 道大题。第 2 至 6 题每题 10 分，第 7 题 5 分。

1. 计算题。每题 9 分，共 45 分。

   1. 已知三次多项式 $f(x)$ 满足 $f^{(i)}(1)=1$（$i=0,1,2,3$）。求不定积分

      $$
      \int\frac{f(x)}{(x-1)^2}\,\mathrm{d} x.
      $$

   2. 已知 $f(x)$ 在 $[0,3]$ 上连续，单调递增且有反函数 $f^{-1}(x)$。已知 $f(0)=0$，$f(3)=2$，且 $\int_0^3f(x)\,\mathrm{d} x=2$。求 $\int_0^2f^{-1}(x)\,\mathrm{d} x$。

   3. 求定积分

      $$
      \int_{-\pi}^{\pi}\frac{\sin^2x}{1+e^{-x} }\,\mathrm{d} x
      $$

      的值。

   4. 已知 $f(x)=\int_0^xe^{-t^2}\,\mathrm{d} t$。求定积分 $\int_0^1x^2f(x)\,\mathrm{d} x$ 的值。（结果中可含有 $f(x)$。）

   5. 求曲线 $y=(x-1)(x-2)$ 与 $x$ 轴围成的封闭图形绕 $y$ 轴旋转得到的旋转体的体积。

2. 已知

   $$
   f(x)=\begin{cases}\dfrac1{(x-1)^{\alpha-1} },&1<x\le e,\\[2ex]\dfrac1{x\ln^{\alpha+1}x},&x>e,\end{cases}
   $$

   则当反常积分 $\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛时，求 $\alpha$ 的取值范围。

3. 已知 $f(x)$ 在 $\mathbb R$ 上连续，且 $\int_0^xtf(2x-t)\,\mathrm{d} t=\frac12\arctan x^2$。若 $f(1)=1$，求 $\int_1^2f(x)\,\mathrm{d} x$。

4. 设 $f(x)\in R[a,b]$，且 $f(x)>0$，$\forall x\in[a,b]$。证明：$\int_a^bf(x)\,\mathrm{d} x>0$。

   又问：若 $f(x)\in R[a,b]$，$f(x)$ 非负且不恒为 0，上述结论是否仍正确？若正确请给出证明，若不正确请给出反例。

5. 已知 $f(x)\in C^1[0,1]$，且 $f(0)=0$。证明：

   $$
   \int_0^1f(x)\,\mathrm{d} x\le\frac23\left(\int_0^1(f'(x))^2\,\mathrm{d} x\right)^{\frac12}.
   $$

6. 已知 $f(x)$ 在任意有限区间上可积，且 $\displaystyle\lim_{x\to+\infty}f(x)=l$。证明：

   $$
   \lim_{x\to+\infty}\frac{\int_0^xf(x)\,\mathrm{d} x}x=l.
   $$

7. 已知 $f(x)\in C^3(-\infty,+\infty)$，且 $|f(x)|$，$|f'''(x)|$ 在 $\mathbb R$ 上均有界。证明：$|f'(x)|$，$|f''(x)|$ 在 $\mathbb R$ 上有界。记 $M_i=\sup\limits_{x\in\mathbb R}f^{(i)}(x)$（$i=0,1,2,3$）（原文如此）。证明：

   $$
   M_1\le\frac12(9M_0^2M_3)^{\frac13}.
   $$
