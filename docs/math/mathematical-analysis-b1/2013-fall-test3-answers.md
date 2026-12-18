---
title: "2013 年秋季学期数学分析 B1 第三次测试试卷参考解答"
---

# 2013 年秋季学期数学分析 B1 第三次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test3) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2013-fall-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test3-answers.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test3/2013-fall-test3.tex) · [🗂️ 原合集（第 15-16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 8-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1.

   - (1) 原式 $\displaystyle=\int\frac{(x-3)+8}{(x-3)^2+4}\,d(x-3)$。设 $x-3=2\tan t$，

     $$
     \text{原式}=\int(\tan t+4)\cos^2t\,d\tan t=\int(\tan t+4)\,dt=-\ln\cos t+4t+C.
     $$

   - (2) 设 $\sqrt{1-x}=t$，$x=1-t^2$。

     $$
     \begin{aligned}
     \text{原式}&=\int_1^0(1-t^2)t\,d(1-t^2)=\int_1^0 2t^2(t^2-1)\,dt\\
     &=\int_1^0(2t^4-2t^2)\,dt=\left.\left(\frac25t^5-\frac23t^3\right)\right|_1^0=\frac4{15}.
     \end{aligned}
     $$

   - (3) 原式

     $$
     \begin{aligned}
     &=-\int_1^{+\infty}\ln x\,d\frac1{1+x}=\left.-\frac{\ln x}{1+x}\right|_1^{+\infty}+\int_1^{+\infty}\frac{dx}{(1+x)x}\\
     &=\int_1^{+\infty}\left(\frac1x-\frac1{x+1}\right)dx=\left.(\ln x-\ln(x+1))\right|_1^{+\infty}=\left.\ln\frac{x}{x+1}\right|_1^{+\infty}=\ln2.
     \end{aligned}
     $$

   - (4) 结果为 $\displaystyle\begin{cases}\frac13x^3-\frac23+C,&x\le-1,\\x+C,&-1<x<1,\\\frac14x^4+\frac34+C,&x\ge1.\end{cases}$

2.

   - (1) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n\sqrt{1+3k/n} }=\int_0^1\frac{dx}{\sqrt{1+3x} }=\left.\frac23\sqrt{1+3x}\right|_0^1=\frac23$。

   - (2) 由积分中值定理，原式 $=\displaystyle\lim_{x\to+\infty}a\frac{(\ln\xi)^n}{\xi+2}$（$\xi\in[x,x+a]$），而

     $$
     \lim_{x\to+\infty}a\frac{(\ln\xi)^n}{\xi+2}=\begin{cases}0,&n=0,1,\\\displaystyle\lim_{\xi\to+\infty}an\frac{(\ln\xi)^{n-1} }{\xi}=0,&n\ge2,\end{cases}\quad=0,\ n\in\mathbb N.
     $$

3. $\begin{cases}x=2y^2,\\x=1+y^2\end{cases}\Rightarrow(x,y)=(2,\pm1)$。

   $$
   S=\int_{-1}^1(1+y^2-2y^2)\,dy=\int_{-1}^1(1-y^2)\,dy=\left.\left(y-\frac13y^3\right)\right|_{-1}^1=\frac43.
   $$

4.

   - (1) 

   $$
   V_1=\int_a^2\pi y^2\,dx=4\pi\int_a^2x^4\,dx=\left.\frac{4\pi}5x^5\right|_a^2=\frac{4\pi}5(32-a^5),
   $$

     $$
     V_2=\int_0^{2a^2}\pi(a^2-x^2)\,dy=\int_0^{2a^2}\pi\left(a^2-\frac y2\right)dy=\left.\left(\pi a^2y-\frac{\pi y^2}4\right)\right|_0^{2a^2}=2\pi a^4-\pi a^4=\pi a^4.
     $$

   - (2) $V_1+V_2=\dfrac{4\pi}5(32-a^5)+\pi a^4\triangleq f(a)$，

     $$
     f'(a)=-4\pi a^4+4\pi a^3=4\pi a^3(-a+1).
     $$

     令 $f'(a)=0$，得 $a=1$，

     $$
     f(a)_{\max}=f(1)=\frac{4\pi}5\times31+\pi=\frac{129\pi}5.
     $$

5. 对 $t>0$，$t-\sin t=\int_0^t(1-\cos s)\,ds>0$，因为连续的非负被积函数在区间内并非恒零。又由 $\sin''t=-\sin t$ 得

   $$
   \sin x=x-\int_0^x(x-t)\sin t\,dt.
   $$

   将 $\sin t<t$ 代入积分，得 $\sin x>x-x^3/6$，且对每个正 $x$ 都严格。再把刚得的 $\sin t>t-t^3/6$ 代入同一个积分式，得 $\sin x<x-x^3/6+x^5/120$。两次使用的权重 $x-t$ 都在积分内部为正。

6. 令 $F(x)\triangleq\int_a^xf(t)\,dt$。

   $$
   \int_a^bxf(x)\,dx=\int_a^bx\,dF(x)=\left.xF(x)\right|_a^b-\int_a^bF(x)\,dx=b\int_a^bf(t)\,dt-\int_a^bF(x)\,dx.
   $$

   同理 $\displaystyle\int_a^bxg(x)\,dx=b\int_a^bg(t)\,dt-\int_a^bG(x)\,dx$。

   $$
   \therefore\ \int_a^bxf(x)\,dx-\int_a^bxg(x)\,dx=\int_a^b[G(x)-F(x)]\,dx\le0.
   $$

7. $F(x)\triangleq\int_a^xf(x)\,dx\Rightarrow F(a)=F(b)=0$。

   令 $\widetilde F(x)\triangleq\int_a^xF(x)\,dx$，

   $$
   0=\int_a^bxf(x)\,dx=b\int_a^bf(t)\,dt-\int_a^bF(x)\,dx=-\widetilde F(b).
   $$

   $\widetilde F(a)=\widetilde F(b)=0\Rightarrow\exists x_0\in(a,b)$，s.t. $F(x_0)=\widetilde F'(x_0)=0$。
   所以 $\exists x_1\in(a,x_0),\ x_2\in(x_0,b)$，s.t. $f(x_1)=f(x_2)=0$。
