---
title: "2015 年秋季学期数学分析 B1 第三次测试试卷参考解答"
---

# 2015 年秋季学期数学分析 B1 第三次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-test3) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2015-fall-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test3-answers.pdf) · [⬇️ 下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-test3/2015-fall-test3.tex) · [🗂️ 原合集（第 16-17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1.

   - (1) 令 $t=x-1$，
     $\displaystyle\int(t+1)t^5\,dt=\int(t^6+t^5)\,dt=\frac17t^7+\frac16t^6=\frac17(x-1)^7+\frac16(x-1)^6+C$。

   - (2) 设 $x=\sin^2t$，原式 $\displaystyle=\int\frac{2\sin t\cos t}{\sin t\cos t}\,dt=2t+C=2\arcsin\sqrt x+C$。

   - (3) 原式 $\displaystyle=\int\frac{dx}{2\sin x(1+\cos x)}$

     $$
     \begin{aligned}
     &=\int\frac{\sin x\,dx}{2(1-\cos^2x)(1+\cos x)}=\int-\frac{du}{2(1-u^2)(1+u)}\quad(u=\cos x)\\
     &=\int-\frac18\left(\frac{u+3}{(u+1)^2}-\frac1{u-1}\right)du
     =-\int\frac18\left(\frac1{u+1}+\frac2{(u+1)^2}-\frac1{u-1}\right)du\\
     &=-\frac18\left(\ln(u+1)-\frac2{u+1}-\ln(-u+1)\right)+C\\
     &=-\frac18\left(\ln\frac{\cos x+1}{-\cos x+1}-\frac2{\cos x+1}\right)+C.
     \end{aligned}
     $$

   - (4) 分部积分：

     $$
     \begin{aligned}
     \text{原式}&=\int\ln x\,d(x^2-x)= -\int(x^2-x)\,d\ln x+\ln x\,(x^2-x)\\
     &=-\int(x-1)\,dx+\ln x\,(x^2-x)=-\frac12x^2+x+\ln x\,(x^2-x)+C.
     \end{aligned}
     $$

2.

   - (1) 原式

     $$
     \begin{aligned}
     &=-\int_0^1x^2\,de^{-x}=\left.-x^2e^{-x}\right|_0^1+\int_0^12e^{-x}x\,dx\\
     &=-\frac1e+2\int_0^1-x\,de^{-x}=-\frac1e-\left.2xe^{-x}\right|_0^1+2\int_0^1e^{-x}\,dx\\
     &=-\frac3e+\left.(-2e^{-x})\right|_0^1=2-\frac5e.
     \end{aligned}
     $$

   - (2) 原式

     $$
     \begin{aligned}
     &=\int_0^1\left(\frac{x+2}{x^2+1}-\frac1{x+1}\right)dx
     =\int_0^{\pi/4}(\tan t+2)\,dt-\int_0^1\frac{dx}{x+1}\quad(x=\tan t)\\
     &=\left.[-\ln(\cos t)+2t]\right|_0^{\pi/4}-\left.\ln(x+1)\right|_0^1=-\frac12\ln2+\frac\pi2.
     \end{aligned}
     $$

   - (3) 在 $|x|\le\sqrt2$ 取 $x^2$，在其余部分取 $2$。因此

     $$
     \int_{-3}^2\min\{2,x^2\}\,dx=2(5-2\sqrt2)+\int_{-\sqrt2}^{\sqrt2}x^2\,dx
     =10-\frac{8\sqrt2}{3}.
     $$

   - (4) 由区间对称性，

     $$
     \begin{aligned}
     I&=\int_{-1}^0\frac{x^2}{e^{-x}+1}\,dx+\int_0^1\frac{x^2e^x}{e^x+1}\,dx\\
     &=\int_0^1\frac{x^2}{e^x+1}\,dx+\int_0^1\frac{x^2e^x}{e^x+1}\,dx=\int_0^1x^2\,dx=\left.\frac13x^3\right|_0^1=\frac13.
     \end{aligned}
     $$

3.

   - (1) 原式

     $$
     \begin{aligned}
     &=\lim_{n\to\infty}\left[\prod_{k=1}^n\left(1+\frac kn\right)\right]^{1/n}
     =\exp\left[\lim_{n\to\infty}\frac1n\sum_{k=1}^n\ln\left(1+\frac kn\right)\right]\\
     &=\exp\left[\int_0^1\ln(1+x)\,dx\right]=\exp\left[\left.(1+x)(\ln(1+x)-1)\right|_0^1\right]=e^{2\ln2-1}=\frac4e.
     \end{aligned}
     $$

   - (2) 原式

     $$
     \begin{aligned}
     &=\lim_{x\to0}\frac{x\int_0^xf(t)\,dt-\int_0^xtf(t)\,dt}{x\int_0^xf(t)\,dt}
     =1-\lim_{x\to0}\frac{\int_0^xtf(t)\,dt}{x\int_0^xf(t)\,dt}\\
     &=1-\lim_{x\to0}\frac{xf(x)}{\int_0^xf(t)\,dt+xf(x)}
     =1-\frac1{\displaystyle\lim_{x\to0}\frac{\int_0^xf(t)\,dt}{xf(x)}+1}\\
     &=1-\frac1{\displaystyle\lim_{x\to0}\frac{\int_0^xf(t)\,dt}{x}\frac1{f(x)}+1}
     =1-\frac1{f(0)/f(0)+1}=\frac12.
     \end{aligned}
     $$

4. 设 $g(x)=f(x)+f(-x)$（连续偶函数），则

   $$
   0=\int_{-1}^1f(x)g(x)\,dx=\int_1^{-1}f(-x)g(-x)\,d(-x)=\int_{-1}^1f(-x)g(x)\,dx.
   $$

   $$
   \therefore\int_{-1}^1[f(x)+f(-x)]g(x)\,dx=0\Rightarrow\int_{-1}^1[f(x)+f(-x)]^2\,dx=0.
   $$

   故 $f(x)+f(-x)\equiv0\Rightarrow f(x)$ 奇。

5. 由积分中值定理，$\exists\xi\in[a,b]$，使 $\displaystyle\frac1{b-a}\int_a^bf(x)\,dx=f(\xi)$。对 $\forall x\in[a,b]$，

   $$
   \begin{aligned}
   \mathrm{RHS}&=|f(\xi)|+\int_a^b|f'(x)|\,dx
   \ge|f(\xi)|+\left|\int_\xi^x|f'(t)|\,dt\right|\\
   &\ge\left|f(\xi)+\int_\xi^xf'(t)\,dt\right|
   =|f(\xi)+f(x)-f(\xi)|=|f(x)|.
   \end{aligned}
   $$
