---
title: "2024 年秋季学期数学分析 A1 期中试卷参考解答"
---

# 2024 年秋季学期数学分析 A1 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2024-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-a1/2024-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2024-fall-midterm.pdf)

</div>

本试卷满分100分，前两题每题15分，后七题每题10分。

1. 对正整数 $n$，

   $$
   f'(x)=n(1-x)^n-n^2x(1-x)^{n-1}
   =n(1-x)^{n-1}[1-(n+1)x].
   $$

   因此在 $[0,1]$ 上最大值取于 $x=1/(n+1)$，

   $$
   M(n)=\frac{n}{n+1}\left(\frac{n}{n+1}\right)^n
   =(1+1/n)^{-(n+1)}\to\boxed{e^{-1} }.
   $$

2. 记 $[t]=\lfloor t\rfloor$。当 $x\ne0$，

   $$
   |f(x)-1|=|x|\left|\lfloor1/x\rfloor-1/x\right|\le|x|,
   $$

   故 $f$ 在 $0$ 连续。若 $x_0\ne0$ 且 $1/x_0$ 不是整数，连续性保证某邻域内 $\lfloor1/x\rfloor$ 恒等于同一整数，故 $f$ 在该邻域是线性函数。若 $x_0=1/n$，$n\in\mathbb Z\setminus\{0\}$，因 $1/x$ 在不穿过零点的小邻域严格递减，左、右侧的取整值分别为 $n,n-1$，所以

   $$
   f(x_0-)=1,\qquad f(x_0+)=(n-1)/n\ne1.
   $$

   因此连续点恰为 $\boxed{\mathbb R\setminus\{1/n:n\in\mathbb Z,\ n\ne0\} }$。

   间断点类型：对每个非零整数 $n$，在 $x_0=1/n$ 有

   $$
   f(x_0)=f(x_0-)=1,\qquad f(x_0+)=(n-1)/n.
   $$

   两侧极限有限而不等，所以均为第一类跳跃间断点。右极限减左极限为 $-1/n$，其绝对大小为 $1/|n|$。零点连续，其他点也连续，故没有可去间断点或第二类间断点。

3. （原参考解答未给出本题解答。）

   注：本题表达式 $x^\alpha\cos(x^{-\beta})$ 对一般实参数未给出零点定义和负半轴的实值约定。例如 $\alpha=4,\beta=1$ 时，零点延拓为 $0$ 可有二阶导数，延拓为 $1$ 则不连续。须先规定定义域和零点赋值。

4. 设 $g(x)=e^x(\sin x+\cos x)$，则

   $$
   g'(x)=2e^x\cos x,\qquad g''(x)=2e^x(\cos x-\sin x),
   $$

   故 $g(0)=1,\ g'(0)=2,\ g''(0)=2$。左侧多项式对应值为 $c,b,2a$。逐阶接合要求 $c=1,b=2,2a=2$。反之取

   $$
   \boxed{a=1,\quad b=2,\quad c=1},
   $$

   零点处二阶导数存在，左右二阶导数均趋于 $2$；其余点光滑，故 $f''$ 在整个实轴连续。

5. 原命题不成立。取偶数项 $a_{2k}=0$，奇数项 $a_{2k-1}=1$。若 $m+n$ 为偶数，则 $a_{m+n}=0$；若为奇数，则 $a_{m+n}=1=a_m+a_n$，满足全部条件。但根式的偶数子列为零，奇数子列为一。

6. 若 $f(z)=0$ 且 $z\in[a,b]$，则对任意 $x_1\in[a,b]$ 及 $0<\lambda<1$，数 $\lambda f(x_1)$ 介于 $f(x_1)$ 与 $f(z)=0$ 之间。由介值定理，在以 $x_1,z$ 为端点的闭区间内可取 $x_2$，使 $f(x_2)=\lambda f(x_1)$。

   反之，设题中的等式条件成立。连续函数 $|f|$ 在 $[a,b]$ 上达到最小值，设最小值为 $m=|f(x_1)|$。取 $\lambda=1/2$，由条件可得 $x_2$ 使 $|f(x_2)|=m/2$。最小值的定义给 $m\le m/2$，而 $m\ge0$，故 $m=0$，即 $f$ 在 $[a,b]$ 上有零点。零点可以是端点。

7. 令 $h(x)=f(x)-bx-c$，则 $h$ 连续且 $h(x)\to0$。任给 $\varepsilon>0$，取 $X>a$ 使 $t\ge X$ 时 $|h(t)|<\varepsilon/4$。由 $h$ 在 $[a,X+1]$ 一致连续，取 $\delta_0>0$ 使该区间内距离小于 $\delta_0$ 的点对满足 $|h(x)-h(y)|<\varepsilon/2$。令

   $$
   \delta=\min\{\delta_0,1/2,\varepsilon/[2(|b|+1)]\}.
   $$

   若 $x,y\ge a$ 且 $|x-y|<\delta$，当二者均不小于 $X$，尾段估计给出 $|h(x)-h(y)|<\varepsilon/2$；否则两者都在 $[a,X+1]$，也有同一估计。故

   $$
   |f(x)-f(y)|\le|h(x)-h(y)|+|b||x-y|<\varepsilon.
   $$

   所以 $f$ 一致连续。

8. 原命题不成立。例如 $f\equiv0$ 满足所列三点等值且在闭区间上为凸函数。即使要求非常值，取 $[-1,1]$、$c=-1$、$f(x)=x^2$，仍满足等值条件且严格凸。

9. 对任意 $\varepsilon>0$，令 $g(x)=f(x)-\varepsilon\cosh x$。由题设，

   $$
   e^{-|x|}g(x)\longrightarrow-\varepsilon/2 \quad (|x|\to\infty),
   $$

   故 $g(x)\to-\infty$ 于两端，并在某个有限点取得全局最大值。又 $g''\ge g$。若该最大值为正，在最大点有 $0\ge g''\ge g>0$，矛盾。故 $f(x)\le\varepsilon\cosh x$ 对每个 $x$ 成立。固定 $x$ 并令 $\varepsilon\downarrow0$，得 $f(x)\le0$。
