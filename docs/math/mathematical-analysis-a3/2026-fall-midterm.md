---
title: "2026 年秋季学期数学分析 A3 期中试卷（回忆版）"
---

# 2026 年秋季学期数学分析 A3 期中试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2026-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a3/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2026-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2026-fall-midterm.pdf)

</div>

## T1  正项级数与相邻项几何平均数

设数列 $\{a_n\}$ 满足 $a_n>0$（$n\ge 1$），且正项级数 $\sum_{n=1}^{\infty}a_n$ 收敛。证明级数

$$
\sum_{n=1}^{\infty}\sqrt{a_na_{n+1} }
$$

也收敛。并说明反向命题不成立，即 $\sum\sqrt{a_na_{n+1} }$ 收敛不能推出 $\sum a_n$ 收敛。

## T2  交错级数的敛散性

对参数 $\alpha>0$，讨论级数

$$
\sum_{n=1}^{\infty}(-1)^n\bigl(\sqrt[n]{n}-1\bigr)^{\alpha}
$$

的敛散性，并判断它何时绝对收敛、何时条件收敛。

## T3  反正切复合函数的幂级数展开

设

$$
f(x)=\arctan\frac{2x}{1-x^2},\qquad -1<x<1,
$$

其中 $\arctan$ 取主值。求 $f(x)$ 在 $x=0$ 处的麦克劳林展开。

## T4  幂级数的收敛区间与和函数

求幂级数

$$
\sum_{n=1}^{\infty}\frac{(-1)^n}{n(2n-1)}x^{2n}
$$

的收敛区间，并求其和函数。

## T5  非一致收敛级数的逐项积分

对 $0<x<1$，定义

$$
S_1(x)=\sum_{n=1}^{\infty}x^{2n}\ln x.
$$

（1）证明该级数在 $(0,1)$ 上逐点收敛但不一致收敛；

（2）计算广义积分

$$
\int_0^1 S_1(x)\,dx,
$$

并通过计算各项的原函数、证明所得函数项级数一致收敛，说明逐项积分的合法性。

## T6  函数列的一致有界性与连续函数复合

设函数列 $\{f_n\}$ 中每个 $f_n$ 都在紧区间 $[-a,a]$ 上连续，并且

$$
f_n\longrightarrow f
$$

在 $[-a,a]$ 上一致收敛。

（1）证明函数列 $\{f_n\}$ 一致有界，即存在常数 $M>0$，使得对任意 $n\ge 1$ 及 $x\in[-a,a]$，均有

$$
|f_n(x)|\le M.
$$

（2）设 $g$ 在包含所有 $f_n(x)$ 和 $f(x)$ 取值的某个闭有界区间 $[-M,M]$ 上连续。证明

$$
g(f_n(x))\longrightarrow g(f(x))
$$

在 $[-a,a]$ 上一致收敛。

## T7  递增数列有界性与级数收敛的等价关系

设数列 $\{a_n\}$ 严格递增且 $a_1>1$。证明

$$
\{a_n\}\text{ 有界}\quad\Longleftrightarrow\quad\sum_{n=1}^{\infty}\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }\text{ 收敛}.
$$
