---
title: "2023 年秋季学期数学分析 B1 第一次单元测试试卷（吴健班）参考解答"
---

# 2023 年秋季学期数学分析 B1 第一次单元测试试卷（吴健班）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2023-fall-test1-wj) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2023-fall-test1-wj-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-test1-wj-answers.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2023-fall-test1-wj-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2023-fall-test1-wj/2023-fall-test1-wj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2023-fall-test1-wj.pdf)

</div>

1. **收敛性：**初值 $x_1=1\in(0,2)$；若 $0<x_n<2$，则 $0<x_{n+1}=\sqrt{2x_n}<2$。故归纳得到全部项有定义且在 $(0,2)$ 内。又
   $x_n^2<2x_n=x_{n+1}^2$，由正性知 $x_n<x_{n+1}$。因此数列递增且上有界，由单调有界定理收敛。

   **求极限：**设极限为 $L$。由 $1\le x_n<2$ 得 $1\le L\le2$。递推式取极限得
   $L=\sqrt{2L}$，所以 $L(L-2)=0$。由 $L\ge1$，得 $\boxed{L=2}$。

2. 令 $u=(\cos x-1)/3$，则 $u\sim-x^2/6$，且 $1+u>0$。于是

   $$
   x\ln(1+u)\sim xu\sim-\frac{x^3}{6}\to0,
   $$

   从而

   $$
   (1+u)^x-1=\mathrm{e}^{x\ln(1+u)}-1\sim-\frac{x^3}{6}.
   $$

   又 $\sin^3x\sim x^3$，故所求双侧极限为 $\boxed{-1/6}$。

3. 对充分接近零的非零 $x$，原式化为

   $$
   \sec x+\frac{1-\cos x}{\sin x}=\sec x+\tan(x/2).
   $$

   两侧趋近均给出 $1$，即 $\lim\limits_{x\to0}f(x)=1$。

4. 令 $G(x)=2x^2f(x)$、$C=a^2f(b)+b^2f(a)$。由 $f(b)\ge f(a)>0$ 和 $b>a>0$，

   $$
   C-G(a)=a^2(f(b)-f(a))+(b^2-a^2)f(a)>0,
   $$

   $$
   G(b)-C=(b^2-a^2)f(b)+b^2(f(b)-f(a))>0.
   $$

   $G$ 连续，故由介值定理存在 $\xi\in(a,b)$，使
   $\boxed{2\xi^2f(\xi)=a^2f(b)+b^2f(a)}$。

5. 设 $A=f(1)$、$B=f'(1)$。可导性给出 $f(1+h)=A+Bh+o(h)$。由于
   $\mathrm{e}^{x^2}-1=x^2+o(x^2)$、$\sin^2x=x^2+o(x^2)$，

   $$
   \frac{f(\mathrm{e}^{x^2})-3f(1+\sin^2x)}{x^2}
   =-\frac{2A}{x^2}-2B+o(1).
   $$

   极限有限迫使 $A=0$；随后极限等于 $-2B=2$，故 $\boxed{f'(1)=-1}$。

6. 对 $g(x)=\ln^2x$ 用中值定理，存在 $c\in(a,b)$，使

   $$
   \ln^2b-\ln^2a=\frac{2\ln c}{c}(b-a).
   $$

   函数 $h(x)=\ln x/x$ 在 $x>\mathrm{e}$ 时有 $h'(x)=(1-\ln x)/x^2<0$。由 $\mathrm{e}<c<\mathrm{e}^2$，
   $2h(c)>2h(\mathrm{e}^2)=4/\mathrm{e}^2$。因 $b-a>0$，得所求严格不等式。
