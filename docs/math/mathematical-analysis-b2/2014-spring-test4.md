---
title: "2014 年春季学期数学分析 B2 第四次测试试卷"
---

# 2014 年春季学期数学分析 B2 第四次测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2014-spring-test4-answers) / [试题+答案](/math/mathematical-analysis-b2/2014-spring-test4-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test4/2014-spring-test4.tex)

</div>

1. （16分，每小题8分）

   - (1) 有限闭区间 $[a,b]$ 上的可积且平方可积的函数一定是绝对可积的。这个命题是否成立？如成立，请证明；否则给出反例。

   - (2) 把函数 $f(x)=x^3$ 在区间 $[1,2]$ 上按周期为1进行 Fourier 展开，那么得到的 Fourier 级数的收敛域是什么？在这个收敛域上，级数是否一致收敛？这个级数在 $x=0$ 处的值是多少？

2. （30分）设 $f(x)=|x|,\ x\in[-\pi,\pi]$。

   - (1) （5分）把 $f$ 延拓到整个直线上，称为周期为 $2\pi$ 的函数。写出延拓后函数的定义；

   - (2) （10分）计算出 $f(x)$ 在 $[-\pi,\pi]$ 上展开得到的 Fourier 级数；

   - (3) （5分）上述 Fourier 级数是否收敛？若收敛，极限是什么？请说明理由。

   - (4) （10分）求下述两个级数的和：

     - (a) $\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^2}$；

     - (b) $\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^4}$。

3. （10分）设 $f$ 在 $[-\pi,\pi]$ 上可导，$f'$ 可积且平方可积。如果 $f(-\pi)=f(\pi)$，证明：

   $$
   \lim_{n\to+\infty}na_n=\lim_{n\to+\infty}nb_n=0,
   $$

   其中 $a_n$ 和 $b_n$ 为 $f$ 在 $[-\pi,\pi]$ 上的 Fourier 系数。

4. （24分）考虑函数族：

   $$
   N_1(x)=\begin{cases}1,&0\le x<1,\\0,&\text{else},\end{cases}
   \qquad N_m(x)=\int_0^1N_{m-1}(x-t)\,\mathrm{d} t,\quad m\ge2.
   $$

   - (1) （10分）证明：$\displaystyle N_m(x)=\underbrace{N_1(x)*N_1(x)*\cdots*N_1(x)}_{m\text{项} }$，其中 $*$ 表示卷积运算。

   - (2) （10分）给出 $N_m(x)$ 的 Fourier 变换 $F[N_m](\lambda)$。

   - (3) （4分）当 $m=1,2,\ldots$ 时，$F[N_m](\lambda)$ 经 Fourier 逆变换的结果是什么？请说明理由。

5. （20分，每小题10分）考虑函数 $f(x)=e^{-\beta x}$，其中 $\beta>0,\ x>0$。

   - (1) 计算 $f(x)$ 的 Fourier 正弦变换的表达式；

   - (2) 利用上述结果，证明：当 $\alpha>0,\ \beta>0$ 时，有

     $$
     \int_0^{+\infty}\frac{x\sin\beta x}{\alpha^2+x^2}\,\mathrm{d} x=\frac\pi2e^{-\alpha\beta}.
     $$
