---
title: "2020 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2020 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2020-fall-final) / [答案](/math/mathematical-analysis-b1/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2020-fall-final.pdf) · [🗂️ 原合集（第 31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 30 分，每小题 6 分）计算题

- (1) $\displaystyle\int\frac{\sin^3x}{\cos x}\,\mathrm{d} x$；

  **【解答】** 

  $$
  \begin{aligned}
  \int\frac{\sin^3x}{\cos x}\,\mathrm{d} x&=\int(-1)\cdot\frac{1-\cos^2x}{\cos x}\,\mathrm{d}(\cos x)\qquad\text{（2 分）}\\
  &=\int\left(\cos x-\frac1{\cos x}\right)\,\mathrm{d}(\cos x)\qquad\text{（4 分）}\\
  &=\frac12\cos^2x-\ln|\cos x|+C.\qquad\text{（6 分）}
  \end{aligned}
  $$

  **手写解答（孙旭磊）：**
  $\displaystyle\text{原式}=\int\frac{\sin x(1-\cos^2x)}{\cos x}\,\mathrm{d} x=\int\left(\tan x-\frac12\sin2x\right)\,\mathrm{d} x=-\ln|\cos x|+\frac14\cos2x+C$。
  （与上式相差一个常数。）

- (2) $\displaystyle\int_0^1\ln x\,\mathrm{d} x$；

  **【解答】** 

  $$
  \begin{aligned}
  \int_0^1\ln x\,\mathrm{d} x&=x\cdot\ln x\Big|_{0^+}^1-\int_0^1x\,\mathrm{d}(\ln x)\qquad\text{（2 分）}\\
  &=0-0-\int_0^1x\cdot\frac1x\,\mathrm{d} x\qquad\text{（4 分）}\\
  &=-\int_0^11\,\mathrm{d} x=-1.\qquad\text{（6 分）}
  \end{aligned}
  $$

  **手写解答（孙旭磊）：**$\text{原式}=x(\ln x-1)\Big|_0^1=-1$。

- (3) $\displaystyle\lim_{x\to0}\frac1{x^3}\int_0^{\tan x}\sin t^2\,\mathrm{d} t$；

  **【解答】** 由 L'Hospital 法则、变限积分求导公式得：

  $$
  \begin{aligned}
  \text{题中极限}&=\lim_{x\to0}\frac{\sin(\tan^2x)\cdot\sec^2x}{3x^2}\qquad\text{（2 分）}\\
  &=\frac13\lim_{x\to0}\left(\frac{\sin(\tan^2x)}{\tan^2x}\cdot\frac{\tan x}x\cdot\frac{\tan x}x\right)\qquad\text{（4 分）}\\
  &=\frac13.\qquad\text{（6 分）}
  \end{aligned}
  $$

  **手写解答（孙旭磊）：**$\displaystyle\text{原式}=\lim_{x\to0}\frac{\int_0^xt^2\,\mathrm{d} t}{x^3}=\lim_{x\to0}\frac{x^2}{3x^2}=\frac13$。

- (4) $y'-\dfrac2xy=2x^2$ 的通解；

  **【解答】** 其通解为

  $$
  \begin{aligned}
  y&=e^{\int\frac2x\,\mathrm{d} x}\cdot\left(\int e^{-\int\frac2x\,\mathrm{d} x}\cdot2x^2\,\mathrm{d} x+C\right)\qquad\text{（2 分）}\\
  &=x^2\cdot\left(\int\frac1{x^2}\cdot2x^2\,\mathrm{d} x+C\right)\qquad\text{（4 分）}\\
  &=x^2(C+2x).\qquad\text{（6 分）}
  \end{aligned}
  $$

  **手写解答（孙旭磊）：**$y'-\dfrac2xy=0\Rightarrow\dfrac{\mathrm dy}y=\dfrac{2\,\mathrm{d} x}x\Rightarrow\ln y=2\ln x+C\Rightarrow y=Cx^2$。将 $y=ux^2$ 代入，得 $u'x^2=2x^2\Rightarrow u=2x+C$，$\therefore y=2x^3+Cx^2$。

- (5) 求级数 $\displaystyle\sum_{n=1}^\infty nx^n$ 的收敛点集及其和函数 $S(x)$。

  **【解答】** $L=\lim\limits_{n\to\infty}\sqrt[n]{|a_n|}=\lim\limits_{n\to\infty}\sqrt[n]n=1$，其收敛半径 $R=\dfrac1L=\dfrac11=1$。易见其收敛点集为区间 $(-1,1)$。（2 分）

  当 $|x|<1$ 时，和函数

  $$
  \begin{aligned}
  S(x)&=\sum_{n=1}^\infty nx^n=x\cdot\sum_{n=1}^\infty nx^{n-1}=x\cdot\sum_{n=1}^\infty(x^n)'=x\cdot\left(\sum_{n=1}^\infty x^n\right)'=x\cdot\left(\sum_{n=0}^\infty x^n\right)'\qquad\text{（4 分）}\\
  &=x\left(\frac1{1-x}\right)'=\frac x{(1-x)^2}.\qquad\text{（6 分）}
  \end{aligned}
  $$

  （其它解法，大致平行对应给分；上述分数段仅供参考。）

  **手写解答（孙旭磊）：**$\displaystyle\sum_{n=0}^\infty x^n=\frac1{1-x}$ $(-1<x<1)$，求导，得 $\displaystyle\sum_{n=1}^\infty nx^{n-1}=\frac1{(x-1)^2}$，即 $\displaystyle\sum_{n=1}^\infty nx^n=\frac x{(x-1)^2}$。$x=\pm1$ 时不收敛。$\therefore$ 收敛点集 $(-1,1)$，$S(x)=\dfrac x{(x-1)^2}$。

## 二、（本题 10 分）

求在极坐标平面中 $r\le1+\cos\theta$ $(0\le\theta\le\pi)$ 所表示的平面图形绕极轴旋转一周所产生旋转体的侧面积 $S$。

**【解答】** （以下各题为“解答及参考评分标准”，其它解法，大致平行对应给分。）

**解**  题中旋转体侧面经线为 $r=1+\cos\theta$，$0\le\theta\le\pi$。经线上的弧长微元为

$$
\,\mathrm{d} l=\sqrt{r^2+r'^2}\cdot\,\mathrm{d}\theta=\sqrt{(1+\cos\theta)^2+\sin^2\theta}\cdot\,\mathrm{d}\theta=\sqrt2\cdot\sqrt{1+\cos\theta}\cdot\,\mathrm{d}\theta.\tag*{（2 分）}
$$

故题中旋转体侧面积为

$$
\begin{aligned}
S&=2\pi\int_\alpha^\beta|y|\,\mathrm{d} l=2\pi\int_0^\pi(1+\cos\theta)\cdot\sin\theta\cdot\sqrt2\cdot\sqrt{1+\cos\theta}\cdot\,\mathrm{d}\theta\qquad\text{（4 分）}\\
&=2\pi\sqrt2\int_0^\pi(1+\cos\theta)^{\frac32}\cdot(-1)\,\mathrm{d}(1+\cos\theta)\qquad\text{（6 分）}\\
&\xlongequal{1+\cos\theta=t}2\pi\sqrt2\int_0^2t^{\frac32}\,\mathrm{d} t\qquad\text{（8 分）}\\
&=\frac{32}5\pi.\qquad\text{（10 分）}
\end{aligned}
$$

**手写解答（孙旭磊）：**$r=1+\cos\theta$，

$$
\begin{aligned}
S&=2\pi\int_0^\pi r\sin\theta\sqrt{r^2+r'^2}\,\mathrm{d}\theta=2\pi\int_0^\pi(1+\cos\theta)\sin\theta\sqrt{2+2\cos\theta}\,\mathrm{d}\theta\\
&=2\pi\int_0^\pi2\cos^2\frac\theta2\cdot2\sin\frac\theta2\cos\frac\theta2\cdot2\cos\frac\theta2\,\mathrm{d}\theta
=32\pi\int_\pi^0\cos^4\frac\theta2\,\mathrm{d}\cos\frac\theta2=32\pi\cdot\frac15\cos^5\frac\theta2\Big|_\pi^0=\frac{32}5\pi.
\end{aligned}
$$

## 三、（本题 10 分）

求微分方程 $y''+4y=9x\sin x$ 的通解。

**【解答】** **解**  （题中方程的特征根为 $\pm2i$）题中方程是如后辅助方程（亦称合成方程）$y''+4y=9x\cdot e^{ix}$ 的虚部。（1 分）

变量代换 $y=z\cdot e^{ix}$ 将辅助方程转化为方程

$$
z''+2iz'+3z=9x\quad\cdots\cdots(*).\tag*{（2 分）}
$$

用待定系数法算得方程 $(*)$ 的一个特解 $\tilde z=ax+b=3x-2i$，因而辅助方程有特解

$$
\tilde y_0=\tilde z\cdot e^{ix}=(3x-2i)(\cos x+i\sin x).\tag*{（4 分）}
$$

分离出 $\tilde y_0$ 的虚部，就得到题中方程的一个特解 $\tilde y=3x\sin x-2\cos x$。（6 分）

对应齐次方程的一个基本解组为 $\{\cos2x,\sin2x\}$。（8 分）

综合前述，题中二阶常系数线性方程的通解为

$$
y=C_1\cos2x+C_2\sin2x+3x\sin x-2\cos x.\tag*{（10 分）}
$$

**手写解答（孙旭磊）：**设 $z=y'-2iy$，则 $z'+2iz=9x\sin x$，$(e^{2ix}z)'=9x\sin x\cdot e^{2ix}$。（手稿此路未继续，改用下法。）

题中方程为 $y''+4y=9xe^{ix}$ 的虚部。$y=z\cdot e^{ix}\Rightarrow z''+2iz'+3z=9x$。待定系数法得特解 $\tilde z=3x-2i\Rightarrow\tilde y_0=(3x-2i)e^{ix}$。分离出虚部，得 $\tilde y_0=3x\sin x-2\cos x$。对应齐次方程 $y''+4y=0$ 的基本解组为 $\{\cos2x,\sin2x\}$。$\therefore$ 通解 $y=C_1\cos2x+C_2\sin2x+3x\sin x-2\cos x$。

## 四、（本题 10 分）

求积分 $I=\displaystyle\int_0^\pi\frac{x\sin x}{\sin x+|\cos x|}\,\mathrm{d} x$。

**【解答】** （下述分数段仅供参考；其它解法，大致平行对应给分。）

**解**  利用变量代换 $x=\pi-t$，得到

$$
\begin{aligned}
I&=\int_0^\pi\frac{x\cdot\sin x}{\sin x+|\cos x|}\,\mathrm{d} x=\int_0^\pi\frac{(\pi-t)\cdot\sin(\pi-t)}{\sin(\pi-t)+|\cos(\pi-t)|}\,\mathrm{d} t\\
&=\int_0^\pi\frac{(\pi-x)\sin x}{\sin x+|\cos x|}\,\mathrm{d} x,\qquad\text{（2 分）}
\end{aligned}
$$

因而

$$
\begin{aligned}
I&=\frac12(I+I)=\frac12\int_0^\pi\frac{(x+(\pi-x))\cdot\sin x}{\sin x+|\cos x|}\,\mathrm{d} x=\frac\pi2\cdot\int_0^\pi\frac{\sin x}{\sin x+|\cos x|}\,\mathrm{d} x\qquad\text{（4 分）}\\
&\xlongequal[\text{代换 }x=\pi-t]{\text{对右半段积分行} }\pi\cdot\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\,\mathrm{d} x\qquad\text{（6 分）}\\
&\xlongequal{x=\frac\pi2-t}\pi\cdot\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}\,\mathrm{d} x,\qquad\text{（8 分）}
\end{aligned}
$$

故

$$
I=\frac\pi2\int_0^{\pi/2}\left(\frac{\sin x}{\sin x+\cos x}+\frac{\cos x}{\sin x+\cos x}\right)\,\mathrm{d} x=\frac14\pi^2.\tag*{（10 分）}
$$

**手写解答（孙旭磊）：**

$$
\begin{aligned}
I&=\int_0^{\frac\pi2}\frac{x\sin x}{\sin x+\cos x}\,\mathrm{d} x+\int_{\frac\pi2}^\pi\frac{x\sin x}{\sin x-\cos x}\,\mathrm{d} x
=\int_0^{\frac\pi2}\frac{x\sin x}{\sin x+\cos x}\,\mathrm{d} x+\int_0^{\frac\pi2}\frac{(\pi-x)\sin x}{\sin x+\cos x}\,\mathrm{d} x\\
&=\int_0^{\frac\pi2}\frac{\pi\sin x}{\sin x+\cos x}\,\mathrm{d} x.
\end{aligned}
$$

又

$$
I=\int_0^{\frac\pi2}\frac{\pi\sin(\frac\pi2-x)}{\sin(\frac\pi2-x)+\cos(\frac\pi2-x)}\,\mathrm{d} x=\int_0^{\frac\pi2}\frac{\pi\cos x}{\sin x+\cos x}\,\mathrm{d} x,
$$

$\therefore2I=\displaystyle\int_0^{\frac\pi2}\pi\,\mathrm{d} x=\frac{\pi^2}2\Rightarrow I=\frac{\pi^2}4$。

## 五、（本题 10 分）

将 $f(x)=\dfrac1{x^2+3x+2}$ 在点 $x_0=-4$ 处展开成 Taylor 幂级数，并指出使展开式成立的 $x$ 的变化范围。

**【解答】** **解**  我们有 $\dfrac1{1-t}=\displaystyle\sum_{n=0}^\infty t^n$，$-1<t<1$。（2 分）

$$
\begin{aligned}
f(x)&=\frac1{x+1}-\frac1{x+2}=\frac1{(x+4)-3}-\frac1{(x+4)-2}\\
&=-\frac13\cdot\frac1{1-\frac{x+4}3}+\frac12\cdot\frac1{1-\frac{x+4}2}\qquad\text{（4 分）}\\
&=-\frac13\sum_{n=0}^\infty\left(\frac{x+4}3\right)^n+\frac12\sum_{n=0}^\infty\left(\frac{x+4}2\right)^n,\qquad\text{（6 分）}
\end{aligned}
$$

即得 $f(x)$ 在点 $x_0=-4$ 处的 Taylor 幂级数

$$
f(x)=\frac1{x^2+3x+2}=\sum_{n=0}^\infty\left(\frac1{2^{n+1} }-\frac1{3^{n+1} }\right)\cdot(x+4)^n.\tag*{（8 分）}
$$

使上述展式成立的 $x$ 的变化范围是：开区间 $(-6,-2)$（10 分）

（来自 $\left|\frac{x+4}3\right|<1$ 且 $\left|\frac{x+4}2\right|<1$）。

**手写解答（孙旭磊）：**

$$
\begin{aligned}
f(x)&=\frac1{x+1}-\frac1{x+2}=\frac1{(x+4)-3}-\frac1{(x+4)-2}=\frac13\cdot\frac1{\frac{x+4}3-1}-\frac12\cdot\frac1{\frac{x+4}2-1}\\
&=-\frac13\sum_{n=0}^\infty\left(\frac{x+4}3\right)^n+\frac12\sum_{n=0}^\infty\left(\frac{x+4}2\right)^n
=\sum_{n=0}^\infty\left(\frac1{2^{n+1} }-\frac1{3^{n+1} }\right)(x+4)^n,\quad(-6,-2).
\end{aligned}
$$

## 六、（本题 10 分）

函数项级数 $\displaystyle\sum_{n=1}^\infty\frac x{2^{nx} }$ 在区间 $J=(0,+\infty)$ 中是否逐点收敛？是否一致收敛？要提供相应证明。

**【解答】** **解**  1) 当 $x>0$ 时，$0<q=\dfrac1{2^x}<1$，因而级数

$$
\sum_{n=1}^\infty\frac x{2^{nx} }=\frac x{2^x}\cdot\sum_{n=1}^\infty q^{n-1}
$$

收敛，即题中函数项级数在区间 $I=(0,+\infty)$ 中逐点收敛，其和 $S(x)=\dfrac x{2^x-1}$。（2 分）

2) 如果 $\sum_{n=1}^\infty x\cdot2^{-nx}$ 在区间 $I=(0,+\infty)$ 中一致收敛，我们将推得矛盾。（4 分）

实际上，题中级数在 $x=0$ 处显然是收敛的，若它在 $I$ 中一致收敛，便推知它在区间 $[0,+\infty)$ 中一致收敛，（6 分）

结合通项皆在 $[0,+\infty)$ 中是连续的，进而推知和函数 $S(x)$ 在区间 $[0,+\infty)$ 中连续（显见 $S(0)=0$），（8 分）

这便推得如右矛盾：$\dfrac1{\ln2}=\lim\limits_{x\to0^+}S(x)=S(0)=0$。

综上，$\sum_{n=1}^\infty x\cdot2^{-nx}$ 在区间 $(0,+\infty)$ 中不一致收敛。（10 分）

**六、2) 的注释**  也可去证明余和

$$
r_n(x)=\sum_{k=n+1}^\infty u_k(x)=S(x)-S_n(x)=\frac1{2^{nx} }\cdot\frac x{2^x-1}
$$

在区间 $(0,+\infty)$ 中不一致趋近于零，当 $n\to\infty$ 时；利用 $\lim\limits_{x\to0^+}r_n(x)=\dfrac1{\ln2}$。

**手写解答（孙旭磊）：**逐点收敛显然。不一致收敛：

法 I：（和函数在）$x=0$ 处不连续。

法 II：$f(x)\triangleq\dfrac x{2^{nx} }$，$f'(x)=\dfrac{2^{nx}-x\cdot2^{nx}\cdot n\ln2}{(2^{nx})^2}$，令 $f'(x)=0\Rightarrow x=\dfrac1{n\ln2}$。$\therefore\lim\limits_{n\to\infty}\sup\limits_{x\in J}|u_n|=\lim\limits_{n\to\infty}u_n\left(\dfrac1{n\ln2}\right)=0$。（手稿自注：此法不可行——通项一致趋于零只是级数一致收敛的必要条件。）

## 七、（本题 10 分）

设 $a_n=\displaystyle\int_0^1\frac1{(1+t^3)^{2n} }\,\mathrm{d} t$。讨论级数 $\displaystyle\sum_{n=1}^\infty(-1)^na_n$ 的收敛性；若收敛，是条件收敛还是绝对收敛？提供相应证明。

**【解答】** **解**  1) 显见 $\{a_n\}_{n=1}^\infty$ 是严格单调递减的正数列。（2 分）

任给 $\varepsilon\in(0,1)$，由于 $\lim\limits_{n\to\infty}\left(1+\frac18\varepsilon^3\right)^{-2n}=0$，因而存在正整数 $N_\varepsilon$ 满足：当 $n>N_\varepsilon$ 时，$\left(1+\frac18\varepsilon^3\right)^{-2n}<\frac\varepsilon2$。故当 $n>N_\varepsilon$ 时有

$$
\begin{aligned}
0<a_n&=\int_0^{\frac\varepsilon2}\frac{\,\mathrm{d} t}{(1+t^3)^{2n} }+\int_{\frac\varepsilon2}^1\frac{\,\mathrm{d} t}{(1+t^3)^{2n} }
<\frac\varepsilon2+\left(1-\frac\varepsilon2\right)\left(1+\frac18\varepsilon^3\right)^{-2n}\\
&<\frac\varepsilon2+\left(1+\frac18\varepsilon^3\right)^{-2n}<\frac\varepsilon2+\frac\varepsilon2=\varepsilon,
\end{aligned}
$$

即得 $\lim\limits_{n\to\infty}a_n=0$，$\sum_{n=1}^\infty(-1)^na_n$ 是一个 Leibniz 级数，因而它是收敛的。（4 分）

2)

$$
a_n=\int_0^1(1+t^3)^{-2n}\,\mathrm{d} t>\int_0^1(1+t)^{-2n}\,\mathrm{d} t=\frac1{2n-1}\left(1-\frac1{2^{2n-1} }\right),\tag*{（6 分）}
$$

$b_n\xlongequal{\text{记} }\dfrac1{2n-1}\left(1-\dfrac1{2^{2n-1} }\right)\sim\dfrac1{2n}$ $(n\to\infty)$，故由正项级数比较判别法推知：$\sum_{n=1}^\infty b_n$ 与 $\sum_{n=1}^\infty\frac1{2n}$ 一同发散，进而得知 $\sum_{n=1}^\infty a_n$ 发散。（8 分）

结合 1) 中结论，推知 $\sum_{n=1}^\infty(-1)^na_n$ 是条件收敛的。（10 分）

（上述累进分数段仅供参考；其它解法，大致平行对应给分。）

**手写解答（孙旭磊，未完成）：**单调 $\downarrow\to0\Rightarrow$ 收敛。

$$
\sum_{k=1}^na_k=\sum_{k=1}^n\int_0^1\frac{\,\mathrm{d} t}{(1+t^3)^{2k} }=\int_0^1\sum_{k=1}^n\frac{\,\mathrm{d} t}{(1+t^3)^{2k} }\le\int_0^1\frac1{(1+t^3)^2}\cdot\frac1{1-\frac1{(1+t^3)^2} }\,\mathrm{d} t,
$$

（手稿此后算得 $\int_0^1\frac{\,\mathrm{d} t}{t^3(t^3+1)}$ 并划去，未给出结论。）

## 八、（本题 10 分）

设 $f(x),g(x)$ 在闭区间 $[a,b]$ 上连续且非负，$f(x)$ 不恒为零，$g(x)$ 恒取正值。对自然数 $n$，记 $I_n=\displaystyle\int_a^b(f(x))^ng(x)\,\mathrm{d} x$。试证数列 $\left\{\dfrac{I_{n+1} }{I_n}\right\}$ 是收敛的，且其极限为 $\max\limits_{a\le x\le b}f(x)$。

**【解答】** **证明**  令 $x_0$ 是 $f(x)$ 在 $[a,b]$ 上的一个最大值点，并用 $C,D$ 分别表示 $g(x)$ 在 $[a,b]$ 上的最小值与最大值，则从条件知最大值 $M=f(x_0)>0$，以及 $0<C<D$（原文如此，应为 $0<C\le D$）。

1) 由 Stolz 定理推得：若 $x_n>0$ 且 $\lim\limits_{n\to\infty}x_n=l>0$，则有

$$
\lim_{n\to\infty}\sqrt[n]{x_1\cdot x_2\cdots x_n}=\lim_{n\to\infty}\exp\left(\frac{\ln x_1+\ln x_2+\cdots+\ln x_n}n\right)=e^{\ln l}=l.\tag*{（2 分）}
$$

2) 显见 $I_n>0$。由 Schwarz 不等式推得

$$
\begin{aligned}
I_n&=\int_a^b(f(x))^n\cdot g(x)\,\mathrm{d} x\xlongequal{\text{简记} }\int_a^b(f^n\cdot g)=\int_a^b\left(f^{\frac{n-1}2}\sqrt g\cdot f^{\frac{n+1}2}\sqrt g\right)\\
&\le\left(\int_a^bf^{n-1}g\right)^{\frac12}\cdot\left(\int_a^bf^{n+1}g\right)^{\frac12}=I_{n-1}^{\frac12}\cdot I_{n+1}^{\frac12},
\end{aligned}
$$

即 $I_n^2\le I_{n-1}\cdot I_{n+1}$，或 $\dfrac{I_n}{I_{n-1} }\le\dfrac{I_{n+1} }{I_n}$，自然数 $n\ge2$。故数列 $\left\{\dfrac{I_{n+1} }{I_n}\right\}_{n=1}^\infty$ 是单调递增的。又

$$
I_{n+1}\xlongequal{\text{简记} }\int_a^b(f^{n+1}g)=\int_a^b(f\cdot f^ng)\le\int_a^b(Mf^ng)=MI_n,\tag*{（4 分）}
$$

即 $\dfrac{I_{n+1} }{I_n}\le M$，因而数列 $\left\{\dfrac{I_{n+1} }{I_n}\right\}$ 递增有上界，它是收敛的。利用 1)，我们有

$$
\lim_{n\to\infty}\sqrt[n]{I_n}=\lim_{n\to\infty}\sqrt[n]{I_1\cdot\frac{I_2}{I_1}\cdot\frac{I_3}{I_2}\cdots\frac{I_n}{I_{n-1} } }=\lim_{n\to\infty}\frac{I_{n+1} }{I_n}.\tag*{（6 分）}
$$

3) 用 $M_n$ 表示函数 $f(x)$ 在交区间 $[a,b]\cap\left[x_0-\frac{b-a}n,x_0+\frac{b-a}n\right]\xlongequal{\text{记} }U_n$ 上的最小值，$n\in\mathbb N^+$，则由 $f$ 的连续性知 $\lim\limits_{n\to\infty}M_n=M$。注意到，区间 $U_n$ 的长度总是大于或等于 $\frac{b-a}n$，利用定积分的保序性推得：$I_n=\int_a^b(f(x))^n\cdot g(x)\,\mathrm{d} x$ 满足

$$
M_n\cdot\left(\frac{b-a}n\right)^{\frac1n}\cdot C^{\frac1n}\le\left(\int_{U_n}M_n^n\cdot C\cdot\,\mathrm{d} x\right)^{\frac1n}\le\sqrt[n]{I_n}\le\left(\int_a^bM^n\cdot D\cdot\,\mathrm{d} x\right)^{\frac1n}=M\cdot(b-a)^{\frac1n}\cdot D^{\frac1n},
$$

上式中令 $n\to\infty$，并利用夹逼原理得 $\lim\limits_{n\to\infty}\sqrt[n]{I_n}=M$。（8 分）

综合上述 1)、2)、3) 得到——数列 $\left\{\dfrac{I_{n+1} }{I_n}\right\}$ 递增有上界，它是收敛的，并且

$$
\lim_{n\to\infty}\frac{I_{n+1} }{I_n}=\lim_{n\to\infty}\sqrt[n]{I_n}=\max_{a\le x\le b}f(x).\tag*{（10 分）}
$$

（上述累进分数段仅供参考；其它解法，大致平行对应给分。）
