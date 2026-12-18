---
title: "2014 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2014 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test4) / [答案](/math/mathematical-analysis-b2/2014-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test4/2014-spring-test4.tex)

</div>

1. （16分，每小题8分）

   - (1) 有限闭区间 $[a,b]$ 上的可积且平方可积的函数一定是绝对可积的。这个命题是否成立？如成立，请证明；否则给出反例。

     **【解答】** 命题成立。对每个 $x$ 都有

     $$
     0\le |f(x)|\le \frac{1+f(x)^2}{2},
     $$

     因为 $(|f(x)|-1)^2\ge0$。若题中积分是普通黎曼积分，$f$ 黎曼可积即保证 $|f|$ 黎曼可积，以上不等式还给出

     $$
     \int_a^b |f(x)|\,\,\mathrm{d} x
     \le\frac{b-a}{2}+\frac12\int_a^b f(x)^2\,\,\mathrm{d} x.
     $$

     若含反常积分，在避开瑕点的各闭子区间上同样有上述比较，而右侧的常数项和平方项在原区间上的积分均有限。非负函数的反常积分比较判别法于是保证 $\int_a^b|f(x)|\,\,\mathrm{d} x<\infty$。

   - (2) 把函数 $f(x)=x^3$ 在区间 $[1,2]$ 上按周期为1进行 Fourier 展开，那么得到的 Fourier 级数的收敛域是什么？在这个收敛域上，级数是否一致收敛？这个级数在 $x=0$ 处的值是多少？

     **【解答】** **收敛域：**在 $n<x<n+1$ 上定义周期延拓 $F(x)=(x-n+1)^3$，$n\in\mathbb Z$；整数点可任意选定一个有限值。其整数点左、右极限为 $8,1$，其余各点光滑。由Dirichlet定理，Fourier级数在全部 $\mathbb R$ 上收敛，非整数点的和为 $F(x)$，整数点的和为 $9/2$。

     **一致收敛性：**Fourier部分和均连续，而和函数在每个整数处左、右极限分别为 $8,1$，不连续。若在 $\mathbb R$ 上一致收敛，其和函数必连续，矛盾。所以不一致收敛。

     **$x=0$ 处的值：**在 $0$ 点，左极限对应 $x^3$ 在 $2$ 左侧的值 $8$，右极限对应 $1$ 右侧的值 $1$。故级数的和为 $(8+1)/2=9/2$。

2. （30分）设 $f(x)=|x|,\ x\in[-\pi,\pi]$。

   - (1) （5分）把 $f$ 延拓到整个直线上，称为周期为 $2\pi$ 的函数。写出延拓后函数的定义；

     **【解答】** 定义

     $$
     F(x)=|x-2k\pi|,\qquad (2k-1)\pi\le x\le(2k+1)\pi,\quad k\in\mathbb Z.
     $$

     相邻区间端点的两个定义均为 $\pi$，所以定义良好、处处连续，且有周期 $2\pi$，在 $[-\pi,\pi]$ 上等于 $|x|$。

   - (2) （10分）计算出 $f(x)$ 在 $[-\pi,\pi]$ 上展开得到的 Fourier 级数；

     **【解答】** 由偶性，$b_n=0$，且

     $$
     a_0=\frac2\pi\int_0^\pi x\,\mathrm dx=\pi,\qquad
      a_n=\frac2\pi\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^2}\right]_0^\pi
      =\frac{2((-1)^n-1)}{\pi n^2}.
     $$

     故Fourier级数为

     $$
     \frac\pi2-\frac4\pi\sum_{k=1}^{\infty}
      \frac{\cos((2k-1)x)}{(2k-1)^2}.
     $$

   - (3) （5分）上述 Fourier 级数是否收敛？若收敛，极限是什么？请说明理由。

     **【解答】** **收敛性：**周期延拓 $F$ 连续且分段光滑，故Dirichlet定理保证级数处处收敛于 $F$。此外

     $$
     \left|\frac4\pi\frac{\cos((2k-1)x)}{(2k-1)^2}\right|
      \le\frac4{\pi(2k-1)^2},
     $$

     右侧级数收敛。由Weierstrass判别法，级数在 $\mathbb R$ 上绝对且一致收敛。

     **极限：**极限为 $F(x)$，即

     $$
     \frac\pi2-\frac4\pi\sum_{j=1}^\infty\frac{\cos((2j-1)x)}{(2j-1)^2}
      =|x-2k\pi|,\quad x\in[(2k-1)\pi,(2k+1)\pi].
     $$

     这由周期延拓连续、分段光滑和Fourier逐点收敛定理得到；特别在 $[-\pi,\pi]$ 上极限为 $|x|$。

   - (4) （10分）求下述两个级数的和：

     - (a) $\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^2}$；

       **【解答】** 在 $x=0$ 处级数收敛于零，故

       $$
       0=\frac\pi2-\frac4\pi\sum_{n=1}^\infty\frac1{(2n-1)^2},
        \qquad \sum_{n=1}^\infty\frac1{(2n-1)^2}=\frac{\pi^2}{8}.
       $$

     - (b) $\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^4}$。

       **【解答】** Parseval等式给出

       $$
       \frac1\pi\int_{-\pi}^{\pi}x^2\,\mathrm dx
        =\frac{\pi^2}{2}+\frac{16}{\pi^2}
        \sum_{n=1}^\infty\frac1{(2n-1)^4}.
       $$

       左侧为 $2\pi^2/3$，解得 $\sum_{n=1}^\infty(2n-1)^{-4}=\pi^4/96$。

3. （10分）设 $f$ 在 $[-\pi,\pi]$ 上可导，$f'$ 可积且平方可积。如果 $f(-\pi)=f(\pi)$，证明：

   $$
   \lim_{n\to+\infty}na_n=\lim_{n\to+\infty}nb_n=0,
   $$

   其中 $a_n$ 和 $b_n$ 为 $f$ 在 $[-\pi,\pi]$ 上的 Fourier 系数。

   **【解答】** 设 $f'$ 的Fourier系数为

   $$
   \alpha_n=\frac1\pi\int_{-\pi}^{\pi}f'(x)\cos nx\,\mathrm dx,\quad
    \beta_n=\frac1\pi\int_{-\pi}^{\pi}f'(x)\sin nx\,\mathrm dx.
   $$

   因 $f'$ 可积，分部积分适用。$\sin(\pm n\pi)=0$ 且 $f(-\pi)=f(\pi)$，故

   $$
   na_n=-\beta_n,\qquad nb_n=\alpha_n.
   $$

   由平方可积及Bessel不等式，

   $$
   \sum_{n=1}^{\infty}(\alpha_n^2+\beta_n^2)
    \le\frac1\pi\int_{-\pi}^{\pi}|f'(x)|^2\,\mathrm dx<\infty.
   $$

   所以 $\alpha_n,\beta_n\to0$，从而 $na_n,nb_n\to0$。

4. （24分）考虑函数族：

   $$
   N_1(x)=\begin{cases}1,&0\le x<1,\\0,&\text{else},\end{cases}
   \qquad N_m(x)=\int_0^1N_{m-1}(x-t)\,\mathrm{d} t,\quad m\ge2.
   $$

   - (1) （10分）证明：$\displaystyle N_m(x)=\underbrace{N_1(x)*N_1(x)*\cdots*N_1(x)}_{m\text{项} }$，其中 $*$ 表示卷积运算。

     **【解答】** 由归纳，$N_m$ 非负有界且支撑在 $[0,m]$，故可积。按卷积定义，

     $$
     N_m(x)=\int_{\mathbb R}N_{m-1}(x-t)N_1(t)\,\mathrm dt
      =(N_{m-1}*N_1)(x).
     $$

     从 $m=1$ 出发归纳，并用可积函数卷积结合律，即得 $N_m=N_1^{*m}$。

   - (2) （10分）给出 $N_m(x)$ 的 Fourier 变换 $F[N_m](\lambda)$。

     **【解答】** 采用 $\widehat h(\lambda)=\int_{\mathbb R}h(x)e^{-i\lambda x}\,\mathrm dx$。则

     $$
     \widehat N_1(\lambda)=\frac{1-e^{-i\lambda} }{i\lambda}\quad(\lambda\ne0),
      \qquad \widehat N_1(0)=1.
     $$

     由卷积定理，

     $$
     \widehat N_m(\lambda)=e^{-im\lambda/2}
      \left(\frac{\sin(\lambda/2)}{\lambda/2}\right)^m,
     $$

     零点按连续延拓取 $1$。

   - (3) （4分）当 $m=1,2,\ldots$ 时，$F[N_m](\lambda)$ 经 Fourier 逆变换的结果是什么？请说明理由。

     **【解答】** 反演取

     $$
     \lim_{R\to\infty}\frac1{2\pi}\int_{-R}^R
      \widehat N_m(\lambda)e^{i\lambda x}\,\mathrm d\lambda.
     $$

     当 $m\ge2$，$N_2$ 为连续三角形函数，由递推式及支配收敛可知所有 $N_m$ 连续；又

     $$
     |\widehat N_m(\lambda)|\le\min(1,(2/|\lambda|)^m),
     $$

     故频域函数绝对可积，反演处处等于 $N_m(x)$。
     当 $m=1$，$N_1$ 可积且分段光滑，Fourier反演给出

     $$
     \begin{cases}
      1,&0<x<1,\\
      \frac12,&x=0\text{ 或 }1,\\
      0,&x<0\text{ 或 }x>1.
      \end{cases}
     $$

     特别是跳点取左右极限平均值；这里使用对称截断，不能在跳点声称两端分别的广义积分都收敛。

5. （20分，每小题10分）考虑函数 $f(x)=e^{-\beta x}$，其中 $\beta>0,\ x>0$。

   - (1) 计算 $f(x)$ 的 Fourier 正弦变换的表达式；

     **【解答】** 若定义 $F_s(\lambda)=\int_0^\infty f(x)\sin(\lambda x)\,\mathrm dx$，则

     $$
     \int_0^\infty e^{-(\beta-i\lambda)x}\,\mathrm dx
      =\frac1{\beta-i\lambda}.
     $$

     取虚部得

     $$
     F_s(\lambda)=\frac{\lambda}{\beta^2+\lambda^2}.
     $$

     若使用对称规范 $\mathcal F_s=\sqrt{2/\pi}\int_0^\infty f(x)\sin(\lambda x)\,\mathrm dx$，则答案相应为 $\sqrt{2/\pi}\lambda/(\beta^2+\lambda^2)$。

   - (2) 利用上述结果，证明：当 $\alpha>0,\ \beta>0$ 时，有

     $$
     \int_0^{+\infty}\frac{x\sin\beta x}{\alpha^2+x^2}\,\mathrm{d} x=\frac\pi2e^{-\alpha\beta}.
     $$

     **【解答】** 把 $e^{-\alpha t}$ 在正半轴的定义作奇延拓，该延拓可积且分段光滑，在每个 $t>0$ 连续。正弦反演定理给出

     $$
     e^{-\alpha t}=\frac2\pi\int_0^\infty
      \frac{\lambda\sin(\lambda t)}{\alpha^2+\lambda^2}\,\mathrm d\lambda.
     $$

     积分在零点附近正常，在无穷远处由Dirichlet判别法收敛，因为 $\lambda/(\alpha^2+\lambda^2)$ 最终单调趋零，而 $\sin(\lambda t)$ 的原函数有界。令 $t=\beta>0$，得

     $$
     \int_0^\infty\frac{x\sin(\beta x)}{\alpha^2+x^2}\,\mathrm dx
      =\frac\pi2e^{-\alpha\beta}.
     $$
