---
title: "2017 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2017 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2017-fall-midterm) / [答案](/math/mathematical-analysis-b1/2017-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2017-fall-midterm/2017-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-midterm-2.pdf) · [🗂️ 原合集（第 11-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （10 分）用数列极限的定义证明 $\displaystyle\lim_{n\to\infty}\frac n{3n+2(-1)^n}=\frac13$。

   **【解答】** **参考答案：**对任意正数 $\varepsilon$，取 $N=\left[\dfrac1\varepsilon\right]+2$，则对所有正整数 $n>N$，有

   $$
   \left|\frac n{3n+2(-1)^n}-\frac13\right|=\frac2{3(3n+2(-1)^n)}<\frac1{n-1}<\varepsilon.
   $$

   根据数列极限的定义，有 $\displaystyle\lim_{n\to\infty}\frac n{3n+2(-1)^n}=\frac13$。

   **注意：**如果逻辑错误（如，先写 $N$，再写 $\varepsilon$），计算正确，也只给一半分。

   **解析（吴天）：**$\forall\varepsilon>0$，$\exists N=\left[\dfrac1\varepsilon\right]$，$n>N$ 时，

   $$
   \left|\frac n{3n+2(-1)^n}-\frac13\right|=\left|\frac2{9n+6(-1)^n}\right|\le\frac1n<\varepsilon.
   $$

   **评分细则：**

   1. $\varepsilon$ 和 $N$ 顺序弄反产生逻辑错误，扣 2--5 分。
   2. 提及 $n$ 充分大，之后再取 $N$ 产生的逻辑错误，扣 2 分。
   3. 笔误扣 1 分，放缩错误扣 2 分。

2. （8 分）写出一个在 $(0,1]$ 上连续且有界，但不一致连续的函数，并说明理由。

   **【解答】** **参考答案：**考察定义在 $(0,1]$ 上的函数 $f(x)=\sin\dfrac1x$。显然它是连续的。如果它在 $(0,1]$ 上一致连续，则按照定义，对任意正数 $\varepsilon$，都存在正数 $\delta$，使得只要 $x,y\in(0,1]$，且 $|x-y|<\delta$，就有 $|f(x)-f(y)|<\varepsilon$。但对于 $x_n=\dfrac1{2n\pi}$ 和 $y_n=\dfrac1{2n\pi+\frac\pi2}$，$x_n$ 和 $y_n$ 的距离可以充分小，但

   $$
   \left|\sin\frac1{x_n}-\sin\frac1{y_n}\right|=1
   $$

   不能很小。故 $f(x)=\sin\dfrac1x$ 在 $(0,1]$ 上不一致连续。

   **解析（吴天）：**考察 $f(x)=\sin\dfrac1x$。由于 $f(x)$ 是初等函数，故在 $(0,1]$ 上连续。又 $|f(x)|\le1$，故 $f(x)$ 有界。考察 $x_n=\dfrac1{2n\pi}$，$y_n=\dfrac1{2n\pi+\frac\pi2}$，则 $\lim\limits_{n\to\infty}|x_n-y_n|=0$，且 $|f(x_n)-f(y_n)|\equiv1$。

   **手写解答（孙旭磊）：**$f(x)=\sin\dfrac1x$。取 $\varepsilon=1$，$\forall\delta>0$，$\exists x_1=\dfrac1{2n\pi-\frac\pi2}$，$x_2=\dfrac1{2n\pi+\frac\pi2}$ $\left(n=\left[\max\left\{\dfrac1{2\delta},1\right\}\right]+1\right)$，

   $$
   |x_1-x_2|=\frac\pi{(2n\pi)^2-\frac{\pi^2}4}<\frac\pi{2n\pi}=\frac1{2n}<\delta,
   $$

   而 $|f(x_1)-f(x_2)|=2>\varepsilon\Rightarrow$ 不一致连续。

   **评分细则：**

   1. 选取的 $f(x)$ 不满足题干中三个条件的，本题直接 0 分。
   2. 对于子列选取不恰当者，扣 4--6 分。
   3. 计算了 $|f(x_n)-f(y_n)|=$ 什么，但是算错的，以及不等式放缩出现错误的扣 1--2 分。
   4. 使用定义证明连续性，但是出现错误者，扣 2--3 分。
   5. 通过说明 $f(x)$ 取值范围来证明 $f(x)$ 有界，但是取值范围写错的，扣 2 分。

3. （32 分，每小题 8 分）求下列极限：

   - (1) $\displaystyle\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n$；
   - (2) $\displaystyle\lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}$；
   - (3) $\displaystyle\lim_{x\to1^-}\ln x\cdot\ln(1-x)$；
   - (4) $\displaystyle\lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)$。

   **【解答】**

   - (1) **参考答案：**

     $$
     \lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n=\lim_{n\to\infty}\left(\left(1-\frac1{n+1}\right)^{-(n+1)}\right)^{-\frac n{n+1} }=e^{-1}.
     $$

     **解析（吴天）：**$\displaystyle\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^n=\lim_{n\to\infty}\left(\left(1+\frac1n\right)^n\right)^{-1}=\frac1e$。

     **手写解答（孙旭磊）：**$\displaystyle=\lim_{n\to\infty}\left(1-\frac1{n+1}\right)^{n+1}\cdot\frac1{1-\frac1{n+1} }=\frac1e$。

   - (2) **参考答案：**

     $$
     \begin{aligned}
     &\lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}
     =\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{(\sin x-x\cos x)\cdot x}
     =\frac12\lim_{x\to0}\frac{x^3}{\sin x-x\cos x}\\
     &=\frac12\lim_{x\to0}\frac{3x^2}{x\sin x}=\frac32\lim_{x\to0}\frac x{\sin x}=\frac32.
     \end{aligned}
     $$

     **解析（吴天）：**

     $$
     \lim_{x\to0}\frac{x\left(e^{\frac x2}-1\right)\ln(1+x^2)}{(\sin x-x\cos x)\tan x}
     =\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{\sin x(\tan x-x)}
     =\lim_{x\to0}\frac{\frac12x^3}{x+\frac{x^3}3+o(x^3)-x}=\frac32.
     $$

     **手写解答（孙旭磊）：**

     $$
     =\lim_{x\to0}\frac{x\cdot\frac x2\cdot x^2}{\left[\left(x-\frac{x^3}6\right)-x\left(1-\frac{x^2}2\right)\right]x}=\frac34\text{（原文如此，按此式计算应为 }\tfrac32\text{）}.
     $$

   - (3) **参考答案：**

     $$
     \begin{aligned}
     \lim_{x\to1^-}\ln x\cdot\ln(1-x)&=\lim_{x\to1^-}\ln(1+x-1)\cdot\ln(1-x)\\
     &=\lim_{x\to1^-}(x-1)\cdot\ln(1-x)=0.
     \end{aligned}
     $$

     **解析（吴天）：**

     $$
     \lim_{x\to1^-}\ln x\cdot\ln(1-x)=\lim_{x\to0^+}\ln x\cdot\ln(1-x)=\lim_{x\to0^+}\frac{\ln x}{-\frac1x}=\lim_{x\to0^+}\frac{\frac1x}{\frac1{x^2} }=\lim_{x\to0^+}x=0.
     $$

     **手写解答（孙旭磊）：**

     $$
     =\lim_{x\to1^-}\frac{\ln(1-x)}{\frac1{\ln x} }=\lim_{x\to1^-}\frac{\frac1{x-1} }{-\frac1{\ln^2x}\cdot\frac1x}=\lim_{x\to1^-}\frac{\ln^2x}{1-x}=\lim_{x\to1^-}\frac{2\ln x\cdot\frac1x}{-1}=0.
     $$

   - (4) **参考答案：**

     $$
     \begin{aligned}
     \lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)&=\lim_{y\to0}\left(\frac1y-\frac{\ln(1+y)}{y^2}\right)=\lim_{y\to0}\frac{y-\ln(1+y)}{y^2}\\
     &=\lim_{y\to0}\frac{1-\frac1{1+y} }{2y}=\lim_{y\to0}\frac1{2(1+y)}=\frac12.
     \end{aligned}
     $$

     **解析（吴天）：**$\displaystyle\lim_{x\to\infty}\left(x-x^2\ln\left(1+\frac1x\right)\right)=\lim_{x\to\infty}\left(x-x^2\left(\frac1x-\frac1{2x^2}+o\left(\frac1{x^2}\right)\right)\right)=\frac12$。

     **手写解答（孙旭磊）：**$\displaystyle=\lim_{x\to\infty}\left(x-x^2\left(\frac1x-\frac1{2x^2}\right)\right)=\frac12$。

   **评分细则（各小题）：**

   1. 犯原则性错误，比如泰勒展开式写错，或不是乘积形式的情况将等价无穷小直接替换，进而导致结果错误的，该小题直接 0 分。
   2. 在使用洛必达法则求导出现错误的情况下，结果错误扣 6--8 分，结果正确扣 1--4 分。
   3. 泰勒展开未出现余项，扣 2 分；在非乘积形式下作无穷小替换，未造成结果错误，扣 2--4 分。
   4. 变量代换作错，位于前半部分或产生较大影响的扣 4--6 分，后半部分且未产生较大影响的扣 1--3 分。
   5. 对于所用知识点全部运用正确，但在倒数几步由于简单计算失误导致结果错误的，扣 1--3 分。

4. （12 分）求极限 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}$。

   **【解答】** **参考答案：**因为

   $$
   \frac1{n^2+1}+\frac2{n^2+2}+\cdots+\frac n{n^2+n}\le\sum_{k=1}^n\frac{k}{n^2+1}=\frac{\frac{n(n+1)}2}{n^2+1}\to\frac12\ (n\to\infty),
   $$

   $$
   \frac1{n^2+1}+\frac2{n^2+2}+\cdots+\frac n{n^2+n}\ge\sum_{k=1}^n\frac{k}{n^2+n}=\frac{\frac{n(n+1)}2}{n^2+n}\to\frac12\ (n\to\infty),
   $$

   故所求极限为 $\dfrac12$。

   **解析（吴天）：**

   $$
   \frac12=\sum_{k=1}^n\frac{k}{n^2+n}\le\sum_{k=1}^n\frac{k}{n^2+k}<\sum_{k=1}^n\frac{k}{n^2}=\frac{n+1}{2n}\to\frac12\ (n\to\infty).
   $$

   由夹逼原理：$\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}=\frac12$。

   **手写解答（孙旭磊）：**

   $$
   \sum_{k=1}^n\frac{k}{n^2+k}>\sum_{k=1}^n\frac{k}{n^2+n}=\frac{(1+n)n/2}{n^2+n}\to\frac12,\qquad
   \sum_{k=1}^n\frac{k}{n^2+k}<\sum_{k=1}^n\frac{k}{n^2}=\frac{(1+n)n/2}{n^2}\to\frac12\quad(n\to\infty),
   $$

   $\therefore\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}=\frac12$。

   **评分细则：**

   1. 对于出现 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k}{n^2+k}\le$ 或 $\ge$ 某个式子的，以及夹逼原理表述不准的，扣 4 分。
   2. 结果错误，以及不等式放缩发生严重错误，仅一侧放缩正确得 4 分，两侧均不正确本题直接 0 分。
   3. 不等式放缩发生错误，但主体思路正确的且答案正确扣 2--4 分。
   4. 使用泰勒级数做法但未说明清楚余项的，结果正确扣 1--2 分，结果错误得 1--2 分。

5. （15 分）求常数 $a,b$ 使得 $f(x)=\begin{cases}\dfrac{\sin^2(ax)}{x},&x>0,\\[2mm](2a-1)x+b,&x\le0\end{cases}$ 在定义域内可导。

   **【解答】** **参考答案：**首先需 $f(x)$ 在 $0$ 连续。因为 $\displaystyle\lim_{x\to0^+}\frac{\sin^2(ax)}x=0$，$\displaystyle\lim_{x\to0^-}((2a-1)x+b)=b$，故 $b=0$。其次，需 $f(x)$ 在 $0$ 可导。因为

   $$
   f'_+(0)=\lim_{x\to0^+}\frac{\frac{\sin^2(ax)}x-0}{x-0}=a^2,\qquad
   f'_-(0)=\lim_{x\to0^-}\frac{(2a-1)x-0}{x-0}=2a-1,
   $$

   只有当 $a=1$ 时，有 $f'_+(0)=f'_-(0)=1$。于是 $f(x)$ 可导当且仅当 $a=1,b=0$。

   **注意：**$a$ 求出来给 7 分，$b$ 求出来给 8 分。

   **解析（吴天）：**由 $f(x)$ 在 $0$ 处连续，$f(0^+)=0=f(0^-)=b$，即 $b=0$。又由 $f(x)$ 在 $0$ 处可导，知：

   $$
   f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}x=\lim_{x\to0^+}\frac{\sin^2(ax)}{x^2}=a^2=f'_-(0)=2a-1.
   $$

   进而 $a=1$。综上所述，$a=1$，$b=0$。

   **评分细则：**

   1. $a$ 计算正确给 7 分，$b$ 计算正确给 8 分，以下的评分准则均在此基础上进行调整。
   2. 右导数未按照定义计算，而是使用导数的右极限计算且未证明二者相等的，扣 4 分。
   3. $b=0$ 是通过对 $f'_+(0)$ 存在性得到，并对未证明极限是否存在的项使用极限四则运算的，扣 6--8 分。

6. （15 分）设函数 $y=y(x)$ 在 $\mathbb R$ 上可导且满足方程 $y+2^y-x-\sin x=1$。求 $y'(0)$。

   **【解答】** **参考答案：**记 $a=y(0)$。在方程中令 $x=0$，得 $a+2^a=1$。因为函数 $f(t)=t+2^t$ 的导数 $f'(t)=1+2^t\ln2$ 为正数，说明 $f(t)$ 在 $\mathbb R$ 上严格递增，只有当 $t=0$ 时，有 $f(0)=1$。故 $a=y(0)=0$。

   方程两边关于 $x$ 求导，得

   $$
   y'(x)+2^y\ln2\cdot y'(x)-x-\cos x=0.
   $$

   令 $x=0$，得

   $$
   y'(0)+\ln2\cdot y'(0)-1=0.
   $$

   故 $y'(0)=\dfrac1{1+\ln2}$。

   （原文如此。对 $x$ 求导时 $x$ 的导数应为 $1$，正确的式子为 $y'+2^y\ln2\cdot y'-1-\cos x=0$，从而 $y'(0)=\dfrac2{1+\ln2}$，与下面两种解答一致。）

   **注意：**如果仅将结果用 $y(0)$ 表示，而不把 $y(0)$ 算出来，给 10 分。

   **解析（吴天）：**令 $x=0$，有：$y(0)+2^{y(0)}=1$，由于 $(x+2^x)'=1+2^x\ln2>0$，故其严格递增，从而 $y(0)=0$ 是唯一解。

   在题设两侧对 $x$ 求导，有：$y'+2^y\ln2\cdot y'-1-\cos x=0$。令 $x=0$，有：$y'(0)=\dfrac2{1+\ln2}$。

   **手写解答（孙旭磊）：**$y'+2^y\ln2\cdot y'-1-\cos x=0$；$x=0$ 时 $y+2^y=1\Rightarrow y=0$。代入上式，得 $y'+\ln2\cdot y'-2=0\Rightarrow y'(0)=\dfrac2{\ln2+1}$。

   **评分细则：**

   1. 结果中计算正确但保留 $y(0)$ 者，扣 5 分。
   2. 证明 $y(0)=0$ 时未说明单调性者，扣 3 分。
   3. 求导出现错误，扣 3--5 分；最后一步失误算错，扣 2 分。
   4. 使用导数定义进行计算，并将 $2^y\sim1$ 者，扣 6 分。

7. （8 分）设 $f(x)$ 在区间 $[a,b]$ 上可导。假设存在 $x_0\in(a,b]$ 使得 $f'(x_0)=0$。求证：存在 $\xi\in(a,b)$，使得 $\displaystyle f'(\xi)=\frac{f(\xi)-f(a)}{b-a}$。

   **【解答】** **参考答案：**构造函数 $F(x)=(f(x)-f(a))e^{-\frac x{b-a} }$。则 $F(x)$ 在 $[a,b]$ 可导，

   $$
   F'(x)=e^{-\frac x{b-a} }\left(f'(x)-\frac{f(x)-f(a)}{b-a}\right),
   $$

   且有 $F(a)=0$。

   若存在 $c\in(0,b]$（原文如此，应为 $(a,b]$）使得 $f(c)=f(a)$，则 $F(c)=0$。根据洛尔定理，存在 $\xi\in(a,c)$ 使得 $F'(\xi)=0$。此时结论得证。（4 分）

   若在 $(0,b]$ 上 $f(x)\ne f(a)$，根据介值定理，不妨设恒有 $f(x)>f(a)$。因而 $F(x)$ 在 $(0,b]$ 上恒为正数。由于 $F(a)=0$，根据微分中值定理，存在 $\eta\in(a,b)$ 使得 $F'(\eta)=\dfrac{F(b)-F(a)}{b-a}>0$。又根据条件，$F'(x_0)=-\dfrac{f(x_0)-f(a)}{b-a}<0$（原文如此，漏写正因子 $e^{-\frac{x_0}{b-a} }$，不影响符号），这说明 $F'(x)$ 既可取到正值，也可取到负值。根据 Darboux 定理，存在 $\xi\in(a,b)$ 使得 $F'(\xi)=0$。

   总之，在所给条件下，$F'(x)$ 总有零点，于是结论成立。（8 分）

   **解析（吴天）：**考察 $g(x)=e^{-\frac x{b-a} }(f(x)-f(a))$。只需证 $\exists\xi\in(a,b)$，s.t. $g'(\xi)=0$ 即可。

   若存在 $\eta\in(a,b]$，s.t. $f(\eta)=f(a)$，则由 Rolle 定理，$\exists\xi\in(a,\eta)\subseteq(a,b)$，s.t. $g'(\xi)=0$。

   如果对 $\forall x\in(a,b]$，$f(x)\ne f(a)$，由 $f$ 的连续性，不妨设 $f(x)>f(a)$，从而 $g'(x_0)<0$。

   又由 Lagrange 中值定理，知：$\exists\eta\in(a,b)$，$(b-a)g'(\eta)=g(b)-g(a)$，进而 $g'(\eta)>0$。

   由 Darboux 定理知，导函数具有介值性，从而 $\exists\xi$ 介于 $x_0$ 与 $\eta$ 之间，s.t. $g'(\xi)=0$。

   **手写解答（孙旭磊）：**$g(x)=e^{-\frac x{b-a} }(f(x)-f(a))$，$g(a)=0$，

   $$
   g'(x)=-e^{-\frac x{b-a} }\left(\frac{f(x)-f(a)}{b-a}-f'(x)\right).
   $$

   若 $\exists c\in(a,b]$，$f(c)=f(a)\Rightarrow g(c)=0$，则 $\exists\xi\in(a,c)$，$g'(\xi)=0$，得证。

   否则，不妨设 $\forall x\in(a,b]$，$f(x)>f(a)$，则

   $$
   g'(x_0)=-e^{-\frac{x_0}{b-a} }\left(\frac{f(x_0)-f(a)}{b-a}-0\right)<0.
   $$

   $g(x_0)>0\Rightarrow g'(\eta)=\dfrac{g(x_0)-g(a)}{x_0-a}>0$（$\exists\eta\in(a,x_0)$），
   $\therefore\exists\xi\in(\eta,x_0)$，s.t. $g'(\xi)=0$。

   **评分细则：**

   1. 辅助函数 $g(x)$ 写对的，得 3 分。
   2. 凡是出现 $f'(x)$ 连续者，本题直接 0 分。
   3. 由于本题作为压轴题目，难度偏大，其余情况会有酌情给分。
