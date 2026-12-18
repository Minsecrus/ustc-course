---
title: "2018 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2018 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2018-fall-final) / [答案](/math/mathematical-analysis-a1/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2018-fall-final.pdf)

</div>

### 一、（每小题8分）叙述和计算题（给出必要的计算步骤）。

1. 叙述带积分余项的 Taylor 展开公式。

   **【解答】** 设函数 $f(x)\in C^{n+1}((a,b))$，则对固定的 $x_0\in(a,b)$，有 （1.5分）

   $$
   f(x)=f(x_0)+f'(x_0)(x-x_0)+\cdots+\frac1{n!}f^{(n)}(x_0)(x-x_0)^n+R_n(x),\tag*{（2.5分）}
   $$

   其中

   $$
   R_n(x)=\frac1{n!}
   \underbrace{\int_{x_0}^{x} }_{\color{red}1.5\text{分} }\,
   \underbrace{\vphantom{\int_{x_0}^{x} }(x-t)^n}_{\color{red}\substack{1.5\text{分}\\[2pt]\mathclap{\text{写成 }x_0-t\text{、}t-x\text{、}t-x_0} } }\,
   \underbrace{\vphantom{\int_{x_0}^{x} }f^{(n+1)}(t)}_{\color{red}1.5\text{分} }\,\mathrm{d} t,\qquad x\in(a,b).\tag*{（4分）}
   $$

   注：由 wiki，将条件加强至 $f(x)\in C^n((a,b))$ 且 $f^{(n+1)}(x)\in R[a,b]$ 也正确。

2. 求极限 $\displaystyle\lim_{x\to+\infty}\left(x\sin\frac1x\right)^{x^2}$。

   **【解答】** 评分：（算错至少$-3$）。

   $$
   \begin{aligned}
   \text{原式}&=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(x\sin\frac1x\right)\right\}\\
   &=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(x\left(\frac1x-\frac1{6x^3}+o\left(\frac1{x^3}\right)\right)\right)\right\}\\
   &=\lim_{x\to+\infty}\exp\left\{x^2\ln\left(1-\frac1{6x^2}+o\left(\frac1{x^3}\right)\right)\right\}\\
   &=\lim_{x\to+\infty}\exp\left(-\frac16\right)=e^{-1/6}.
   \end{aligned}
   $$

3. 求极限 $\displaystyle\lim_{n\to+\infty}\sum_{k=1}^n\frac{n+\sin n}{n^2+k^2}$。

   **【解答】** 评分：（算错至少$-3$）。

   $$
   \begin{aligned}
   \text{原式}&=\lim_{n\to+\infty}\frac1n\sum_{k=1}^n\frac{1+\frac{\sin n}n}{1+(\frac kn)^2}\\
   &=\lim_{n\to+\infty}\left(1+\frac{\sin n}n\right)\left(\frac1n\sum_{k=1}^n\frac1{1+(\frac kn)^2}\right)\\
   &=\int_0^1\frac1{1+x^2}\,\mathrm{d} x=\left.\arctan x\right|_0^1=\arctan1=\frac\pi4.
   \end{aligned}
   $$

4. 计算无穷积分 $\displaystyle\int_2^{+\infty}\frac{x\ln x}{(x^2-1)^2}\,\mathrm{d} x$。

   **【解答】** 评分：（算错至少扣3分）。

   $$
   \begin{aligned}
   \text{原式}&=\frac12\int_2^{+\infty}\frac{\ln x}{(x^2-1)^2}\mathrm d(x^2-1)
   =-\frac12\int_2^{+\infty}\ln x\,\mathrm d\left(\frac1{x^2-1}\right)\\
   &=-\frac12\left(\left.\ln x\frac1{x^2-1}\right|_2^{+\infty}-\int_2^{+\infty}\frac1{x^2-1}\frac1x\,\mathrm{d} x\right)\\
   &=\frac16\ln2+\frac12\int_2^{+\infty}\left(\frac1{2(x-1)}+\frac1{2(x+1)}-\frac1x\right)\,\mathrm{d} x\\
   &=\frac16\ln2+\frac12\left.\ln\frac{\sqrt{x^2-1} }x\right|_2^{+\infty}\\
   &=\frac16\ln2+\frac12\left(0-\ln\frac{\sqrt3}2\right)
   =\frac16\ln2-\frac12\ln\frac{\sqrt3}2
   =\frac23\ln2-\frac14\ln3.
   \end{aligned}
   $$

5. 求方程 $\displaystyle\begin{cases}x=\dfrac{c^2}a\cos^3t,\\y=\dfrac{c^2}b\sin^3t\end{cases}$（$a>b>0,c^2=a^2-b^2,0\le t\le2\pi$）所表示曲线的弧长。

   **【解答】** （微分几何入门）

   $$
   \mathrm dx=-3\frac{c^2}a\cos^2t\sin t\,\mathrm{d} t,\qquad\mathrm dy=3\frac{c^2}b\sin^2t\cos t\,\mathrm{d} t.
   $$

   两行各标1分。
   以下在第一象限 $0\le t\le\pi/2$ 计算：

   $$
   \mathrm ds=\sqrt{(\mathrm dx)^2+(\mathrm dy)^2}=3c^2\sin t\cos t\sqrt{\frac{\sin^2t}{b^2}+\frac{\cos^2t}{a^2} }\,\mathrm{d} t.
   $$

   此两步各标1分。

   $1/4$弧长：$l=\int_0^{\pi/2}\mathrm ds(t)$（对称性，半分）。

   $$
   \begin{aligned}
   l&=\int_0^{\pi/2}3c^2\sin t\cos t\sqrt{\frac{\sin^2t}{b^2}+\frac{\cos^2t}{a^2} }\,\mathrm{d} t\qquad\text{（1分）}\\
   &\overset{u=\sin^2t}=\frac32c^2\int_0^1\sqrt{\frac u{b^2}+\frac{1-u}{a^2} }\,\mathrm{d} u\qquad\text{（1分）}\\
   &=\frac{\frac32c^2}{\frac1{b^2}-\frac1{a^2} }\int_0^1\sqrt{\left(\frac1{b^2}-\frac1{a^2}\right)u+\frac1{a^2} }\,
   \mathrm d\left[\left(\frac1{b^2}-\frac1{a^2}\right)u+\frac1{a^2}\right]\\
   &=\frac{3c^2}{2(b^{-2}-a^{-2})}\int_{1/a^2}^{1/b^2}\sqrt t\,\mathrm{d} t
   =\left.\frac{c^2}{b^{-2}-a^{-2} }t^{3/2}\right|_{1/a^2}^{1/b^2}\\
   &=\frac{c^2}{b^{-2}-a^{-2} }\left(\frac1{b^3}-\frac1{a^3}\right)
   =\frac{c^2(a^3-b^3)}{ab(a^2-b^2)}=\frac{a^3-b^3}{ab}.
   \end{aligned}
   $$

   故总弧长 $\gamma=4(a^3-b^3)/(ab)$（1分）。

### 二、（10分）

设 $[0,1]\cap\mathbb Q=\{r_1,r_2,\ldots,r_n,\ldots\}$，其中 $\mathbb Q$ 表示有理数集，$f_n(x)=\chi_{\{r_1,r_2,\ldots,r_n\} }(x)$，其中 $\displaystyle\chi_A(x)=\begin{cases}1,&x\in A,\\0,&x\notin A,\end{cases}$ 问下式是否成立（需说明理由）：

$$
\lim_{n\to+\infty}\int_0^1 f_n(x)\,\mathrm{d} x=\int_0^1\lim_{n\to+\infty}f_n(x)\,\mathrm{d} x\ ?
$$

（注：此处的积分是普通的黎曼积分。）

**【解答】** 设 $x\in[0,1]$，$\lim_{n\to+\infty}f_n(x)=\chi_{\mathbb Q}(x)$ 为 Dirichlet 函数。（4分）

$\chi_{\mathbb Q}(x)$ 不可积。（3分）

故右边式子不存在，自然不成立。（4分）（原文如此）

注：写成立的至多4分（一般1--2分）（与前面的评分标准无关）；Dirichlet 写错扣0.5分（写成 D 函数也行啊……）；称左边式子不存在的，倒扣5分。

### 三、（10分）

设 $\alpha,\beta\in\mathbb R$，其中 $\mathbb R$ 表示实数集，$\displaystyle f(x)=\begin{cases}x^\alpha\sin\dfrac1{x^\beta},&x\in(0,1],\\0,&x=0.\end{cases}$

**【解答】** 分值：(1) 7分；(2) 3分。

- (1) 问当且仅当 $\alpha,\beta$ 取何值时，$f(x)$ 在区间 $[0,1]$ 上黎曼可积（需说明理由）？（注：此处的黎曼可积是普通的黎曼可积，不包含广义黎曼可积。）

  **【解答】** $f(x)$ 在 $[0,1]$ 上 Riemann 可积 $\Longleftrightarrow$ $f(x)$ 有界且 $f(x)$ 的不连续点集为零测集（3分）。

  而 $f(x)$ 在 $(0,1]$ 上连续（1分），故 $f(x)$ 在 $[0,1]$ 上 Riemann 可积 $\Longleftrightarrow f(x)$ 有界。

  当 $\alpha\ge0$ 时，$\forall x\in[0,1]$，$|f(x)|\le1$，有界（1分）；

  当 $\alpha<0$ 时：$\beta\ge0$ 时，$f(x)$ 无界（1分）；$\beta<0$ 时，$\alpha-\beta\ge0$ 有界，$\alpha-\beta<0$ 无界（1分）。

  1.45

  | \diagbox{$\beta$}{$\alpha$} | $>0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0) .. controls (0.08,0.22) and (0.25,0.28) .. (0.48,0.30);} | $=0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0.14) -- (0.46,0.14);} | \multicolumn{2}{c}{$<0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0.32) .. controls (0.06,0.10) and (0.20,0.03) .. (0.48,0.00);} } |
  | --- | --- | --- | --- |
  | $>0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0.10) sin (0.04,0.24) cos (0.08,0.10) sin (0.12,-0.02) cos (0.16,0.10) sin (0.21,0.24) cos (0.26,0.10) sin (0.31,-0.02) cos (0.36,0.10) sin (0.42,0.22) cos (0.48,0.10);} | 有界\ {\color{red}$\checkmark$} | 有界 | \multicolumn{2}{c}{无界} |
  | $=0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0.14) -- (0.46,0.14);} | 有界\ {\color{red}$\checkmark$} | 有界\ {\color{red}$\times$} | \multicolumn{2}{c}{无界\ {\color{red}$\times$} } |
  | $<0$:\,\tikz[baseline=-0.3ex]{\draw[semithick] (0,0) .. controls (0.08,0.20) and (0.22,0.26) .. (0.42,0.28);}\textsuperscript{\scriptsize$-\beta$} | 有界\ {\color{red}$\checkmark$} | 有界\ {\color{red}$\checkmark$} | \begin{tabular}{@{}c@{} }$\alpha-\beta\ge0$ |
  | 有界\ {\color{red}$\checkmark$} |  |  |  |

  & 

  | $\alpha-\beta<0$ |
  | --- |
  | 无界\ {\color{red}$\times$} |

  3{c} & 1{c}{red $\alpha-\beta>0$} & 1{c}{red $\alpha-\beta\le0$}
  tabular

  （表中红色 $\checkmark/\times$ 为原卷批注。）

- (2) 问当且仅当 $\alpha,\beta$ 取何值时，$f(x)$ 在区间 $[0,1]$ 上有原函数（需说明理由）？

  **【解答】** $f(x)$ 在 $[0,1]$ 上有原函数，则 $\exists F(x)$ 在 $[0,1]$ 上可导（1分），且 $F'(x)=f(x)$，故 $f(x)$ 具有介值性。{red（不满足：$\times$）}

  而若 $f(x)$ 在 $[0,1]$ 上连续，则 $f$ 必有原函数{red（$\checkmark$）}（1分）。故上述 $\beta\le0$ 的情况已全部被确定（1分）。

  当 $\beta>0,\ \alpha\le0$ 时，令

  $$
  G(x)=\begin{cases}-\displaystyle\int_x^1f(t)\,\mathrm{d} t,&0<x\le1,\\[8pt]-\displaystyle\lim_{y\to0^+}\int_y^1f(t)\,\mathrm{d} t,&x=0.\end{cases}
  $$

  只需说明： 1 $G(0)$ 存在？ 2 当 $\beta>0,\ \alpha\le0$ 时，$G'_+(0)$ 是否为 $0$，i.e. 是否有

  $$
  \begin{aligned}
  &\lim_{x\to0^+}\frac{G(x)-G(0)}x=0\\
  \Longleftrightarrow{}&\lim_{x\to0^+}-\frac1x\left(\lim_{y\to0^+}\int_y^1f(t)\,\mathrm{d} t-\int_x^1f(t)\,\mathrm{d} t\right)\\
  ={}&\lim_{x\to0^+}\frac1x\left(\lim_{y\to0^+}\int_y^xf(t)\,\mathrm{d} t\right)=0\text{？}
  \end{aligned}
  $$

  对于  1，存在两种方法：

  Method 1. 使用反常积分的敛散性判别法。

  Method 2. 记 $x_0=1$，将 $f(x)$ 的零点从大至小排列（思考：为什么可以这样做？），记为 $\{x_1,x_2,\cdots,x_n,\cdots\}$。

  记 $A_i=\displaystyle\int_{x_i}^{x_{i-1} }f(x)\,\mathrm{d} x$，则

  $$
  \begin{aligned}
  \int_y^1f(t)\,\mathrm{d} t\text{ 收敛}&\xLongleftrightarrow[\text{思考}]{(*)}\lim_{n\to+\infty}\int_{x_n}^{x_0}f(x)\,\mathrm{d} x\text{ 存在}\\
  &\Longleftrightarrow\text{级数}\sum_{i=1}^\infty A_i\text{ 收敛}\ \Bigl(\lim_{n\to+\infty}\sum_{i=1}^nA_i\text{ 存在}\Bigr).
  \end{aligned}
  $$

  <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-a1/2018-fall-final-with-answers-fig-01.svg" alt="图 1" /></div>

  当 $\sum_{i=1}^\infty A_i$ 收敛时，必有 $\lim_{n\to+\infty}A_n=0$，此时的 $\alpha,\beta$ 满足 $\cdots$

  若 $\{|A_n|\}$ 单调递减，则可以由 Dirichlet 判别法（闭区间套定理）得知 $\sum_{i=1}^\infty A_i$ 收敛。而 $\alpha,\beta$ 满足 $\cdots$ 时 $\{|A_n|\}$ 单调递减，剩下的情况 $\cdots$

  对于  2，可以尝试 Method 2 的思路。

  **补充解答。**充要条件为 $\alpha+|\beta|>0$，端点 $0$ 取右导数。先看 $\beta\le0$。$\beta<0$ 时 $f(x)\sim x^{\alpha-\beta}$；$\beta=0$ 时 $f(x)=(\sin1)x^\alpha$。指数为正时 $f$ 连续，积分即给出原函数；指数不正时，$f(x)\ge c>0$ 在充分小的正邻域成立，若有原函数，由中值定理 $[F(x)-F(0)]/x\ge c$，与 $F'_+(0)=0$ 矛盾。

  设 $\beta>0$。若 $\alpha+\beta>0$，令 $s=(\alpha+\beta+1)/\beta>0$。分部积分并以 $\int_U^\infty t^{-s-1}\,\mathrm dt$ 估计，得 $\int_U^\infty t^{-s}\sin t\,\mathrm dt=O(U^{-s})$。故

  $$
  F(x)=\frac1\beta\int_{x^{-\beta} }^\infty t^{-s}\sin t\,\mathrm dt=O(x^{\alpha+\beta+1})
  $$

  在 $x>0$ 满足 $F'=f$，取 $F(0)=0$ 即有 $F'_+(0)=0$。反之，若有原函数，减常数可设 $F(0)=0$，于是 $F(x)=o(x)$。取 $u_k=2k\pi+\pi/6,\ v_k=2k\pi+5\pi/6$，则

  $$
  F(u_k^{-1/\beta})-F(v_k^{-1/\beta})=\frac1\beta\int_{u_k}^{v_k}t^{-s}\sin t\,\mathrm dt\ge c_\beta' u_k^{-s}
  $$

  （因 $v_k/u_k\to1$ 且 $\sin t\ge1/2$，常数可依赖 $\alpha,\beta$）。左边却为 $o(u_k^{-1/\beta})$，必有 $s>1/\beta$，即 $\alpha+\beta>0$。

### 四、（10分）

设函数 $f(x)$ 在 $(0,+\infty)$ 上连续，无穷积分 $\displaystyle\int_1^{+\infty}f(x)\,\mathrm{d} x$ 收敛，且 $\displaystyle\lim_{x\to+\infty}f(x)=a$，证明：$a=0$。

**【解答】** 若 $a>0$，取 $M\ge1$，使 $x\ge M$ 时 $f(x)>a/2$。则对 $R>M$，
$\int_M^R f(x)\,\,\mathrm{d} x\ge(a/2)(R-M)\to+\infty$，与反常积分收敛矛盾。
若 $a<0$，对 $-f$ 用同样论证也产生矛盾。故 $\boxed{a=0}$。

### 五、（10分）

设函数 $f(x)$ 在 $(0,+\infty)$ 上连续，且满足 $\int_0^x f(t)\,\mathrm{d} t=\frac12xf(x)\ (\forall x>0)$。证明：$f(x)=cx$（$c$ 是常数）。

**【解答】** 设 $F(x)=\int_0^xf(t)\,\mathrm dt$。题设给出该积分存在，且 $f$ 在正半轴连续，因此对每个 $x>0$ 有 $F'(x)=f(x)$。由 $f(x)=2F(x)/x$ 可知 $f$ 在正半轴可导。对 $2F=xf$ 求导得 $xf'(x)=f(x)$，于是

$$
\left(\frac{f(x)}x\right)'=\frac{xf'(x)-f(x)}{x^2}=0.
$$

故 $f(x)=cx$，其中 $c\in\mathbb R$。代回原等式验证每个 $c$ 均可。

### 六、（10分）

设 $f(x)$ 在 $[-1,1]$ 上连续，证明：$\displaystyle\lim_{h\to0^+}\int_{-1}^1\frac h{h^2+x^2}f(x)\,\mathrm{d} x=\pi f(0)$。

**【解答】** 记 $M=\max_{[-1,1]}|f|$。当 $h>0$ 时，
$K_h(x)=h/(h^2+x^2)\ge0$，且 $\int_{-1}^1K_h(x)\,\,\mathrm{d} x=2\arctan(1/h)\to\pi$。
给定 $\varepsilon>0$，由零点连续性选 $0<\delta<1$，使 $|x|\le\delta$ 时
$|f(x)-f(0)|<\varepsilon$。则

$$
\left|\int_{-1}^1K_h(x)(f(x)-f(0))\,\,\mathrm{d} x\right|
\le\pi\varepsilon+\frac{4Mh}{\delta^2}.
$$

令 $h\to0^+$ 后令 $\varepsilon\to0$，误差趋零，故所求极限为 $\boxed{\pi f(0)}$。

### 七、（10分）

设 $f(x)$ 在 $[0,1]$ 上具有连续的导函数，且 $f(0)=f(1)=f(\frac12)=0$，满足

$$
\left(\int_0^1f(x)\,\mathrm{d} x\right)^2=\frac1{12}\int_0^1(f'(x))^2\,\mathrm{d} x.
$$

证明：$f(x)\equiv0$。

**【解答】** 由两端为零及分部积分，

$$
\int_0^1 f(x)\,dx=\int_0^1(1/2-x)f'(x)\,dx.
$$

因为 $\int_0^1(1/2-x)^2\,dx=1/12$，题设等式恰是 Cauchy--Schwarz 取等号。故存在常数 $c$，使 $f'(x)=c(1/2-x)$ 几乎处处成立，连续性将其延至全区间。由 $f(0)=0$，得 $f(x)=c(x-x^2)/2$。代入 $f(1/2)=0$ 得 $c=0$。零函数满足题设全部条件。
