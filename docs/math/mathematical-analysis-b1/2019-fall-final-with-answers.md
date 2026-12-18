---
title: "2019 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2019 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2019-fall-final) / [答案](/math/mathematical-analysis-b1/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2019-fall-final-2.pdf) · [🗂️ 原合集（第 29-30 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

## 一、（本题 30 分，每小题 6 分）计算题（给出必要的计算步骤）

1. $\displaystyle\int\frac1{1-x^4}\,\mathrm{d} x$

   **【解答】** **解**

   $$
   \begin{aligned}
   \int\frac1{1-x^4}\,\mathrm{d} x&=\frac12\int\frac{(1+x^2)+(1-x^2)}{(1+x^2)(1-x^2)}\,\mathrm{d} x
   =\frac12\left(\frac12\int\frac{(1+x)+(1-x)}{(1+x)(1-x)}\,\mathrm{d} x+\int\frac1{1+x^2}\,\mathrm{d} x\right)\\
   &=\frac12\left(\frac12\bigl(-\ln|1-x|+\ln|1+x|\bigr)+\arctan x\right)+C
   =\frac14\ln\left|\frac{1+x}{1-x}\right|+\frac12\arctan x+C.
   \end{aligned}
   $$

   **说明**  不加绝对值扣 1 分，遗漏积分常数 $C$ 扣 1 分。

   **评分稿：**

   $$
   \begin{aligned}
   \int\frac1{1-x^4}\,\mathrm{d} x&=-\frac12\int\left(\frac1{x^2-1}-\frac1{x^2+1}\right)\,\mathrm{d} x
   =-\frac12\int\left[\frac12\left(\frac1{x-1}-\frac1{x+1}\right)-\frac1{x^2+1}\right]\,\mathrm{d} x\\
   &=-\frac14\ln\left|\frac{x-1}{x+1}\right|+\frac12\arctan x+C.
   \end{aligned}
   $$

   不加绝对值扣 1 分，不加 $C$ 扣 1 分。

   **手写解答（孙旭磊）：**

   $$
   \begin{aligned}
   \text{原式}&=\frac12\int\left(-\frac1{x^2-1}+\frac1{x^2+1}\right)\,\mathrm{d} x
   =-\frac14\int\left(\frac1{x-1}-\frac1{x+1}\right)+\frac12\int\frac1{x^2+1}\,\mathrm{d} x\\
   &=-\frac14\bigl[\ln(x-1)-\ln(x+1)\bigr]+\frac12\arctan x+C.
   \end{aligned}
   $$

2. $\displaystyle\int_0^4\frac1{1+\sqrt x}\,\mathrm{d} x$

   **【解答】** **解**  记 $\sqrt x\to t\Rightarrow x=t^2\Rightarrow\,\mathrm{d} x=2t\,\mathrm{d} t$。

   $$
   \int_0^4\frac1{1+\sqrt x}\,\mathrm{d} x=\int_0^2\frac{2t}{1+t}\,\mathrm{d} t=\int_0^2\left(2-\frac2{1+t}\right)\,\mathrm{d} t=4-2\ln|1+t|\Big|_0^2=4-2\ln3.
   $$

   **评分稿：**$\displaystyle\int_0^4\frac1{1+\sqrt x}\,\mathrm{d} x=\int_0^2\frac{2u}{1+u}\,\mathrm{d} u=\int_0^2\left(2-\frac2{1+u}\right)\,\mathrm{d} u=4-2\ln3$。

   **手写解答（孙旭磊）：**$t\triangleq\sqrt x$，$x=t^2$，
   $\displaystyle\text{原式}=\int_0^2\frac{2t}{1+t}\,\mathrm{d} t=\int_0^2\left(2-\frac2{1+t}\right)\,\mathrm{d} t=\bigl[2t-2\ln(1+t)\bigr]\Big|_0^2=4-2\ln3$。

3. $\displaystyle\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x$

   **【解答】** **解**  先证明上述广义积分的收敛性。

   $$
   0\le\int_0^{+\infty}\bigl|e^{-x}\cos x\bigr|\,\mathrm{d} x\le\int_0^{+\infty}e^{-x}\,\mathrm{d} x=-e^{-x}\Big|_0^{+\infty}=1.
   $$

   故积分 $\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x$ 绝对收敛，从而收敛。下面计算 $\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x$。

   $$
   \begin{aligned}
   I_1&=\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x=\int_0^{+\infty}e^{-x}\,\mathrm{d}(\sin x)=e^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}\sin x\,e^{-x}\,\mathrm{d} x\\
   &=\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d} x,\\
   I_2&=\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d} x=-\int_0^{+\infty}e^{-x}\,\mathrm{d}(\cos x)\\
   &=-\left(e^{-x}\cos x\Big|_0^{+\infty}+\int_0^{+\infty}\cos x\,e^{-x}\,\mathrm{d} x\right)=1-\int_0^{+\infty}\cos x\,e^{-x}\,\mathrm{d} x
   \end{aligned}
   $$

   $$
   \Rightarrow\begin{cases}I_1=I_2,\\I_2=1-I_1\end{cases}\Rightarrow I_1=I_2=\frac12.
   $$

   **评分稿：**

   $$
   \begin{aligned}
   I&=\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x=-e^{-x}\cos x\Big|_0^{+\infty}-\int_0^{+\infty}\sin x\,e^{-x}\,\mathrm{d} x\\
   &=1-\left(-e^{-x}\sin x\Big|_0^{+\infty}+\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x\right)=1-I\Rightarrow I=\frac12.
   \end{aligned}
   $$

   **手写解答（孙旭磊）：**

   $$
   \begin{aligned}
   I&=-\int_0^{+\infty}\cos x\,\mathrm{d} e^{-x}=-\cos x\cdot e^{-x}\Big|_0^{+\infty}+\int_0^{+\infty}e^{-x}\,\mathrm{d}\cos x\\
   &=1+\int_0^{+\infty}\sin x\,\mathrm{d} e^{-x}=1+\sin x\cdot e^{-x}\Big|_0^{+\infty}-\int_0^{+\infty}e^{-x}\cos x\,\mathrm{d} x=1-I,
   \end{aligned}
   $$

   $\therefore I=\dfrac12$。

4. $\displaystyle\int|\ln x|\,\mathrm{d} x$

   **【解答】** **解**  $1^\circ$ 当 $0<x\le1$ 时，$\ln x\le0$，$|\ln x|=-\ln x$，

   $$
   \int|\ln x|\,\mathrm{d} x=-\int\ln x\,\mathrm{d} x=-\left(x\ln x-\int\,\mathrm{d} x\right)=-x\ln x+x+C_1.
   $$

   $2^\circ$ 当 $x\ge1$ 时，$\ln x\ge0$，$|\ln x|=\ln x$，

   $$
   \int|\ln x|\,\mathrm{d} x=\int\ln x\,\mathrm{d} x=x\ln x-\int\,\mathrm{d} x=x\ln x-x+C_2.
   $$

   又 $x=1$ 时，$-x\ln x+x+C_1=x\ln x-x+C_2\Rightarrow2+C_1=C_2$。从而

   $$
   \int|\ln x|\,\mathrm{d} x=\begin{cases}-x\ln x+x+C,&0<x\le1,\\x\ln x-x+C+2,&x>1.\end{cases}
   $$

   **说明**  注意函数在 $x=1$ 处的连续性将得出两个积分常数的约束关系（2 分）。

   **评分稿：**$x\ge1$，$\int|\ln x|\,\mathrm{d} x=x\ln x-x+C_1$；$x<1$，$\int|\ln x|\,\mathrm{d} x=-x\ln x+x+C_2$。原函数在 $x=1$ 连续：$-1+C_1=1+C_2\Rightarrow C_2=C_1-2$（2 分）。

   **手写解答（孙旭磊）：**当 $x\ge1$ 时，$\text{原式}=\int\ln x\,\mathrm{d} x=x(\ln x-1)+C_1$；当 $x<1$ 时，$\text{原式}=-\int\ln x\,\mathrm{d} x=-x(\ln x-1)+C_2=-x(\ln x-1)+C_1-2$。

5. 已知 $f(x)=e^{x^p}$，$p$ 是常数，$p>0$，求 $\displaystyle\lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1} } }$。

   **【解答】** **解**  由题意得：

   $$
   \left(\prod_{i=1}^nf(i)\right)^{\frac1{n^{p+1} } }=e^{\sum_{i=1}^n\frac{i^p}{n^{p+1} } }.
   $$

   下面考虑极限 $\displaystyle\lim_{n\to\infty}\sum_{i=1}^n\frac{i^p}{n^{p+1} }$。

   $$
   \sum_{i=1}^n\frac{i^p}{n^{p+1} }=\sum_{i=1}^n\left(\frac in\right)^p\cdot\frac1n\to\int_0^1x^p\,\mathrm{d} x=\frac1{p+1}x^{p+1}\Big|_0^1=\frac1{p+1}\quad(n\to\infty).
   $$

   其中，上式已运用积分 $\int_0^1f(x)\,\mathrm{d} x$ 的 Riemann 和的定义。故原极限

   $$
   \lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1} } }=e^{\frac1{p+1} }.
   $$

   **评分稿：**
   $\displaystyle\lim_{n\to\infty}\bigl[f(1)f(2)\cdots f(n)\bigr]^{\frac1{n^{p+1} } }=\lim_{n\to\infty}e^{\frac{1^p+\cdots+n^p}{n^{p+1} } }=\lim_{n\to\infty}e^{\int_0^1x^p\,\mathrm{d} x}=e^{\frac1{p+1} }$。
   用二项式定理的要注意到 $p$ 不一定是整数。

   **手写解答（孙旭磊）：**

   $$
   \begin{aligned}
   \text{原式}&=\lim_{n\to\infty}e^{(1^p+2^p+\cdots+n^p)\cdot\frac1{n^{p+1} } }=\exp\left(\lim_{n\to\infty}\frac1n\sum_{i=1}^n\left(\frac in\right)^p\right)\\
   &=\exp\left(\int_0^1x^p\,\mathrm{d} x\right)=\exp\left(\frac{x^{p+1} }{p+1}\Big|_0^1\right)=e^{\frac1{p+1} }.
   \end{aligned}
   $$

## 二、（本题 10 分）

已知曲线 $y=y(x)$ 经过原点，且在原点的切线平行直线 $2x-y-5=0$，而 $y(x)$ 满足微分方程 $y''-6y'+9y=e^{3x}$，求曲线 $y=y(x)$。

**【解答】** **解**  由题意得：$y(0)=0$，$y'(0)=2$。

考虑二阶常系数齐次线性方程 $y''-6y'+9y=0$。

$$
\lambda^2-6\lambda+9=0\Rightarrow\lambda_1=\lambda_2=3\Rightarrow y_1=e^{3x},\ y_2=xe^{3x}\Rightarrow y_{\mathrm h}=C_1e^{3x}+C_2xe^{3x}\quad(C_1,C_2\in\mathbb R).
$$

$$
y_1'=3e^{3x},\ y_2'=(3x+1)e^{3x}\Rightarrow W(x)=(3x+1)e^{6x}-3xe^{6x}=e^{6x}
$$

$$
\Rightarrow\begin{cases}C_1(x)=-\displaystyle\int\frac{xe^{3x}\cdot e^{3x} }{e^{6x} }\,\mathrm{d} x=-\frac12x^2+C,\\[2mm]
C_2(x)=\displaystyle\int\frac{e^{3x}\cdot e^{3x} }{e^{6x} }\,\mathrm{d} x=x+C\end{cases}\Rightarrow y_{\mathrm p}=C_1(x)y_1+C_2(x)y_2
$$

$$
\Rightarrow y=y_{\mathrm h}+y_{\mathrm p}=\left(-\frac12x^2+C_1\right)e^{3x}+(x+C_2)xe^{3x}=\left(\frac12x^2+C_2x+C_1\right)e^{3x}.
$$

$$
\begin{cases}y(0)=0\\y'(0)=2\end{cases}\Rightarrow\begin{cases}C_1=0\\mathbb{C}_2=2\end{cases}\Rightarrow y=\left(\frac12x^2+2x\right)e^{3x}.
$$

**评分稿：**$\lambda^2-6\lambda+9=0\Rightarrow\lambda_1=\lambda_2=3$。通解 $y=(C_1+C_2x)e^{3x}$ ——3 分；特解 $y=\frac12x^2e^{3x}$ ——3 分；初值 $y(0)=0$，$y'(0)=2$ ——3 分；$y=\left(2x+\frac12x^2\right)e^{3x}$ ——1 分。

**手写解答（孙旭磊）：**$y'(0)=2$，$y(0)=0$。设 $z=y'-3y$，则 $z(0)=2$，

$$
z'-3z=e^{3x}\quad(*).
$$

$z'-3z=0\Rightarrow z=Ce^{3x}$。将 $z=ue^{3x}$ 代入 $(*)$ 得 $u'e^{3x}=e^{3x}\Rightarrow u=x+C$，$\therefore z=(x+C)e^{3x}$，$z(0)=C=2$。$\therefore y'-3y=(x+2)e^{3x}$，

$$
y=e^{3x}\left(\int(x+2)\,\mathrm{d} x+C\right)=e^{3x}\left(\frac12x^2+2x+C\right),\qquad\therefore y=x\left(\frac12x+2\right)e^{3x}.
$$

## 三、（本题 10 分）

求由方程 $|\ln x|+|\ln y|=1$ 所表示的平面曲线所围成的平面图形的面积。

**【解答】** **解**  此图形由下列四条曲线围成：

$$
\begin{cases}xy=e,&x\ge1,\ y\ge1,\\[1mm]y=\dfrac xe,&x\ge1,\ 0<y<1,\\[1mm]y=ex,&0<x<1,\ y\ge1,\\[1mm]xy=\dfrac1e,&0<x<1,\ 0<y<1.\end{cases}
$$

所围的图形如图所示。

<div class="tikz-fig"><img src="/assets/math/mathematical-analysis-b1/2019-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

所以，面积为

$$
\int_{\frac1e}^1\left(ex-\frac1{ex}\right)\,\mathrm{d} x+\int_1^e\left(\frac ex-\frac xe\right)\,\mathrm{d} x=e-\frac1e.
$$

**评分稿：**$\frac1e\le x,y\le e$（附区域草图：由 $y=ex$、$xy=e$、$y=\frac1ex$、$xy=\frac1e$ 围成）。正确标区域得 6 分，积分正确得 4 分（$e-\frac1e$）。

**手写解答（孙旭磊）：**$x,y>0$。

当 $x,y>1$ 时，$\ln x+\ln y=1\Rightarrow xy=e$，$S_1=\displaystyle\int_1^e\left(\frac ex-1\right)\,\mathrm{d} x=(e\ln x-x)\Big|_1^e=1$；

当 $x>1$，$y<1$ 时，$\ln x-\ln y=1\Rightarrow y=\dfrac xe$，$S_2=\dfrac12\left(1-\dfrac1e\right)(e-1)=\dfrac{(e-1)^2}{2e}$；

当 $x<1$，$y>1$ 时，$S_3=S_2$；

当 $x,y<1$ 时，$-\ln x-\ln y=1\Rightarrow xy=\dfrac1e$，$S_4=\displaystyle\int_{\frac1e}^1\left(1-\frac1{ex}\right)\,\mathrm{d} x=\left(x-\frac1e\ln x\right)\Big|_{\frac1e}^1=1-\frac2e$。

$\therefore S=1+\dfrac{(e-1)^2}e+1-\dfrac2e=e-\dfrac1e$。

## 四、（本题 10 分）

设 $\alpha,\beta$ 为实数。函数 $f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&x\in(0,1],\\0,&x=0.\end{cases}$

问当且仅当 $\alpha,\beta$ 取何值时，$f(x)$ 在区间 $[0,1]$ 上可积（需说明理由）？

（注：此处的可积是指有通常意义的积分，不包含反常积分。）

**【解答】** **解**  (1) 当 $\alpha>0$ 时，

$$
\left|x^\alpha\sin\frac1{x^\beta}\right|\le|x^\alpha|\to0\ (x\to0)\Rightarrow\lim_{x\to0}f(x)=0=f(0)\Rightarrow f\in C[0,1]\Rightarrow f\in R[0,1].
$$

(2) 当 $\alpha=0$ 时，$\left|\sin\dfrac1{x^\beta}\right|\le1\Rightarrow f(x)$ 有界，且至多只有 $x=0$ 一个间断点，故 $f\in R[0,1]$。

(3) 当 $\alpha<0$ 时，

$1^\circ$ $\beta\ge0$，$f(x)$ 在 $x=0$ 附近无界，$f(x)$ 不可积；

$2^\circ$ $\beta<0$，$x^\alpha\sin\dfrac1{x^\beta}\sim x^{\alpha-\beta}$ $(x\to0)$，则当且仅当 $\alpha-\beta\ge0$ 时，$f(x)$ 在 $[0,1]$ 上有界，且至多只有 $x=0$ 一个间断点，故 $f\in R[0,1]$。

综上，当且仅当 $\alpha\ge0$ 或 $\beta\le\alpha<0$ 时，$f(x)$ 在区间 $[0,1]$ 上可积。

**说明**  本题也可以将 $\beta$ 的符号作为依据进行分类讨论，得出 $\beta\ge0,\ \alpha\ge0$ 或 $\beta<0,\ \alpha\ge\beta$ 的条件。

**评分稿（法一）：**$1^\circ$ $\alpha>0$，$\displaystyle\lim_{x\to0}f(x)=0\Rightarrow f(x)$ 连续 $\Rightarrow$ 可积 （3 分）。
$2^\circ$ $\alpha=0$，$f(x)\le1$ 且只有 $0$ 一个间断点 $\Rightarrow$ 可积 （2 分）。
$3^\circ$ $\alpha<0$：$1^\circ$ $\beta>0$，$f(x)$ 在 $0$ 附近无界，不可积；$2^\circ$ $\beta<0$，$x^\alpha\sin\frac1{x^\beta}\sim x^{\alpha-\beta}$ $(x\to0)$，若 $\alpha<\beta$，$f(x)$ 无界，不可积；若 $\alpha\ge\beta$，$f(x)$ 有界且最多一个间断点 $\Rightarrow$ 可积 （5 分；$\alpha=\beta$ 漏掉扣 1 分）。
综上 $\alpha\ge0$ 或 $\beta\le\alpha<0$。

**评分稿（法二）：**$1^\circ$ $\beta\ge0$：1. $\alpha>0$，$f(x)$ 连续 $\Rightarrow$ 可积（3 分）；2. $\alpha=0$，$f(x)$ 有界，最多一个间断 $\Rightarrow$ 可积（2 分）；3. $\alpha<0$，$f(x)$ 无界 $\Rightarrow$ 不可积。
$2^\circ$ $\beta<0$：$x^\alpha\sin\frac1{x^\beta}\sim x^{\alpha-\beta}$ $(x\to0)$。1. $\alpha\ge\beta$，$f(x)$ 有界，最多一个间断 $\Rightarrow$ 可积（5 分；$\alpha=\beta$ 不写扣 1 分）；2. $\alpha<\beta$，$f(x)$ 无界 $\Rightarrow$ 不可积。
综上 $\beta\ge0,\ \alpha\ge0$ 或 $\beta<0,\ \alpha\ge\beta$。

**手写解答（孙旭磊）：**$\alpha>0$ 或（$\beta<0$ 且 $\alpha>\beta$）时：$f(0^+)=0$，连续 $\Rightarrow$ 可积；
$\alpha=0$ 时（或 $\beta<0$ 且 $\alpha=\beta$）：有界 $+$ 至多有限个间断点 $\Rightarrow$ 可积；
否则：无界 $\Rightarrow$ 不可积。

## 五、（本题 12 分，每小题 6 分）

- (1) 设实数 $\alpha>0$，讨论正项级数 $\displaystyle\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)$ 的敛散性。

  **【解答】** **解 (1)**  $1^\circ$ 当 $0<\alpha<1$ 时，

  $$
  \sum_{k=1}^n\frac1{k^\alpha}=\sum_{k=1}^n\int_{k-1}^k\frac1{k^\alpha}\,\mathrm{d} x<\sum_{k=1}^n\int_{k-1}^k\frac1{x^\alpha}\,\mathrm{d} x=\int_0^n\frac1{x^\alpha}\,\mathrm{d} x=\frac1{1-\alpha}x^{1-\alpha}\Big|_0^n=\frac1{1-\alpha}n^{1-\alpha}
  $$

  $$
  \Rightarrow\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)<\frac1{n^2}\cdot\frac1{1-\alpha}n^{1-\alpha}=\frac1{1-\alpha}\cdot\frac1{n^{1+\alpha} }.
  $$

  由于级数 $\sum_{n=1}^\infty\frac1{n^{1+\alpha} }$ $(\alpha>0)$ 收敛，由上式及比较判别法知，正项级数 $\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)$ $(0<\alpha<1)$ 收敛。

  $2^\circ$ 当 $\alpha\ge1$ 时，

  $$
  \frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)\le\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac12} }\right).
  $$

  由 (1) 的结论及比较判别法知，正项级数 $\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)$ $(\alpha\ge1)$ 收敛。

  综上，正项级数 $\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)$ $(\alpha>0)$ 收敛。

  **解 (2)**  一、先证：对 $\forall m\in\mathbb N^*$，$\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m} }\right)$ 收敛。

  由 Hölder 不等式，

  $$
  \begin{gathered}
  \left(\sum_{k=1}^n\frac1{k^{\frac1m} }\right)^m\le\sum_{k=1}^n\frac1k\cdot(\underbrace{1+1+\cdots+1}_n)^{m-1}=\sum_{k=1}^n\frac1k\cdot n^{m-1}\\
  \Rightarrow\sum_{k=1}^n\frac1{k^{\frac1m} }\le\sqrt[m]{\sum_{k=1}^n\frac1k\cdot n^{m-1} }=\left(\sum_{k=1}^n\frac1k\right)^{\frac1m}\cdot n^{\frac{m-1}m}\cdots(*)
  \end{gathered}
  $$

  又

  $$
  \sum_{k=1}^n\frac1k=\sum_{k=1}^n\frac1{\frac kn}\cdot\frac1n\sim\int_{\frac1n}^{\frac{n+1}n}\frac1x\,\mathrm{d} x=\ln x\Big|_{\frac1n}^{\frac{n+1}n}=\ln(n+1)\quad(n\to\infty).
  $$

  从而 $\exists M>0$，使得 $\sum_{k=1}^n\frac1k\le\ln(n+1)+M$ $(n=1,2,\cdots)$，代入 $(*)$ 得：

  $$
  \sum_{k=1}^n\frac1{k^{\frac1m} }\le\bigl(\ln(n+1)+M\bigr)^{\frac1m}\cdot n^{\frac{m-1}m}\Rightarrow\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m} }\right)\le\frac{\bigl(\ln(n+1)+M\bigr)^{\frac1m} }{n^{\frac{m+1}m} }.
  $$

  由于级数 $\sum_{n=1}^\infty\frac{(\ln(n+1)+M)^{\frac1m} }{n^{\frac{m+1}m} }$ 收敛，从而由比较判别法知，正项级数 $\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m} }\right)$ 收敛。

  二、对 $\forall\alpha>0$，$\exists m\in\mathbb N^*$，使得 $\alpha\ge\frac1m>0$，从而

  $$
  \frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)\le\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^{\frac1m} }\right).
  $$

  由上式及比较判别法知，正项级数 $\sum_{n=1}^\infty\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)$ $(\alpha>0)$ 收敛。

  **评分稿：**

  $$
  \sum_{k=1}^n\frac1{k^\alpha}<\int_1^{n+1}\frac1{x^\alpha}\,\mathrm{d} x=\begin{cases}\dfrac1{1-\alpha}\bigl[(n+1)^{1-\alpha}-1\bigr],&\alpha\ne1,\\[2mm]\ln(n+1),&\alpha=1.\end{cases}
  $$

  （原文如此：此处不等号方向有误，应为 $\sum_{k=1}^n\frac1{k^\alpha}<1+\int_1^n\frac{\,\mathrm{d} x}{x^\alpha}$，不影响收敛的结论。）

  $1^\circ$ $\alpha\ne1$ 时，$\displaystyle\forall N,\ \sum_{n=1}^N\frac1{n^2}\left(\sum_{k=1}^n\frac1{k^\alpha}\right)<\sum_{n=1}^\infty\frac1{1-\alpha}\left(\frac1{n^{1+\alpha} }-\frac1{n^2}\right)=\frac1{1-\alpha}\left(\sum_{n=1}^\infty\frac1{n^{1+\alpha} }-\sum_{n=1}^\infty\frac1{n^2}\right)<+\infty\Rightarrow$ 收敛。

  $2^\circ$ $\alpha=1$ 时，$\displaystyle\frac1{n^2}\sum_{k=1}^n\frac1k<\frac1{n^2}\sum_{k=1}^n\frac1{k^{\frac12} }\Rightarrow\forall N,\ \sum_{n=1}^N\frac1{n^2}\sum_{k=1}^n\frac1k<\sum_{n=1}^\infty\frac1{n^2}\sum_{k=1}^n\frac1{k^{\frac12} }<+\infty\Rightarrow$ 收敛。

  综上 $\alpha>0$ 时收敛。

  方法非常多，不一一例举。证出 $\alpha>1$ 时收敛——（2 分），$\alpha=1$ 时收敛——（3 分），$\alpha<1$ 时收敛——（4 分）；本问共 6 分。因为由上面 $2^\circ$ 可知，由 $\alpha<1$ 推出 $\alpha=1$，由 $\alpha=1$ 推出 $\alpha>1$ 非常容易。全部证出得 6 分。

  **手写解答（孙旭磊）：**

  $$
  \frac1{(k-1)^{\alpha-1} }-\frac1{k^{\alpha-1} }=\frac{\alpha-1}{(k-\theta)^\alpha}>\frac{\alpha-1}{k^\alpha}\quad\text{（见第 35 套 T5）},
  $$

  $$
  \therefore\sum_{k=1}^n\frac1{k^\alpha}<\left(1+1-\frac1{n^{\alpha-1} }\right)\cdot\frac1{\alpha-1}=\frac1{\alpha-1}\left(2-\frac1{n^{\alpha-1} }\right)\quad(n\ge2),
  $$

  $$
  \sum_{n=1}^\infty\frac1{n^2}\cdot\frac1{\alpha-1}\left(2-\frac1{n^{\alpha-1} }\right)=\sum_{n=1}^\infty\frac1{\alpha-1}\left(\frac2{n^2}-\frac1{n^{\alpha+1} }\right)\text{ 收敛},\quad\therefore\text{收敛}.
  $$

  （手稿此处只处理了 $\alpha>1$ 的情形。）

  **补充解法（整理者）：**有限和换序得到

  $$
  \sum_{n=1}^N\frac1{n^2}\sum_{k=1}^n\frac1{k^\alpha}=\sum_{k=1}^N\frac1{k^\alpha}\sum_{n=k}^N\frac1{n^2}\le2\sum_{k=1}^N\frac1{k^{1+\alpha} },
  $$

  其中 $\sum_{n=k}^\infty n^{-2}\le k^{-2}+\int_k^\infty t^{-2}\,\mathrm{d} t\le2/k$。因 $\alpha>0$，右端有统一上界，且原级数部分和递增，故对全部题设允许的 $\alpha$ 均收敛。

- (2) 设实数 $A>0$，讨论函数项级数 $\displaystyle\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 在闭区间 $[-A,A]$ 上的一致收敛性。

  **【解答】** **解 (1)**  由于函数 $f_n(x)=\frac xn-\sin\frac xn$ 是奇函数，故只需讨论函数项级数 $\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 在 $[0,A]$ 上的一致收敛性。

  对于某个取定的 $A>0$，取 $N=[A]+1\in\mathbb N^*$，则原函数项级数的一致收敛性与 $\sum_{n=N}^\infty\left(\frac xn-\sin\frac xn\right)$ 相同。

  由于 $n\ge N>A\Rightarrow\frac xn<1\Rightarrow0\le\frac xn-\sin\frac xn<\frac1{3!}\cdot\left(\frac xn\right)^3\le\frac16\cdot\left(\frac An\right)^3$，由级数 $\sum_{n=N}^\infty\frac1{n^3}$ 收敛及 Weierstrass 判别法知，函数项级数 $\sum_{n=N}^\infty\left(\frac xn-\sin\frac xn\right)$ 在 $[0,A]$ 上一致收敛。从而原函数项级数 $\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 在 $[-A,A]$ 上一致收敛。

  **说明**  事实上，若注意到函数 $f(x)=x-\sin x$ 在 $(-\infty,+\infty)$ 上的单调性，立即得出以下证法。

  **解 (2)**  注意到奇函数 $f_n(x)=\frac xn-\sin\frac xn$ 在 $[-A,A]$ 上单调递增，则有

  $$
  \left|\frac xn-\sin\frac xn\right|\le\frac An-\sin\frac An.
  $$

  又 $\frac An-\sin\frac An\sim\frac16\cdot\left(\frac An\right)^3$，从而级数 $\sum_{n=1}^\infty\left(\frac An-\sin\frac An\right)$ 与级数 $\sum_{n=1}^\infty\frac1{n^3}$ 同收敛，由 Weierstrass 判别法知，函数项级数 $\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 在 $[-A,A]$ 上一致收敛。

  **评分稿：**$\frac xn-\sin\frac xn$ 在 $[-A,A]$ 上单调 $\Rightarrow\left|\frac xn-\sin\frac xn\right|<\frac An-\sin\frac An$ （2 分）；
  $\frac An-\sin\frac An\sim\frac1{n^3}$，且 $\sum_{n=1}^\infty\frac1{n^3}$ 收敛 $\Rightarrow\sum_{n=1}^\infty\left(\frac An-\sin\frac An\right)$ 收敛（4 分）；
  $\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 一致收敛。（只证明 $\sum_{n=1}^\infty\left(\frac xn-\sin\frac xn\right)$ 收敛得 2 分。）

  **手写解答（孙旭磊）：**$n\to\infty$ 时，$\frac xn-\sin\frac xn\sim\frac xn-\frac xn+O\left(\left(\frac xn\right)^3\right)=O\left(\left(\frac xn\right)^3\right)$，而 $\sum_{n=1}^\infty\frac{x^3}{n^3}$ 一致收敛，$\therefore$ 一致收敛。

## 六、（本题 8 分）

设 $f(x)$ 是 $(-\infty,+\infty)$ 上的可微函数且有反函数，已知 $F(x)$ 是 $f(x)$ 的一个原函数，求 $\displaystyle\int f^{-1}(x)\,\mathrm{d} x$。

**【解答】** **解**  记 $t=f^{-1}(x)\Rightarrow f(t)=x\Rightarrow f'(t)\,\mathrm{d} t=\,\mathrm{d} x$，代入得：

$$
\int f^{-1}(x)\,\mathrm{d} x=\int t\,\mathrm{d} f(t)=tf(t)-\int f(t)\,\mathrm{d} t=tf(t)-F(t)+C=xf^{-1}(x)-F\bigl(f^{-1}(x)\bigr)+C.
$$

**评分稿（共 8 分）：**令 $y=f^{-1}(x)$，$\int y\,\mathrm{d}(f(y))$  2 分；分部 $=yf(y)-\int f(y)\,\mathrm{d} y$  3 分；$=yf(y)-F(y)+C=xf^{-1}(x)-F(f^{-1}(x))+C$，其中函数式 2 分，常数 $C$ 1 分。

**手写解答（孙旭磊）：**设 $x=f(t)$，$t=f^{-1}(x)$，则

$$
\int f^{-1}(x)\,\mathrm{d} x=\int t\,\mathrm{d} x=tx-\int x\,\mathrm{d} t=tx-\int f(t)\,\mathrm{d} t=tx-F(t)+C=xf^{-1}(x)-F\bigl(f^{-1}(x)\bigr)+C.
$$

## 七、（本题 12 分）

设函数 $f(x)$ 是以 $T$ 为周期的连续函数，$F(x)$ 是 $f(x)$ 的一个原函数。

证明：$F(x)$ 是以 $T$ 为周期的连续函数的充分必要条件是 $\displaystyle\int_0^Tf(x)\,\mathrm{d} x=0$。

**【解答】** **证明**  $F(x)$ 是 $f(x)$ 的一个原函数 $\Rightarrow F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d} t+C$。

$$
F(x)\text{ 以 }T\text{ 为周期}\Longleftrightarrow F(x+T)=F(x)\Longleftrightarrow F(x+T)-F(x)=0\Longleftrightarrow\int_x^{x+T}f(t)\,\mathrm{d} t=0\cdots(*)
$$

由 $f(x)$ 是以 $T$ 为周期的连续函数知，

$$
\int_x^{x+T}f(t)\,\mathrm{d} t=\int_x^Tf(t)\,\mathrm{d} t+\int_T^{x+T}f(t)\,\mathrm{d} t=\int_x^Tf(t)\,\mathrm{d} t+\int_0^xf(u+T)\,\mathrm{d} u=\int_0^Tf(t)\,\mathrm{d} t.
$$

从而，$(*)\Longleftrightarrow\displaystyle\int_0^Tf(x)\,\mathrm{d} x=0$。

**评分稿（共 12 分）：**$F$ 为 $f$ 的原函数 $\Rightarrow F(x)=\int_0^xf(t)\,\mathrm{d} t+C$。

“$\Rightarrow$”：$F$ 以 $T$ 为周期 $\Rightarrow F(T)-F(0)=0\Rightarrow\int_0^Tf(x)\,\mathrm{d} x=0$。

“$\Leftarrow$”：

$$
\begin{aligned}
F(x+T)-F(x)&=\int_x^{x+T}f(t)\,\mathrm{d} t=\int_x^Tf(t)\,\mathrm{d} t+\int_T^{x+T}f(t)\,\mathrm{d} t\\
&\xlongequal{t=T+u}\int_x^Tf(u)\,\mathrm{d} u+\int_{u=0}^{u=x}f(u+T)\,\mathrm{d} u\\
&=\int_x^Tf(u)\,\mathrm{d} u+\int_0^xf(u)\,\mathrm{d} u=\int_0^Tf(u)\,\mathrm{d} u=0.
\end{aligned}
$$

**手写解答（孙旭磊）：**必要性：$\int_0^Tf(x)\,\mathrm{d} x=F(T)-F(0)=0$。

充分性：

$$
\begin{aligned}
0&=\int_0^{x_0}f(x)\,\mathrm{d} x+\int_{x_0}^Tf(x)\,\mathrm{d} x=\int_0^{x_0}f(x+T)\,\mathrm{d} x+\int_{x_0}^Tf(x)\,\mathrm{d} x\\
&=\int_{x_0}^{T+x_0}f(x)\,\mathrm{d} x=F(x_0+T)-F(x_0),\quad\forall x_0,
\end{aligned}
$$

$\therefore$ 以 $T$ 为周期。

## 八、（本题 8 分）

设数列 $\{a_n\}$ 为有界数列，级数 $\displaystyle\sum_{n=1}^\infty a_n$ 发散。证明：幂级数 $\displaystyle\sum_{n=1}^\infty a_nx^n$ 的收敛半径为 $1$。

**【解答】** **证明**  设幂级数 $\sum_{n=1}^\infty a_nx^n$ 的收敛半径为 $R$。

$1^\circ$ 当 $x=1$ 时，$\sum_{n=1}^\infty a_nx^n=\sum_{n=1}^\infty a_n$ 发散，从而当 $|x|>1$ 时，级数 $\sum_{n=1}^\infty a_nx^n$ 发散 $\Rightarrow R\le1\cdots(1)$。

$2^\circ$ 当 $|x|<1$ 时，由数列 $\{a_n\}$ 有界 $\Rightarrow\exists M>0$，$|a_n|\le M$ $(n=1,2,\cdots)$，

$$
\Rightarrow\sum_{n=1}^\infty|a_nx^n|\le M\sum_{n=1}^\infty|x^n|=M\cdot\frac{|x|}{1-|x|}.
$$

从而级数 $\sum_{n=1}^\infty a_nx^n$ 绝对收敛，故收敛 $\Rightarrow R\ge1\cdots(2)$。

由 (1)(2) 知，幂级数 $\sum_{n=1}^\infty a_nx^n$ 的收敛半径 $R=1$。

（原参考答案 $2^\circ$ 写作“当 $x<1$ 时”，应为 $|x|<1$。）

**评分稿（8 分）：**$a_n$ 有界 $\Rightarrow\exists M>0$ s.t. $|a_n|<M$。$|x|<1$ 时，$\sum_{n=1}^\infty|a_nx^n|\le M\sum_{n=1}^\infty|x|^n=M\cdot\frac{|x|}{1-|x|}$ $\Rightarrow\sum_{n=1}^\infty a_nx^n$ 收敛，$|x|<1$ 时  4 分 $\Rightarrow$ 收敛半径 $\ge1$。
$x=1$ 时，$\sum_{n=1}^\infty a_nx^n=\sum_{n=1}^\infty a_n$ 发散 $\Rightarrow$ 收敛半径 $\le1$  4 分。$\Rightarrow$ 收敛半径 $=1$。

**手写解答（孙旭磊）：**$x=1$ 时发散。由 Abel 定理知 $|x|>1$ 时也发散。$|x|<1$ 时：设 $|a_n|\le M$，$\forall n$；对于给定的 $x\in(-1,1)$，$\forall\varepsilon>0$，$\exists N=\left[\log_x\frac{\varepsilon(1-x)}M\right]$，$\forall n>N$，$p>0$，有

$$
\begin{aligned}
\bigl|a_{n+1}x^{n+1}+a_{n+2}x^{n+2}+\cdots+a_{n+p}x^{n+p}\bigr|
&\le\bigl|Mx^{n+1}+Mx^{n+2}+\cdots+Mx^{n+p}\bigr|\\
&=Mx^{n+1}\cdot\frac{1-x^p}{1-x}<\frac{Mx^{n+1} }{1-x}<\varepsilon.
\end{aligned}
$$

由 Cauchy 收敛准则知其收敛。
