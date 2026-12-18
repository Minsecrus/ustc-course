---
title: "2022 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答"
---

# 2022 年秋季学期数学分析 B1 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2022-fall-final) / [答案](/math/mathematical-analysis-b1/2022-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2022-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2022-fall-final-3.pdf)

</div>

## 一、简单计算题（每题 6 分，共 24 分）

- (1) 求 $\displaystyle\lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1} }$，其中 $p>0$ 是常数。

  **【解答】** **参考答案及评分建议**

  $$
  \begin{aligned}
  \text{所求}&=\lim_{n\to\infty}\frac1n\left(\left(\frac1n\right)^p+\cdots+\left(\frac nn\right)^p\right)\qquad\text{（2 分）}\\
  &\xlongequal[\text{定积分定义}]{x^p\text{ 连续从而可积} }\int_0^1x^p\,\mathrm{d} x\qquad\text{（2 分）}\\
  &=\frac1{p+1}.\qquad\text{（2 分）}
  \end{aligned}
  $$

  **考试简答**
  **解**  直接写成积分 $\int_0^1x^p\,\mathrm{d} x$ 的 Riemann 和并计算积分

  $$
  \lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1} }=\lim_{n\to\infty}\sum_{k=1}^n\left(\frac kn\right)^p\frac1n=\int_0^1x^p\,\mathrm{d} x=\frac1{p+1}.
  $$

  **点评**  也可以用 Stolz 定理：

  $$
  \begin{aligned}
  \lim_{n\to\infty}\frac{1^p+2^p+\cdots+n^p}{n^{p+1} }&=\lim_{n\to\infty}\frac{(n+1)^p}{(n+1)^{p+1}-n^{p+1} }\\
  &=\lim_{n\to\infty}\left(1+\frac1n\right)^p\frac1{n\left[\left(1+\frac1n\right)^{p+1}-1\right]}\\
  &=\lim_{n\to\infty}\left(1+\frac1n\right)^p\frac1{(p+1)(1+\xi)^p}=\frac1{p+1}.
  \end{aligned}
  $$

  上式分母对 $(1+x)^{p+1}$ 用中值定理

  $$
  f\left(\frac1n\right)-f(0)=f'(\xi)\frac1n=(p+1)(1+\xi)^p\frac1n,
  $$

  其中 $0\le\xi\le\frac1n$，所以当 $n\to\infty$，$\xi\to0$。

- (2) 求 $\displaystyle\lim_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d} x$。

  **【解答】** **参考答案及评分建议**
  连续函数 $f_n(x)=\sqrt{1+x^n}$ 在区间 $\left[1,\frac1n\right]$（原文如此，应为 $\left[1,1+\frac1n\right]$）上有最大值 $\sqrt{1+(1+1/n)^n}\le\sqrt{1+\mathrm{e} }$，有最小值 $\sqrt2$。（2分）

  于是

  $$
  \int_1^{1+1/n}\sqrt2\,\mathrm{d} x\le\int_1^{1+1/n}f_n(x)\,\mathrm{d} x\le\int_1^{1+1/n}\sqrt{1+\mathrm{e} }\,\mathrm{d} x.
  $$

  由于当 $n\to\infty$ 时，上面左右两式的极限都是 $0$，（2分）

  由两边夹法则可知，中间式的极限也是 $0$。（2分）

  **考试简答**
  **解**  被积函数 $\sqrt{1+x^n}$ 在区间 $\left[1,1+\frac1n\right]$ 上满足

  $$
  \sqrt2=\sqrt{1+1^n}\le\sqrt{1+x^n}\le\sqrt{1+\left(1+\frac1n\right)^n}\le\sqrt{1+\mathrm{e} }
  \ \Longrightarrow\ \frac{\sqrt2}n\le\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d} x\le\frac{\sqrt{1+\mathrm{e} } }n.
  $$

  所以 $\displaystyle\lim_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d} x=0$。

  **点评**  本题的目的是计算极限，不是积分。试图算出积分，或是考虑 $a_n=\lim\limits_{n\to\infty}\int_1^{1+\frac1n}\sqrt{1+x^n}\,\mathrm{d} x$（原文如此）的单调性，都比较困难。最好的办法通过积分进行估计。

- (3) 由曲线 $y=\sin(x)$ $\left(0\le x\le\frac\pi2\right)$ 与 $x$ 轴及直线 $x=\frac\pi2$ 所围成的图形，在绕 $x$ 轴旋转一周后所得的旋转体的体积是多少？

  **【解答】** **参考答案及评分建议**

  $$
  \begin{aligned}
  V&=\int_0^{\pi/2}\pi\sin^2(x)\,\mathrm{d} x\qquad\text{（3 分）}\\
  &=\pi\cdot\frac12\cdot\frac\pi2=\frac{\pi^2}4\qquad\text{（3 分）}
  \end{aligned}
  $$

  **考试简答**
  $\displaystyle V=\int_0^{\frac\pi2}\pi\sin^2x\,\mathrm{d} x=\frac{\pi^2}4$。

- (4) 求 $\displaystyle\int_{-2}^{-\sqrt2}\frac{\,\mathrm{d} x}{x\sqrt{x^2-1} }$。

  **【解答】** **参考答案及评分建议**

  $$
  \begin{aligned}
  \text{所求}&\xlongequal{x=-y}-\int_{\sqrt2}^2\frac{\,\mathrm{d} y}{y\sqrt{y^2-1} }\qquad\text{（2 分）}\\
  &\xlongequal{y=\sec(\theta)}-\int_{\pi/4}^{\pi/3}\frac{\frac{\sin(\theta)}{\cos^2(\theta)} }{\frac1{\cos(\theta)}\cdot\frac{\sin(\theta)}{\cos(\theta)} }\,\mathrm{d}\theta\qquad\text{（2 分）}\\
  &=-\int_{\pi/4}^{\pi/3}1\,\mathrm{d}\theta=-\left(\frac\pi3-\frac\pi4\right)=-\frac\pi{12}.\qquad\text{（2 分）}
  \end{aligned}
  $$

  **考试简答**

  $$
  \begin{aligned}
  \int_{-2}^{-\sqrt2}\frac{\,\mathrm{d} x}{x\sqrt{x^2-1} }&=\int_{-2}^{-\sqrt2}\frac{\,\mathrm{d} x}{x^2\sqrt{1-\frac1{x^2} } }=\int_{-2}^{-\sqrt2}\frac{-1}{\sqrt{1-\frac1{x^2} } }\,\mathrm{d}\left(\frac1x\right)\\
  &=\int_{\frac\pi4}^{\frac\pi3}\frac{\sin\theta}{\sin\theta}\,\mathrm{d}\theta=-\frac\pi{12}.
  \end{aligned}
  $$

  这里作了变换 $\frac1x=-\cos\theta$，并注意上下限的对应。（推导中的正负号与积分上下限原文如此。）

## 二、计算不定积分（每题 9 分，共 18 分）

- (1) 求 $\displaystyle\int\frac{3\cos(x)+4\sin(x)}{2\cos(x)+\sin(x)}\,\mathrm{d} x$。

  **【解答】** **参考答案及评分建议**（每题 9 分，其中积分常数占 1 分）
  若将表达式中的分母记为 $f(x)=2\cos(x)+\sin(x)$，则 $f'(x)=-2\sin(x)+\cos(x)$，从而表达式中的分子为 $3\cos(x)+4\sin(x)=2f(x)-f'(x)$。（4分）

  故

  $$
  \begin{aligned}
  \text{所求}&=\int\frac{2f(x)-f'(x)}{f(x)}\,\mathrm{d} x=2\int1\,\mathrm{d} x-\int\frac{f'(x)}{f(x)}\,\mathrm{d} x\\
  &=2x-\ln|f(x)|+C=2x-\ln|2\cos(x)+\sin(x)|+C.\qquad\text{（5 分）}
  \end{aligned}
  $$

  **考试简答**
  **解**  设 $I=\displaystyle\int\frac{\cos x}{2\cos x+\sin x}\,\mathrm{d} x$，$J=\displaystyle\int\frac{\sin x}{2\cos x+\sin x}\,\mathrm{d} x$，则

  $$
  \begin{gathered}
  2I+J=x+C,\\
  I-2J=\int\frac{\cos x-2\sin x}{2\cos x+\sin x}\,\mathrm{d} x=\int\frac{\mathrm d(2\cos x+\sin x)}{2\cos x+\sin x}=\ln|2\cos x+\sin x|+C,\\
  \Longrightarrow I=\frac{2x}5+\frac15\ln|2\cos x+\sin x|+C,\quad J=\frac x5-\frac15\ln|2\cos x+\sin x|+C\\
  \Longrightarrow\int\frac{3\cos x+4\sin x}{2\cos x+\sin x}\,\mathrm{d} x=3I+4J=2x-\ln|2\cos x+\sin x|+C.
  \end{gathered}
  $$

  （$J$ 中 $\ln$ 项系数原文如此，应为 $-\frac25$。）这里任意常数统一用 $C$ 表示。

  **点评**  该题解法不唯一。也可以按如下解法：设

  $$
  f(x)=2\cos x+\sin x\ \Longrightarrow\ f'(x)=-2\sin x+\cos x,
  $$

  $$
  \Longrightarrow\int\frac{3\cos x+4\sin x}{2\cos x+\sin x}\,\mathrm{d} x=\int\frac{2f(x)-f'(x)}{f(x)}\,\mathrm{d} x=2x-\ln|f(x)|+C
  $$

- (2) 求 $\displaystyle\int\sqrt{a^2+x^2}\,\mathrm{d} x$，其中常数 $a>0$。

  **【解答】** **参考答案及评分建议**
  （解法不唯一，酌情给分）令 $x=a\tan(t)$，则 $\,\mathrm{d} x=a\sec^2(t)\,\mathrm{d} t$，于是所求 $=a^2\int\sec^3(t)\,\mathrm{d} t$。由于

  $$
  \begin{aligned}
  \int\sec^3(t)\,\mathrm{d} t&=\int\sec(t)\,\mathrm{d}\tan(t)=\sec(t)\tan(t)-\int\tan(t)\,\mathrm{d}\sec(t)\\
  &=\sec(t)\tan(t)-\int\tan^2(t)\sec(t)\,\mathrm{d} t\\
  &=\sec(t)\tan(t)-\int(\sec^2(t)-1)\sec(t)\,\mathrm{d} t\\
  &=\sec(t)\tan(t)-\int\sec^3(t)\,\mathrm{d} t+\int\sec(t)\,\mathrm{d} t,
  \end{aligned}
  $$

  而

  $$
  \begin{aligned}
  \int\sec(t)\,\mathrm{d} t&=\int\frac{\cos(t)}{\cos^2(t)}\,\mathrm{d} t\xlongequal{s=\sin(t)}\int\frac{\mathrm ds}{1-s^2}=\frac12\int\left(\frac1{1-s}+\frac1{1+s}\right)\mathrm ds\\
  &=\frac12\ln\left(\frac{1+\sin(t)}{1-\sin(t)}\right)+C=\ln(\tan(t)+\sin(t))+C,
  \end{aligned}
  $$

  （最后一式原文如此，应为 $\ln(\sec(t)+\tan(t))+C$。）于是，

  $$
  \begin{aligned}
  \int\sec^3(t)\,\mathrm{d} t&=\frac12\left(\sec(t)\tan(t)+\int\sec(t)\,\mathrm{d} t\right)\\
  &=\frac12\bigl(\sec(t)\tan(t)+\ln(\sec(t)+\tan(t))\bigr)+C.\qquad\text{（6 分）}
  \end{aligned}
  $$

  代回原式，我们有

  $$
  \int\sqrt{a^2+x^2}\,\mathrm{d} x=\frac x2\sqrt{a^2+x^2}+\frac{a^2}2\ln\bigl(x+\sqrt{a^2+x^2}\bigr)+C.\tag*{（3 分）}
  $$

  该结果也可以写成

  $$
  \int\sqrt{a^2+x^2}\,\mathrm{d} x=\frac x2\sqrt{a^2+x^2}+\frac{a^2}2\operatorname{arcsinh}\left(\frac xa\right)+C.
  $$

  **考试简答**（本题解法不唯一）
  **解**  令 $x=a\sinh t$，$\,\mathrm{d} x=a\cosh t\,\mathrm{d} t$，$t=\sinh^{-1}\dfrac xa=\dfrac1a\bigl(x+\sqrt{a^2+x^2}\bigr)$（原文如此，应为 $\ln\frac{x+\sqrt{a^2+x^2} }a$），则

  $$
  \begin{aligned}
  \int\sqrt{a^2+x^2}\,\mathrm{d} x&=a^2\int\cosh^2t\,\mathrm{d} t=\frac{a^2}2\int(\cosh2t+1)\,\mathrm{d} t\\
  &=\frac{a^2}4\sinh2t+\frac{a^2}2t+C=\frac{a^2}2\sinh t\cosh t+\frac{a^2}2t+C\\
  &=\frac x2\sqrt{a^1+x^2}+\frac{a^2}2\ln\bigl(x+\sqrt{a^2+x^2}\bigr)+C.
  \end{aligned}
  $$

  （末行 $a^1$ 原文如此，应为 $a^2$。）

## 三、（本题 12 分）

证明：$\displaystyle\int_0^{\sqrt{2\pi} }\sin(x^2)\,\mathrm{d} x>0$。

**【解答】** **参考答案及评分建议**

$$
\begin{aligned}
\text{原式}&\xlongequal{x^2=t}\int_0^{2\pi}\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d} t\qquad\text{（4 分）}\\
&=\int_0^\pi\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d} t+\int_\pi^{2\pi}\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d} t\\
&=\int_0^\pi\sin(t)\cdot\frac1{2\sqrt t}\,\mathrm{d} t-\int_0^\pi\sin(t)\cdot\frac1{2\sqrt{\pi+t} }\,\mathrm{d} t\\
&=\int_0^\pi\sin(t)\left(\frac1{2\sqrt t}-\frac1{2\sqrt{\pi+t} }\right)\,\mathrm{d} t.\qquad\text{（4 分）}
\end{aligned}
$$

在 $(0,\pi)$ 上我们有 $\sin(t)>0$ 以及 $\dfrac1{2\sqrt t}-\dfrac1{2\sqrt{\pi+t} }>0$。故原式 $>0$。（4分）

**考试简答**
**证明**  作变换 $u=x^2$，然后将积分区间为 $[0,\pi]$ 和 $[\pi,2\pi]$，对 $[\pi,2\pi]$ 上积分作平移：

$$
\begin{aligned}
\int_0^{\sqrt{2\pi} }\sin x^2\,\mathrm{d} x&=\int_0^{2\pi}\frac{\sin u}{2\sqrt u}\,\mathrm{d} x=\int_0^\pi\frac{\sin u}{2\sqrt u}\,\mathrm{d} x+\int_\pi^{2\pi}\frac{\sin u}{2\sqrt u}\,\mathrm{d} x\\
&=\int_0^\pi\frac{\sin u}{2\sqrt u}\,\mathrm{d} x-\int_0^\pi\frac{\sin u}{2\sqrt{u+\pi} }\,\mathrm{d} x\\
&=\int_0^\pi\sin u\left(\frac1{2\sqrt u}-\frac1{2\sqrt{u+\pi} }\right)\,\mathrm{d} x
\end{aligned}
$$

（式中积分变量 $\mathrm dx$ 原文如此，应为 $\mathrm du$。）在 $(0,\pi)$ 上，$\sin u>0$，$\dfrac1{2\sqrt u}-\dfrac1{2\sqrt{u+\pi} }>0$，所以 $\displaystyle\int_0^{\sqrt{2\pi} }\sin x^2\,\mathrm{d} x>0$。

## 四、（本题 14 分）

设连续函数 $f(x)$ 满足

$$
f(x)=x^2-\int_0^x(x-t)f(t)\,\mathrm{d} t.
$$

求 $f(x)$。

**【解答】** **参考答案及评分建议**
我们可以将 $f(x)$ 重写为

$$
f(x)=x^2-x\int_0^xf(t)\,\mathrm{d} t+\int_0^xtf(t)\,\mathrm{d} t.
$$

由于 $f(x)$ 是连续函数，从而可积，故 $f(0)=0$，（1分）

由微积分基本定理结合上式可知 $f(x)$ 可导，并且求导后我们得到

$$
f'(x)=2x-\int_0^xf(t)\,\mathrm{d} t-xf(x)+xf(x)=2x-\int_0^xf(t)\,\mathrm{d} t.\tag*{（2 分）}
$$

基于相同的原因，我们有 $f'(0)=0$，（1分）

并且可以求导得到

$$
f''(x)=2-f(x).\tag*{（2 分）}
$$

于是我们所求的 $f(x)$ 是微分方程定解问题

$$
\begin{cases}y''+y=2,\\y(0)=0,\\y'(0)=0\end{cases}
$$

的解。（1分）

由于微分方程所对应的特征方程为 $\lambda^2+1=0$ 的解为 $\lambda=\pm\mathrm{i}$。于是微分方程所对应的齐次方程有通解

$$
y=k_1\cos(x)+k_2\sin(x).\tag*{（2 分）}
$$

而微分方程可以写作 $y''+y=2\mathrm{e}^{0\cdot x}$，其中 $0\ne\pm\mathrm{i}$，因此，该非齐次方程有常数解。不难看出 $y_0\equiv2$ 是这样的特解。（2分）

于是微分方程的通解为

$$
y=2+k_1\cos(x)+k_2\sin(x).\tag*{（1 分）}
$$

代回定解问题，不难求出 $k_1=-2$ 和 $k_2=0$。因此，$f(x)=2-2\cos(x)$。（2分）

**考试简答**
**解**  显然 $f(0)=0$。将方程写为

$$
f(x)=x^2-x\int_0^xf(t)\,\mathrm{d} t+\int_0^xtf(t)\,\mathrm{d} t.
$$

上式右边是连续函数变上限积分，因此可导，因此左边 $f(x)$ 也可导。两边对 $x$ 求导

$$
f'(x)=2x-\int_0^xf(t)\,\mathrm{d} t-xf(x)+xf(x)=2x-\int_0^xf(t)\,\mathrm{d} t
$$

因此 $f'(0)=0$，而且导函数 $f'(x)$ 仍是连续函数的变上限积分，因此连续可导，

$$
f''(x)=2-f(x).
$$

因此所求 $f(x)$ 必满足下列常系数非齐次二阶微分方程的定解问题（解唯一），

$$
y''+y=2,\quad y(0)=0,\ y'(0)=0.
$$

第一步求齐次方程 $y''+y=0$ 的通解：由特征方程 $\lambda^2+1=0$ 的根 $\lambda=\pm\mathrm{i}$，得通解

$$
y(x)=c_1\cos x+c_2\sin x,
$$

第二步求非齐次方程 $y''+y=2$ 的特解：显然 $y_0(x)=2$ 就是特解。因此 $y''+y=2$ 的通解为

$$
y(x)=2+c_1\cos x+c_2\sin x,
$$

再由定解条件得 $c_1=-2$，$c_2=0$，最后得所求的解为 $f(x)=2-2\cos x$。

**点评**  把变上限的积分方程化为微分方程。同时微分方程的定解问题是唯一的。因此通过解微分方程的定解问题就得到积分方程的解。

## 五、（本题 12 分）

设函数 $f(x)$ 和 $g(x)$ 在区间 $[a,b]$ 上连续，$g(x)$ 在 $[a,b]$ 上非负。证明：存在 $\xi\in[a,b]$ 使得 $\displaystyle\int_a^bf(x)g(x)\,\mathrm{d} x=f(\xi)\int_a^bg(x)\,\mathrm{d} x$。

**【解答】** **参考答案及评分建议**
由于函数 $f(x)$ 在区间 $[a,b]$ 上连续，从而可以取到最大值和最小值，我们将其分别记作 $M$ 和 $m$。从而，在这个区间上有 $m\le f(x)\le M$。而函数 $g(x)$ 在该区间上非负，于是我们又有

$$
mg(x)\le f(x)g(x)\le Mg(x),
$$

从而得到

$$
m\int_a^bg(x)\,\mathrm{d} x\le\int_a^bf(x)g(x)\,\mathrm{d} x\le M\int_a^bg(x)\,\mathrm{d} x.\tag*{（4 分）}
$$

- (i) 若 $\int_a^bg(x)\,\mathrm{d} x=0$，由于 $g(x)$ 在区间上连续，不难推出 $g(x)\equiv0$（这是作业习题，可以直接引用）。此时，我们可以任取 $\xi\in[a,b]$。（4分）

- (ii) 若否，则 $\int_a^bg(x)\,\mathrm{d} x>0$。此时，我们有

  $$
  m\le\frac{\int_a^bf(x)g(x)\,\mathrm{d} x}{\int_a^bg(x)\,\mathrm{d} x}\le M.
  $$

  由连续函数 $f(x)$ 的介值性可知，存在 $\xi\in[a,b]$ 使得 $f(\xi)=\dfrac{\int_a^bf(x)g(x)\,\mathrm{d} x}{\int_a^bg(x)\,\mathrm{d} x}$。这就是我们需要的 $\xi$。（4分）

**考试简答**
**证明**  由 $f(x)$ 在 $[a,b]$ 上连续，推出有最大值 $M$ 和最小值 $m$：

$$
\begin{gathered}
m\le f(x)\le M\ (x\in[a,b]),\\
\Longrightarrow mg(x)\le f(x)g(x)\le Mg(x),\ (x\in[a,b]).\\
\Longrightarrow m\int_a^bg(x)\,\mathrm{d} x\le\int_a^bf(x)g(x)\,\mathrm{d} x\le M\int_a^bg(x)\,\mathrm{d} x.
\end{gathered}
$$

若 $\displaystyle\int_a^bg(x)\,\mathrm{d} x=0$，$g(x)$ 连续非负，推出 $g(x)\equiv0$，因此结论对任何 $\xi$ 都成立。

若 $\displaystyle\int_a^bg(x)\,\mathrm{d} x>0$，则 $m\le\dfrac{\int_a^bf(x)g(x)\,\mathrm{d} x}{\int_a^bg(x)\,\mathrm{d} x}\le M$ 由介值定理就可证得结论。

## 六、（本题 12 分）

设 $f(x)$ 在 $[a,b]$ 上黎曼可积。证明：$\mathrm{e}^{f(x)}$ 在 $[a,b]$ 上也黎曼可积。

**【解答】** **参考答案及评分建议**
作分割 $T:a=x_0<x_1<x_2<\cdots<x_n=b$。设 $x',x''\in[x_k,x_{k+1}]$，则根据微分中值定理可知，存在 $\xi$ 满足

$$
|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}|=\mathrm{e}^\xi|f(x')-f(x'')|,\tag{1}
$$

其中 $\xi$ 位于 $f(x')$ 与 $f(x'')$ 之间。（2分）

因为可积函数有界，我们可以设 $|f(x)|\le M$。（2分）

于是由式 (1) 可得

$$
|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}|\le\mathrm{e}^M|f(x')-f(x'')|.\tag{2}
$$

以 $\omega_k$ 表示函数在 $[x_k,x_{k+1}]$ 上的振幅。在式 (2) 中让 $x',x''$ 在 $[x_k,x_{k+1}]$ 上变化，两边取上确界，可得

$$
0\le\omega_k(\mathrm{e}^{f(x)})\le\mathrm{e}^M\omega_k(f(x)),\qquad(k=0,1,\ldots,n-1).
$$

从而，

$$
0\le\sum_{k=0}^{n-1}\omega_k(\mathrm{e}^{f(x)})\Delta x_k\le\mathrm{e}^M\sum_{k=0}^{n-1}\omega_k(f(x))\Delta x_k.\tag{3}
$$

（2 分）

令 $\lambda=\max\limits_{0\le k\le n-1}\Delta x_k$。因为 $f(x)$ 在 $[a,b]$ 上可积，所以 $\lim\limits_{\lambda\to0}\sum_{k=0}^{n-1}\omega_k(f(x))\Delta x_k=0$。（2分）

令 $\lambda\to0$，对式 (3) 取极限，我们不难得到 $\lim\limits_{\lambda\to0}\sum_{k=0}^{n-1}\omega_k(\mathrm{e}^{f(x)})\Delta x_k=0$。（2分）

从而 $\mathrm{e}^{f(x)}$ 在 $[a,b]$ 上可积。（2分）

**考试简答**
**证明**  因 $f(x)$ 在 $[a,b]$ 上 Riemann 可积，所以有界：$|f(x)|\le M$ $(x\in[a,b])$。$\forall x',x''\in[a,b]$，由 $\mathrm{e}^u$ 的连续性，存在介于 $f(x')$ 和 $f(x'')$ 中间的值 $\xi$，使得

$$
\left|\mathrm{e}^{f(x')}-\mathrm{e}^{f(x'')}\right|\le\mathrm{e}^\xi|f(x')-f(x'')|\le\mathrm{e}^M|f(x')-f(x'')|.
$$

对任意分割 $T:a=x_0<x_1<\cdots<x_n=b$，$f(x)$ 和 $\mathrm{e}^{f(x)}$ 在 $[x_{k-1},x_k]$ 上振幅满足

$$
\omega_k(\mathrm{e}^f)\le\mathrm{e}^M\omega_k(f),
$$

根据 $f(x)$ 在 $[a,b]$ 上的可积性推出

$$
0\le\lim_{|T|\to0}\sum_{k=1}^n\omega_k(\mathrm{e}^f)\le\lim_{|T|\to0}\sum_{k=1}^n\omega_k(f)=0
$$

所以 $\mathrm{e}^{f(x)}$ 在 $[a,b]$ 上可积。（上式中各和式漏写 $\Delta x_k$ 及因子 $\mathrm{e}^M$，原文如此。）

**点评**  本题用到了函数可积性的等价命题，通过估计 $\mathrm{e}^{f(x)}$ 和 $f(x)$ 在分割区间上的振幅证明了 $\mathrm{e}^{f(x)}$ 的可积性。如果通过 $f(X)$ 的 Riemann 和来计算 $\mathrm{e}^{f(x)}$ 的 Riemann 和是比较困难的。

## 七、（本题 8 分）

设 $f$ 是 $[0,1]$ 上的连续函数。求极限 $\displaystyle\lim_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d} x$。

**【解答】** **参考答案及评分建议**
我们有 $n\int_0^1x^nf(x)\,\mathrm{d} x=n\int_0^1x^nf(1)\,\mathrm{d} x+n\int_0^1x^n(f(x)-f(1))\,\mathrm{d} x$。显然，

$$
\lim_{n\to\infty}n\int_0^1x^nf(1)\,\mathrm{d} x=f(1)\lim_{n\to\infty}n\int_0^1x^n\,\mathrm{d} x=f(1)\lim_{n\to\infty}\frac n{n+1}=f(1).\tag*{（2 分）}
$$

另一方面，由于 $f(x)$ 是该区间上的连续函数，对任意的 $\varepsilon>0$，存在 $\delta>0$，使得当 $1-\delta\le x\le1$ 时，$|f(x)-f(1)|\le\varepsilon$。此时，

$$
\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d} x\right|\le\underbrace{n\int_{1-\delta}^1x^n|f(x)-f(1)|\,\mathrm{d} x}_{(I)}+\underbrace{n\int_0^{1-\delta}x^n|f(x)-f(1)|\,\mathrm{d} x}_{(II)}.
$$

其中，

$$
(I)\le n\int_{1-\delta}^1x^n\varepsilon\,\mathrm{d} x=\varepsilon\cdot n\cdot\frac{1-(1-\delta)^{n+1} }{n+1}\le\varepsilon\cdot\frac n{n+1}\le\varepsilon.\tag*{（2 分）}
$$

另一方面，连续函数 $f(x)$ 在 $[0,1]$ 上有界，从而我们可以设 $|f(x)|\le M$。于是，

$$
(II)\le n\int_0^{1-\delta}x^n\cdot2M\,\mathrm{d} x=2M\cdot\frac{n(1-\delta)^{n+1} }{n+1}\le2M(1-\delta)^{n+1}.
$$

在 $0<\delta<1$ 固定的条件下，令 $n\to\infty$，我们有 $2M(1-\delta)^n\to0$。从而当 $n$ 充分大时，$(II)\le\varepsilon$。（2分）

综上可知，$\lim\limits_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d} x=f(1)$。（2分）

**考试简答**
**解**

$$
n\int_0^1x^nf(x)\,\mathrm{d} x=n\int_0^1x^nf(1)\,\mathrm{d} x+n\int_0^1x^n(f(x)-f(1))\,\mathrm{d} x
$$

其中第一个积分满足

$$
\lim_{n\to\infty}n\int_0^1x^nf(1)\,\mathrm{d} x=f(1)\lim_{n\to\infty}n\int_0^1x^n\,\mathrm{d} x\lim_{n\to\infty}\frac n{n+1}f(1)=f(1)
$$

为了估计第二个积分，由 $f(x)$ 在 $[0,1]$ 上连续得 $f(x)$ 有界：$|f(x)|\le M$ $(x\in[0,1])$，且对任意的 $\varepsilon>0$，存在 $\delta>0$，使得当 $1-\delta<x<1$ 时，$|f(x)-f(1)|<\dfrac\varepsilon2$。因此第二个积分满足

$$
\begin{aligned}
\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d} x\right|&\le\int_0^{1-\delta}x^n|f(x)-f(1)|\,\mathrm{d} x+\int_{1-\delta}^1x^n|f(x)-f(1)|\,\mathrm{d} x\\
&\le2M\int_0^{1-\delta}x^n\,\mathrm{d} x+\frac\varepsilon2\int_{1-\delta}^1x^n\,\mathrm{d} x\\
&=2M(1-\delta)^{n+1}+\frac\varepsilon2\frac n{n+1}\le2M(1-\delta)^{n+1}+\frac\varepsilon2.
\end{aligned}
$$

（以上估计中漏写的因子 $n$ 等处原文如此。）令 $n\to\infty$，$(1-\delta)^{n+1}\to0$，所以存在 $N$，当 $n>N$ 时 $(1-\delta)^{n+1}<\dfrac\varepsilon{4M}$，推出

$$
\left|n\int_0^1x^n(f(x)-f(1))\,\mathrm{d} x\right|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.
$$

最后得 $\displaystyle\lim_{n\to\infty}n\int_0^1x^nf(x)\,\mathrm{d} x=f(1)$。
