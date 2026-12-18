---
title: "2018 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2018 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2018-fall-midterm) / [答案](/math/mathematical-analysis-b1/2018-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2018-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2018-fall-midterm/2018-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2018-fall-midterm.pdf) · [🗂️ 原合集（第 12-13 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 8 分，每小题 4 分）叙述题

1. 用 $\varepsilon$--$N$ 语言表述“数列 $\{a_n\}$ 不以实数 $a$ 为极限”。

   **【解答】** （原卷参考答案未给出本题，以下为补充解答。）“$\{a_n\}$ 不以实数 $a$ 为极限”是指

   $$
   \boxed{\exists\varepsilon_0>0,\ \forall N\in\mathbb N,\ \exists n>N:\quad |a_n-a|\ge\varepsilon_0}.
   $$

   其中 $\varepsilon_0$ 与 $N$ 无关；这不等于断言数列不收敛于任何实数。

2. 用 $\varepsilon$--$\delta$ 语言表述“函数 $f(x)$ 在区间 $I$ 上一致连续”。

   **【解答】** （原卷参考答案未给出本题，以下为补充解答。）$f$ 在 $I$ 上一致连续，是指

   $$
   \boxed{\forall\varepsilon>0,\ \exists\delta>0,\ \forall x,y\in I:\quad
   |x-y|<\delta\Longrightarrow |f(x)-f(y)|<\varepsilon}.
   $$

   $\delta$ 不能依赖于 $x,y$ 的位置。

## 二、（本题 16 分，每小题 4 分）求下列数列或函数极限

1. $\displaystyle\lim_{n\to\infty}\left(\ln^2(n+1)-\ln^2n\right)$；

   **【解答】** $\displaystyle\lim_{n\to\infty}\left(\ln^2(n+1)-\ln^2n\right)=0$。

   **手写解答（孙旭磊）：**

   $$
   \begin{aligned}
   \text{原式}&=\lim_{n\to\infty}[\ln(n+1)+\ln n][\ln(n+1)-\ln n]
   =\lim_{n\to\infty}\ln[n(n+1)]\cdot\ln\frac{n+1}n\\
   &=\lim_{n\to\infty}[\ln(n+1)+\ln n]\cdot\ln\left(1+\frac1n\right)
   =\lim_{n\to\infty}\frac{\ln(n+1)+\ln n}n\\
   &=\lim_{n\to\infty}[\ln(n+1)-\ln(n-1)]=0.
   \end{aligned}
   $$

   最后一步使用 Stolz 公式。

2. $\displaystyle\lim_{n\to\infty}\sqrt[3]{n^2}\left(\sqrt[3]{n+1}-\sqrt[3]{n}\right)$；

   **【解答】** $\displaystyle\lim_{n\to\infty}\sqrt[3]{n^2}\left(\sqrt[3]{n+1}-\sqrt[3]{n}\right)=\frac13$。

   **手写解答（孙旭磊）：**

   $$
   \text{原式}=\lim_{n\to\infty}n^{\frac23}\cdot n^{\frac13}\left[\left(1+\frac1n\right)^{\frac13}-1\right]
   =\lim_{n\to\infty}n\cdot\frac1{3n}=\frac13.
   $$

3. $\displaystyle\lim_{x\to+\infty}\left(\frac{1+x}{2+x}\right)^x$；

   **【解答】** $\displaystyle\lim_{x\to+\infty}\left(\frac{1+x}{2+x}\right)^x=\frac1e$。

   **手写解答（孙旭磊）：**

   $$
   \text{原式}=\lim_{x\to+\infty}\left(1-\frac1{x+2}\right)^{x+2}\cdot\left(1-\frac1{x+2}\right)^{-2}=\frac1e.
   $$

4. $\displaystyle\lim_{x\to+\infty}x\left(\left(1+\frac1x\right)^x-e\right)$。

   **【解答】** $\displaystyle\lim_{x\to+\infty}x\left(\left(1+\frac1x\right)^x-e\right)=-\frac e2$。（手写解答亦为 $-\dfrac e2$。）

## 三、（本题 16 分，每小题 4 分）计算下面的导数

1. $\displaystyle\left(\ln\tan\frac x2\right)'$；

   **【解答】** $\displaystyle\left(\ln\tan\frac x2\right)'=\frac1{\sin x}$。

   **手写解答（孙旭磊）：**
   $\displaystyle\frac1{\tan\frac x2}\cdot\sec^2\frac x2\cdot\frac12=\frac1{2\sin\frac x2\cos\frac x2}=\frac1{\sin x}$。

2. $\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'$；

   **【解答】** $\displaystyle\left(\arcsin\frac{1-x^2}{1+x^2}\right)'=\frac{-2x}{|x|(1+x^2)}$（$x\ne0$）。

   **说明：**设 $\theta=\arctan|x|\in[0,\pi/2)$，则分式为 $\cos2\theta=\sin(\pi/2-2\theta)$，且 $\pi/2-2\theta$ 在反正弦的主值区间，故原函数为 $\pi/2-2\arctan|x|$。当 $x\ne0$ 时导数为 $-2\operatorname{sgn}(x)/(1+x^2)$；在零点左导数为 $2$、右导数为 $-2$，所以零点不可导。

   **手写解答（孙旭磊）：**

   $$
   \frac1{\sqrt{1-\left(\frac{1-x^2}{1+x^2}\right)^2} }\cdot\left(-\frac2{(1+x^2)^2}\right)\cdot2x=-\frac2{1+x^2}.
   $$

   （此式化简时默认 $x>0$，一般情形应为上面带 $|x|$ 的结果。）

3. $\left(\sqrt{1-x^2}\right)'$；

   **【解答】** $\displaystyle\left(\sqrt{1-x^2}\right)'=\frac{-x}{\sqrt{1-x^2} }$。

   **手写解答（孙旭磊）：**
   $\displaystyle\frac1{2\sqrt{1-x^2} }\cdot(-2x)=-\frac x{\sqrt{1-x^2} }$。

4. $(xe^x)^{(n)}$。

   **【解答】** $(xe^x)^{(n)}=(x+n)e^x$。（手写解答写为 $xe^x+ne^x$，两者相同。）

## 四、（本题 15 分）

设 $a_1=1$，$a_{n+1}=1+\dfrac1{a_n}$，$n=1,2,\cdots$。求证：数列 $\{a_n\}$ 收敛，并求其极限。

**【解答】** **证明**  因为 $a_1=1$，所以由递推式可知 $\{a_n\}$ 为正数列。且

$$
a_{n+1}-a_n=-\frac{a_n-a_{n-1} }{a_na_{n-1} },\quad n>1.
$$

由此可知 $\{a_{2n-1}\}$ 单调递增，$\{a_{2n}\}$ 单调递减，且 $a_{2n-1}<a_{2n}$。故，$\{a_{2n-1}\}$ 与 $\{a_{2n}\}$ 都收敛。设 $a_{2n-1}\to a$，$a_{2n}\to b$。则有

$$
a=1+\frac1b,\qquad b=1+\frac1a.
$$

因而 $a=b=\dfrac{\sqrt5+1}2$。这说明 $\{a_n\}$ 收敛且极限为 $\dfrac{\sqrt5+1}2$。

**手写解答（孙旭磊）：**$a_n\in[1,2]$，

$$
a_{n+1}-a_n=\frac1{a_n}-\frac1{a_{n-1} }=\frac{a_{n-1}-a_n}{a_na_{n-1} },
$$

从而 $\{a_{2k-1}\}$ 单调递增，$\{a_{2k}\}$ 单调递减，以下同上。

## 五、（本题 15 分）

求证：$\sin x>x-\dfrac{x^3}6$，$(x>0)$。

**【解答】** **证明**  设 $f(x)=\sin x-x+\dfrac{x^3}6$。因为

$$
f'(x)=\cos x-1+\frac{x^2}2,\qquad f''(x)=-\sin x+x>0,\ (x>0),
$$

所以 $f'(x)$ 严格递增。由 $f'(0)=0$，得 $f'(x)>0$，$(x>0)$。这说明 $f(x)$ 严格递增。再由 $f(0)=0$，得 $f(x)>0$，$(x>0)$。

## 六、（本题 15 分）

设 $f(x)$ 在区间 $[0,1]$ 上连续且 $0\le f(x)\le1$。若对一切 $x,y\in[0,1]$，$x\ne y$，有

$$
|f(x)-f(y)|<|x-y|.
$$

求证：存在且只存在一个 $x_0\in(0,1]$ 使 $f(x_0)=\dfrac{1-x_0}{x_0}$。

**【解答】** **证明**  设 $g(x)=1-xf(x)-x$。则 $g(x)$ 在 $[0,1]$ 上连续。因为 $g(0)=1>0$，$g(1)=-f(1)\le0$，由介值定理可知存在 $x_0\in(0,1]$ 使得 $g(x_0)=0$，即，$f(x_0)=\dfrac{1-x_0}{x_0}$。若还有不同的 $x_1\in(0,1]$ 满足 $f(x_1)=\dfrac{1-x_1}{x_1}$。则

$$
\left|\frac{1-x_1}{x_1}-\frac{1-x_0}{x_0}\right|<|x_1-x_0|.
$$

这推出 $x_0x_1>1$ 与 $x_0,x_1\in(0,1]$ 矛盾！

**手写解答（孙旭磊）：**设 $g(x)=xf(x)+x-1$，则 $g(0)=-1<0$，$g(1)=f(1)\ge0$，所以 $\exists x_0\in(0,1]$，使 $g(x_0)=0\Rightarrow f(x_0)=\dfrac{1-x_0}{x_0}$。

设 $x_1\ne x_2$ 满足 $f(x_1)=\dfrac{1-x_1}{x_1}$，$f(x_2)=\dfrac{1-x_2}{x_2}$，则

$$
f(x_1)-f(x_2)=\frac{x_2-x_1}{x_1x_2},\qquad
|f(x_1)-f(x_2)|=\frac1{x_1x_2}|x_2-x_1|>|x_2-x_1|,
$$

矛盾。所以 $x_0$ 唯一。

## 七、（本题 15 分）

设非常数的函数 $f(x)$ 在 $(-\infty,+\infty)$ 上有二阶导数，且满足

$$
|f''(x)|\le|f'(x)|.
$$

求证：$f(x)$ 在 $(-\infty,+\infty)$ 上严格单调。

**【解答】** **证明**  情形 1：若 $f'(x)$ 在 $(-\infty,+\infty)$ 上无零点，则根据 Darboux 定理可知 $f'(x)$ 恒为正或恒为负，这说明 $f(x)$ 严格单调。（5 分）

情形 2：若 $f'(x)$ 有零点，可设 $f'(x_0)=0$。记 $g(x)=f(x+x_0)-f(x_0)$。则 $g(0)=g'(0)=0$。$g(x)$ 满足 $|g''(x)|\le|g'(x)|$。令

$$
h_1(x)=\left(e^{-x}g'(x)\right)^2.
$$

则

$$
h_1'(x)=2e^{-2x}\left(g'(x)g''(x)-(g'(x))^2\right)\le0.
$$

这说明 $h_1(x)$ 单调递减。注意到 $h_1(0)=0$，可知 $h_1(x)\le0$，$(x>0)$。但由定义可知 $h_1(x)\ge0$。故，$h_1(x)=0$，$(x\ge0)$。再令

$$
h_2(x)=\left(e^{-x}g'(-x)\right)^2.
$$

类似，可得 $h_2(x)=0$，$(x\ge0)$。因此，$g'(x)=0$，$x\in(-\infty,+\infty)$。这说明 $g(x)$ 为常数，因而 $f(x)$ 为常数。这与条件不符。于是情形 2 不能发生。（10 分）

**手写解答（孙旭磊，反证法）：**若 $f(x)$ 不严格单调，则 $\exists x_0$，s.t. $f'(x_0)=0$。设

$$
M=\max_{x\in[x_0-\frac12,x_0+\frac12]}|f'(x)|=|f'(x_m)|.
$$

若 $M>0$，则 $x_m\ne x_0$，由微分中值定理，

$$
\frac M{\frac12}\le\left|\frac{f'(x_m)-f'(x_0)}{x_m-x_0}\right|=|f''(\xi)|\le|f'(\xi)|\le M\Rightarrow M=0.
$$

$\therefore f'(x)=0$，$\forall x\in[x_0-\frac12,x_0+\frac12]$。一直往外拓，得 $f'(x)=0$，$\forall x\in(-\infty,+\infty)$，与“非常值”矛盾。
