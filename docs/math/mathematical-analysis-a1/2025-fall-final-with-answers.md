---
title: "2025 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答"
---

# 2025 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2025-fall-final) / [答案](/math/mathematical-analysis-a1/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2025-fall-final.pdf)

</div>

1. 计算下列各题：

   - (1) 设 $f(x)$ 为 $2n$ 次多项式，求 $\int f(x)\sin x\,\mathrm{d} x$。
   - (2) 计算 $I=\displaystyle\int_0^{\pi/2}\frac{\tan^3x}{1+\tan^3x}\,\mathrm{d} x$。
   - (3) 计算 $J=\displaystyle\int_0^{+\infty}\frac{1+x^2}{1+x^4}\,\mathrm{d} x$。
   - (4) 圆周 $(x-2)^2+y^2=1$ 绕 $y$ 轴旋转一周，求旋转曲面表面积。

   **【解答】** (1) 反复分部积分并用 $f^{(k)}\equiv0$（$k>2n$），得

   $$
   \int f(x)\sin x\,\mathrm{d} x=\sin x\sum_{j=0}^{n-1}(-1)^jf^{(2j+1)}(x)-\cos x\sum_{j=0}^n(-1)^jf^{(2j)}(x)+C.
   $$

   (2) 令 $t=\pi/2-x$，则 $\tan x=\cot t=1/\tan t$，从而

   $$
   I=\int_0^{\pi/2}\frac1{1+\tan^3x}\,\mathrm{d} x,\quad 2I=\int_0^{\pi/2}1\,\mathrm{d} x=\frac\pi2,\quad I=\frac\pi4.
   $$

   (3) 因 $1+x^4=(x^2+\sqrt2x+1)(x^2-\sqrt2x+1)$，且

   $$
   \frac{1+x^2}{1+x^4}=\frac12\left(\frac1{x^2+\sqrt2x+1}+\frac1{x^2-\sqrt2x+1}\right),
   $$

   并配方 $x^2\pm\sqrt2x+1=(x\pm1/\sqrt2)^2+1/2$，故

   $$
   J=\frac{\sqrt2}2\left[\arctan\!\left(\sqrt2\left(x+\frac1{\sqrt2}\right)\right)+\arctan\!\left(\sqrt2\left(x-\frac1{\sqrt2}\right)\right)\right]_0^{+\infty}=\frac\pi{\sqrt2}.
   $$

   (4) 参数化 $x=2+\cos t$，$y=\sin t$（$0\le t\le2\pi$），则 $\,\mathrm{d} s=\sqrt{(-\sin t)^2+(\cos t)^2}\,\mathrm{d} t=\,\mathrm{d} t$，绕 $y$ 轴旋转面积

   $$
   S=\int_0^{2\pi}2\pi x\,\mathrm{d} s=\int_0^{2\pi}2\pi(2+\cos t)\,\mathrm{d} t=8\pi^2.
   $$

2. 已知 $f\in C^\infty(-1,1)$ 且对任意 $x\in(-1,1)$，$|f^{(n)}(x)|\le n!|x|$（$n=0,1,2,\ldots$），证明 $f\equiv0$。

   **【解答】** 由 $n=0$ 得 $f(0)=0$，且对 $n\ge1$ 有 $f^{(n)}(0)=0$。对固定 $x\in(-1,1)$ 作 $0$ 处泰勒展开并用拉格朗日余项：

   $$
   f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+R_n(x)=R_n(x),\qquad R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}x^{n+1},
   $$

   其中 $\xi$ 介于 $0$ 与 $x$ 之间。由条件

   $$
   |R_n(x)|\le\frac{(n+1)!|\xi|}{(n+1)!}|x|^{n+1}\le|x|^{n+2}\xrightarrow{n\to\infty}0,
   $$

   故 $f(x)=0$，任意 $x\in(-1,1)$ 成立。

3. 已知 $f\in C^1[0,2]$，$f(0)=f(2)=1$，且 $|f'(x)|\le1$，证明 $1\le\int_0^2f(x)\,\mathrm{d} x\le3$。

   **【解答】** 由 $|f'|\le1$ 得对任意 $x\in[0,2]$，

   $$
   \begin{gathered}
   f(x)\ge f(0)-\int_0^x|f'|\ge1-x,\\
   f(x)\ge f(2)-\int_x^2|f'|\ge1-(2-x)=x-1.
   \end{gathered}
   $$

   故 $f(x)\ge\max(1-x,x-1)=|x-1|$，从而 $\int_0^2f\ge\int_0^2|x-1|\,\mathrm{d} x=1$。同理

   $$
   f(x)\le1+x,\quad f(x)\le1+(2-x)=3-x\quad\Rightarrow\quad f(x)\le\min(1+x,3-x)=2-|x-1|,
   $$

   故 $\int_0^2f\le\int_0^2(2-|x-1|)\,\mathrm{d} x=3$。

   注（版本差异）：手写回忆版只列 $f(0)=f(2)=1$、$|f'(x)|\le1$，没有 $C^1[0,2]$ 的明确条件。

4. 设 $f$ 在 $[A,B]$ 上可积，$(a,b)\subset(A,B)$，

   $$
   F(h)=\int_a^b(f(x+h)-f(x))\,\mathrm{d} x.
   $$

   （1）求 $\lim\limits_{h\to0}F(h)$；（2）若 $f$ 在 $[A,B]$ 上连续，求 $F'(0)$。

   **【解答】** 以下先设 $A<a<b<B$；各端点相等时的结论见下方注。

   （1）变元代换得

   $$
   F(h)=\int_b^{b+h}f(t)\,\mathrm{d} t-\int_a^{a+h}f(t)\,\mathrm{d} t.
   $$

   因 $f$ 在闭区间上可积从而有界：$|f|\le M$，故 $|F(h)|\le2M|h|\to0$，即 $\lim_{h\to0}F(h)=0$。

   （2）由上式

   $$
   \frac{F(h)}h=\frac1h\int_b^{b+h}f(t)\,\mathrm{d} t-\frac1h\int_a^{a+h}f(t)\,\mathrm{d} t.
   $$

   由积分第一中值定理，存在 $\xi_h\in[\min(b,b+h),\max(b,b+h)]$、$\eta_h\in[\min(a,a+h),\max(a,a+h)]$ 使右端等于 $f(\xi_h)-f(\eta_h)$；令 $h\to0$ 并用连续性得 $F'(0)=f(b)-f(a)$。

   注（版本差异）：手写回忆版写 $(a,b)\subset[A,B]$；排版版写 $(a,b)\subset(A,B)$。两版均未直接写 $A<a<b<B$。两版中的 $F$ 自然定义在 $A-a\le h\le B-b$。只要非零可用的 $h$ 趋于零，换元得到

   $$
   F(h)=\int_b^{b+h}f(t)\,\mathrm dt-\int_a^{a+h}f(t)\,\mathrm dt ,
   $$

   故 $|F(h)|\le2\sup|f|\,|h|\to0$。若 $f$ 连续，两段积分除以 $h$ 分别趋于 $f(b)$ 和 $f(a)$。$A<a<b<B$ 时为通常双侧极限及导数；只有 $a=A$ 时取右侧，只有 $b=B$ 时取左侧；两端同时重合时，零是孤立定义点，题问极限及导数无定义。

5. 设 $f$ 为非常值连续周期函数（周期 $T>0$），$F'=f$，令 $c=\dfrac1T\int_0^Tf(t)\,\mathrm{d} t$，证明 $F(x)-cx$ 以 $T$ 为周期。

   **【解答】** 记 $g(x)=F(x)-cx$，则

   $$
   \begin{aligned}
   g(x+T)-g(x)&=F(x+T)-F(x)-cT\\
   &=\int_x^{x+T}f(t)\,\mathrm{d} t-\int_0^Tf(t)\,\mathrm{d} t=0,
   \end{aligned}
   $$

   其中用到 $f$ 的周期性使 $\int_x^{x+T}f=\int_0^Tf$。

   注（版本差异）：手写回忆版只说“$f(x)$ 以 $T$ 为周期，有原函数 $F(x)$”，证明存在以 $T$ 为周期的 $g(x)$，使

   $$
   F(x)=\left(\frac1T\int_0^Tf(x)\,\mathrm{d} x\right)x+g(x).
   $$

   手写版未注明 $f$ 连续、非常值或 $T>0$，积分内外同用 $x$。对手写版，只要求 $F'=f$ 且 $f$ 以 $T>0$ 为周期。由 $(F(x+T)-F(x))'=0$，增量恒为 $F(T)-F(0)$，故令 $c=(F(T)-F(0))/T$ 便有 $F(x)-cx$ 为周期函数。如果 $f$ 在一周期黎曼可积，Newton--Leibniz 公式给出原写的积分系数。仅有原函数不保证可积，例如在零点附近令 $F(x)=x^2\sin(x^{-2})$ 且 $F(0)=0$，乘上在零点为一、支撑于一个周期内部的光滑截断，再作周期延拓，所得导数周期而无界。

6. 设 $f:\mathbb R\to\mathbb R$ 且当 $x>0$ 时 $f(x)\ge\dfrac1x$，证明 $f$ 在 $\mathbb R$ 上无原函数。

   **【解答】** 反证。若存在 $F$ 使 $F'=f$ 于 $\mathbb R$，令 $G(x)=F(x)-\ln x$（$x>0$），则 $G$ 在 $(0,+\infty)$ 上可导，且

   $$
   G'(x)=F'(x)-\frac1x=f(x)-\frac1x\ge0\quad(x>0),
   $$

   故 $G$ 在 $(0,+\infty)$ 上单调不减。于是对 $0<a\le1$ 有 $G(a)\le G(1)$，即

   $$
   F(a)-\ln a\le F(1)-\ln1=F(1),
   $$

   从而 $F(a)\le F(1)+\ln a\xrightarrow{a\to0^+}-\infty$。
   故 $F$ 在 $0$ 的右邻域内无下界，与 $F$ 在 $0$ 处连续（更不用说可导）矛盾。故 $f$ 在 $\mathbb R$ 上无原函数。

   注（版本差异）：手写回忆版明确写 $f\in C(-\infty,+\infty)$，同时 $x>0$ 时 $f(x)\ge1/x$，要求证无原函数；所附解答题干删除了连续条件，只写 $f:\mathbb R\to\mathbb R$。这是实质条件差异。对排版版，上述解答证明不存在全轴原函数；手写版还要求 $f$ 在全实轴连续，与 $f(x)\ge1/x$（$x>0$）在零点附近矛盾，没有满足全部前提的函数。

7. 设 $a>0$，$f:\mathbb R\to\mathbb R$ 连续且在 $\mathbb R$ 上有下界，且存在 $C$ 使

   $$
   f(x)+a\int_{x-1}^xf(t)\,\mathrm{d} t=C\qquad(\forall x\in\mathbb R),
   $$

   证明 $f$ 为常值。

   **【解答】** 令 $m=\inf_{\mathbb R}f\in\mathbb R$，$g(x)=f(x)-m\ge0$ 且 $\inf_{\mathbb R}g=0$。代入得

   $$
   g(x)+a\int_{x-1}^xg(t)\,\mathrm{d} t=C-m(1+a)=:A\quad(\forall x),\quad\Rightarrow A\ge0.\tag{*}
   $$

   设 $I(x)=\int_{x-1}^xg(t)\,\mathrm{d} t$，则 $I'(x)=g(x)-g(x-1)$，由（*）有 $g=A-aI\in C^1$，对（*）求导得

   $$
   g'(x)+a(g(x)-g(x-1))=0.
   $$

   令 $h(x)=e^{ax}g(x)$，则

   $$
   h'(x)=e^{ax}(ag(x)+g'(x))=ae^{ax}g(x-1)\ge0,
   $$

   故 $h$ 单调不减，从而对 $t\in[x-1,x]$ 有 $e^{at}g(t)\le e^{ax}g(x)$。于是由（*）估计

   $$
   \begin{aligned}
   A&=g(x)+a\int_{x-1}^xe^{at}g(t)e^{-at}\,\mathrm{d} t\\
   &\le g(x)+ae^{ax}g(x)\int_{x-1}^xe^{-at}\,\mathrm{d} t=e^ag(x),
   \end{aligned}
   $$

   即 $g(x)\ge Ae^{-a}$。取下确界并用 $\inf_{\mathbb R}g=0$ 得 $0\ge Ae^{-a}$，故 $A\le0$，结合 $A\ge0$ 得 $A=0$。再由（*）与 $g\ge0$ 知 $g\equiv0$，即 $f\equiv m$ 为常值。
