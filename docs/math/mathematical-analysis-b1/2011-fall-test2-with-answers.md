---
title: "2011 年秋季学期数学分析 B1 第二次测试试卷及参考解答"
---

# 2011 年秋季学期数学分析 B1 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-test2) / [答案](/math/mathematical-analysis-b1/2011-fall-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test2-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-test2/2011-fall-test2.tex) · [🗂️ 原合集（第 10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （50 分）计算题。

   - (1) 求函数 $f(x)=x\mathrm{e}^{-x^2}$ 在 $\mathbb{R}$ 上的最大值，最小值和凸凹区间。

     **【解答】** $f'(x)=\mathrm{e}^{-x^2}-2x^2\mathrm{e}^{-x^2}=\mathrm{e}^{-x^2}(1-2x^2)$。
     令 $f'(x)=0\Longrightarrow x=\pm\dfrac1{\sqrt2}$。

     $$
     \begin{aligned}
     f''(x)&=-2x\mathrm{e}^{-x^2}(1-2x^2)+\mathrm{e}^{-x^2}(-4x)\\
     &=2x\mathrm{e}^{-x^2}(2x^2-3).
     \end{aligned}
     $$

     令 $f''(x)=0\Longrightarrow x=0,\pm\sqrt{\dfrac32}$。

     $$
     f\left(\frac1{\sqrt2}\right)=\frac1{\sqrt{2\mathrm{e} } },\qquad f\left(-\frac1{\sqrt2}\right)=-\frac1{\sqrt{2\mathrm{e} } },\qquad
     \lim_{x\to+\infty}f(x)=0,\qquad\lim_{x\to-\infty}f(x)=0.
     $$

     因此 $f(x)_{\max}=\dfrac1{\sqrt{2\mathrm{e} } }$，$f(x)_{\min}=-\dfrac1{\sqrt{2\mathrm{e} } }$。

     凹（$f''<0$）：$\left(-\infty,-\sqrt{\dfrac32}\right)$，$\left(0,\sqrt{\dfrac32}\right)$；

     凸（$f''>0$）：$\left(-\sqrt{\dfrac32},0\right)$，$\left(\sqrt{\dfrac32},+\infty\right)$。

   - (2) 计算极限 $\displaystyle\lim_{x\to+\infty}\left(1+\frac1x\right)^{x^2}\mathrm{e}^{-x}$。

     **【解答】** 当 $x>0$ 时取对数。由 $\ln(1+t)=t-\frac12t^2+O(t^3)$（$t\to0$），得

     $$
     \ln\left[\left(1+\frac1x\right)^{x^2}\mathrm{e}^{-x}\right]=x^2\ln\left(1+\frac1x\right)-x=-\frac12+O\left(\frac1x\right).
     $$

     取指数得极限为 $\mathrm{e}^{-1/2}$。

   - (3) 计算极限 $\displaystyle\lim_{x\to0}\frac{2\cos x-\sqrt{1+6x}-\mathrm{e}^{-3x} }{\ln(1-x^2)}$。

     **【解答】** 原式

     $$
     =\lim_{x\to0}\frac{2\left(1-\frac{x^2}2\right)-\left(1+3x-\frac92x^2\right)-\left(1-3x+\frac{9x^2}2\right)}{-x^2}=\lim_{x\to0}\frac{-x^2}{-x^2}=1.
     $$

   - (4) 计算 $\sqrt[4]2$，精确到 $10^{-3}$（注意：要求给出计算过程，不允许使用计算器）。

     **【解答】** 手算平方得

     $$
     1.189^2=1.413721<1.414,\qquad 1.414^2=1.999396<2,
     $$

     以及

     $$
     1.1895^2=1.41491025>1.4143,\qquad 1.4143^2=2.00024449>2.
     $$

     故 $1.189^4<2<1.1895^4$。由于正半轴上四次方严格递增，$1.189<\sqrt[4]{2}<1.1895$。四舍五入到千分位得 $\sqrt[4]2\approx\boxed{1.189}$，误差小于 $5\times10^{-4}$。

   - (5) 水果公司在对其最新电子产品 iDayDream 售前市场调研发现，如以 3000 元的价格出售 iDayDream，会有一百万顾客有购买意向，此时每台 iDayDream 会有 1000 元的利润；而每当价格提升或降低 100 元，潜在顾客会在原来基础上降低或增加 $5\,\%$。试求对水果公司而言 iDayDream 的最佳定价以及此时的利润。（在计算中，你可以使用：当 $x$ 靠近 0 时，$\ln(1+x)\approx x$）

     **【解答】** 设单价 $p$，$k=(p-3000)/100$，单位成本为 $2000$ 元。最优解取决于对“在原来基础上”的理解。

     **理解一**：每次变动的是初始顾客数的 $5\%$。总利润为 $10^6(1000+100k)(1-0.05k)$，此二次函数在 $k=5$ 取最大值，故定价 $3500$ 元，利润 $11.25$ 亿元。

     **理解二**：每涨 $100$ 元都使当时的顾客数减少 $5\%$。连续化模型的利润为 $P(k)=10^6(1000+100k)\cdot0.95^k$（$k\ge0$）。由

     $$
     (\ln P)'=\frac1{10+k}+\ln0.95=0
     $$

     得

     $$
     k_*=-\frac1{\ln0.95}-10,\qquad p_*=2000-\frac{100}{\ln0.95}\approx3949.57\ \text{元},
     $$

     利润为 $10^6(1000+100k_*)\cdot0.95^{k_*}$ 元（按题给近似 $\ln0.95\approx-0.05$，则 $k_*\approx10$，定价约 $4000$ 元）。若价格只取整百元，$P(k+1)/P(k)=0.95(k+11)/(k+10)$，故 $k=9,10$ 并列最优，即定价 $3900$ 元或 $4000$ 元，利润同为 $10^6\cdot1900\cdot0.95^9$ 元。

     每降 $100$ 元使当前顾客数增加 $5\%$ 的情形在非负毛利范围内不优于原价：第 $j$ 次降价后的利润为 $10^6(1000-100j)\cdot1.05^j$，随 $j\ge0$ 递减。

2. （10 分）设多项式 $\displaystyle f(x)=\prod_{i=1}^k(x-x_i)^{n_i}$，其中 $k\ge2$，$n_1,\cdots,n_k$ 为正整数，且 $\displaystyle\sum_{i=1}^k n_i=n$，$x_1<x_2<\cdots<x_k$。证明：对于 $1\le i\le k-1$，存在 $x_i<\xi_i<x_{i+1}$，使得

   $$
   f'(x)=n\prod_{i=1}^k(x-x_i)^{n_i-1}\prod_{i=1}^{k-1}(x-\xi_i).
   $$

   **【解答】** 用乘积法则得

   $$
   f'(x)=\prod_{i=1}^k(x-x_i)^{n_i-1}g(x),\qquad
   g(x)=\sum_{i=1}^k n_i\prod_{j\ne i}(x-x_j).
   $$

   多项式 $g$ 的次数为 $k-1$，首项系数为 $\sum_i n_i=n$。因 $f(x_i)=f(x_{i+1})=0$，由 Rolle 定理，存在 $\xi_i\in(x_i,x_{i+1})$ 使 $f'(\xi_i)=0$；各 $\xi_i$ 互异且均不同于任一 $x_j$，故都是 $g$ 的根。由次数及首项系数得 $g(x)=n\prod_{i=1}^{k-1}(x-\xi_i)$，所求即得。

3. （10 分）设 $p,q$ 为正实数且 $\dfrac1p+\dfrac1q=1$。求证：对于 $x_1,x_2>0$，$\displaystyle x_1x_2\le\frac{x_1^p}p+\frac{x_2^q}q$。

   **【解答】** 因为 $y=\ln x$ 是凹函数（$y''<0$），故

   $$
   \ln\left(\frac{x_1^p}p+\frac{x_2^q}q\right)\ge\frac1p\ln(x_1^p)+\frac1q\ln(x_2^q)=\ln(x_1x_2).
   $$

   所以 $\displaystyle x_1x_2\le\frac{x_1^p}p+\frac{x_2^q}q$。

4. （10 分）设函数 $f(x)$ 在区间 $[-A,A]$（$A$ 为正常数）上满足 $f''=-f$。证明：

   $$
   f(x)=f(0)\cos x+f'(0)\sin x.
   $$

   **【解答】** 记右边为 $h(x)$，令 $g=f-h$，则 $g''=-g$ 且 $g(0)=g'(0)=0$。在 $(-A,A)$ 内有

   $$
   \bigl(g^2+(g')^2\bigr)'=2g'(g+g'')=0.
   $$

   由中值定理，$g^2+(g')^2$ 在 $(-A,A)$ 内恒等于其在 $0$ 处的值 $0$，故 $g\equiv0$。由 $f,h$ 在端点连续，结论延及闭区间 $[-A,A]$。

5. （20 分）设 $f(x)$ 在 $[a,b]$ 上一阶可导，在 $(a,b)$ 内二阶可导，且 $f(a)=f(b)=0$，$f'(a)f'(b)>0$。证明：

   - (1) 存在 $\xi\in(a,b)$，$f(\xi)=0$；

     **【解答】** （端点导数按单侧导数理解。）在 $a$ 右侧充分近处，差商 $f(x)/(x-a)$ 与 $f'(a)$ 同号，故 $f(x)$ 与 $f'(a)$ 同号；在 $b$ 左侧充分近处，$f(x)/(x-b)$ 与 $f'(b)$ 同号，故 $f(x)$ 与 $f'(b)$ 反号。两个端点导数同号，故存在 $a<x'<x''<b$ 使 $f(x')f(x'')<0$，由零点定理，存在 $\xi\in(x',x'')$ 使 $f(\xi)=0$。（本小问只用到一阶可导。）

   - (2) 存在 $a<\xi_1<\xi_2<b$，$f'(\xi_1)=f(\xi_1)$，$f'(\xi_2)=f(\xi_2)$；

     **【解答】** 令 $g(x)\overset{\triangle}=f(x)\mathrm{e}^{-x}$，则 $g'(x)=[f'(x)-f(x)]\mathrm{e}^{-x}$，且 $g(a)=g(b)=g(\xi)=0$。由 Rolle 定理，
     $\exists\xi_1\in(a,\xi)$，$\xi_2\in(\xi,b)$，使 $g'(\xi_1)=g'(\xi_2)=0$，即 $f'(\xi_1)=f(\xi_1)$，$f'(\xi_2)=f(\xi_2)$。

   - (3) 存在 $\eta\in(a,b)$，$f''(\eta)=f(\eta)$。

     **【解答】** 令 $h(x)\overset{\triangle}=[f(x)-f'(x)]\mathrm{e}^x$，则 $h'(x)=[f(x)-f''(x)]\mathrm{e}^x$。
     由 (2) 知 $h(\xi_1)=h(\xi_2)=0$，于是 $\exists\eta\in(\xi_1,\xi_2)$，$h'(\eta)=0$，即 $f''(\eta)=f(\eta)$。
