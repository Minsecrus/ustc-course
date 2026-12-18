---
title: "2022 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答"
---

# 2022 年秋季学期数学分析 A3 期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2022-fall-midterm) / [答案](/math/mathematical-analysis-a3/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2022-fall-midterm.pdf)

</div>

1. 讨论级数或无穷乘积敛散性。

   - (1) $\displaystyle\sum_{n=1}^{\infty}\cos(n)$。

     **【解答】** 若 $\cos n\to0$，则其偶数指标子列也应有 $\cos(2n)\to0$；但倍角公式给出 $\cos(2n)=2\cos^2n-1\to-1$，矛盾。因此通项不趋零，原级数发散。

   - (2) $\displaystyle\prod_{n=2}^{\infty}\left(1-\frac2{n(n+1)}\right)$。

     **【解答】** 对 $n\ge2$，

     $$
     1-\frac2{n(n+1)}=\frac{(n-1)(n+2)}{n(n+1)}>0.
     $$

     所以

     $$
     \prod_{n=2}^N\left(1-\frac2{n(n+1)}\right)
     =\left(\prod_{n=2}^N\frac{n-1}{n}\right)
     \left(\prod_{n=2}^N\frac{n+2}{n+1}\right)
     =\frac{N+2}{3N}\longrightarrow\frac13>0.
     $$

     无穷乘积收敛，值为 $1/3$。

   - (3) $\displaystyle\sum_{n=1}^{\infty}\frac{n^2}{3^n}$。

     **【解答】** 通项为正，且

     $$
     \frac{(n+1)^2/3^{n+1} }{n^2/3^n}
     =\frac13(1+1/n)^2\longrightarrow\frac13<1.
     $$

     因此原级数收敛，亦绝对收敛。

   - (4) $\displaystyle\sum_{n=1}^{\infty}\frac{\sin(n)}{\sqrt{n(n+1)} }$。

     **【解答】** 令 $b_n=1/\sqrt{n(n+1)}$，则 $b_n$ 单调递减趋于零。由几何和公式，

     $$
     \left|\sum_{n=1}^N\sin n\right|
     \le\left|\sum_{n=1}^Ne^{in}\right|
     \le\frac2{|1-e^i|}=\frac1{\sin(1/2)}.
     $$

     因此正弦部分和有界，Dirichlet 判别法保证 $\sum b_n\sin n$ 收敛。

   - (5) $\displaystyle\sum_{n=1}^{\infty}\left[e-\left(1+\frac1n\right)^n\right]^p$。

     **【解答】** 由 $\ln(1+t)<t$（$t>0$），括号内的数严格为正。Taylor 展开给出

     $$
     n\ln(1+1/n)=1-\frac1{2n}+O(n^{-2}),
     \quad
     e-(1+1/n)^n=\frac e{2n}+O(n^{-2}).
     $$

     故对每个实数 $p$，

     $$
     \bigl[e-(1+1/n)^n\bigr]^p
     \sim(e/2)^p n^{-p}.
     $$

     由正项极限比较判别法，级数恰在 $p>1$ 时收敛，在 $p\le1$ 时发散。

2. 判断级数的收敛性和绝对收敛性：

   $$
   \sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n^{p+\frac1n} }.
   $$

   **【解答】** **收敛性.** 令 $b_n=n^{-p}e^{-(\ln n)/n}$。$p=0$ 时 $b_n\to1$，$p<0$ 时 $b_n\to+\infty$，故均发散。
   $p>0$ 时 $b_n\to0$，并且

   $$
   h(x)=(p+1/x)\ln x,\qquad
   h'(x)=\frac{px+1-\ln x}{x^2}>0
   $$

   对充分大 $x$ 成立。因此 $b_n=e^{-h(n)}$ 最终递减，Leibniz 判别法给出收敛。收敛当且仅当 $p>0$。

   **绝对收敛性.** 因 $b_n/n^{-p}=n^{-1/n}\to1$，绝对级数与 $\sum n^{-p}$ 同敛散。因此 $p>1$ 绝对收敛，$0<p\le1$ 条件收敛，$p\le0$ 发散。

3. 讨论函数 $f(x)$ 在 $[0,+\infty)$ 的连续性和可微性。

   $$
   f(x)=\sum_{n=1}^{\infty}\frac1{2^n+x}.
   $$

   **【解答】** **连续性.** 对 $x\ge0$，
   $0<(2^n+x)^{-1}\le2^{-n}$，且 $\sum_{n=1}^\infty2^{-n}<\infty$。
   Weierstrass 判别法给出级数在 $[0,\infty)$ 上一致收敛。每项连续，因此和函数 $f$ 在该半轴上连续。

   **可微性.** 对每个固定整数 $k\ge0$，

   $$
   \left|\frac{\mathrm d^k}{\mathrm dx^k}\frac1{2^n+x}\right|
   =\frac{k!}{(2^n+x)^{k+1} }
   \le\frac{k!}{2^{n(k+1)} }\qquad(x\ge0).
   $$

   右侧对 $n$ 可和，故各阶导数级数一致收敛。逐项求导定理给出

   $$
   f^{(k)}(x)=(-1)^k k!\sum_{n=1}^\infty(2^n+x)^{-k-1}.
   $$

   这些导数连续，零端按右导数解释。特别地
   $f'(x)=-\sum_{n=1}^\infty(2^n+x)^{-2}$，$f'_+(0)=-1/3$。

4. 求幂级数的收敛区间和在其内的和函数。red{注意收敛区间的定义！！很多在这里扣分}

   $$
   \sum_{n=2}^{\infty}\frac{x^n}{n(n-1)}.
   $$

   **【解答】** **收敛区间.** 设 $u_n(x)=x^n/[n(n-1)]$。当 $x\ne0$ 时有

   $$
   \left|\frac{u_{n+1}(x)}{u_n(x)}\right|
   =|x|\frac{n-1}{n+1}\longrightarrow |x|.
   $$

   由比值判别法，$|x|<1$ 时绝对收敛（$x=0$ 时显然），$|x|>1$ 时发散，故收敛半径为 $1$。按教材的术语，**收敛区间**是 $(-1,1)$。

   在两个端点 $x=\pm1$，绝对值级数均为

   $$
   \sum_{n=2}^{\infty}\frac1{n(n-1)}
   =\sum_{n=2}^{\infty}\left(\frac1{n-1}-\frac1n\right)=1.
   $$

   因此两个端点都绝对收敛，**实际收敛点集**为 $[-1,1]$。

   **和函数.** 对 $|x|<1$，由 $\sum_{n=1}^\infty x^n/n=-\ln(1-x)$，

   $$
   \begin{aligned}
   S(x)&=\sum_{n=2}^\infty\left(\frac1{n-1}-\frac1n\right)x^n\\
   &=-x\ln(1-x)+\ln(1-x)+x
   =x+(1-x)\ln(1-x).
   \end{aligned}
   $$

   因 $|x^n/[n(n-1)]|\le1/[n(n-1)]$ 对 $x\in[-1,1]$ 成立，原级数在该闭区间一致收敛，和函数连续。因此

   $$
   S(x)=x+(1-x)\ln(1-x)\quad(-1\le x<1),\qquad S(1)=1.
   $$

   特别地 $S(-1)=2\ln2-1$。

5. 求函数在 $x=0$ 处的 Taylor 展开式。

   $$
   f(x)=\begin{cases}1,&x=0,\\[1mm]\dfrac1x\displaystyle\int_0^x\frac{\sin^2(t)}{t^2}\,\mathrm{d} t,&x\ne0.\end{cases}
   $$

   **【解答】** 由余弦幂级数，

   $$
   \frac{\sin^2t}{t^2}
   =\sum_{k=1}^\infty
   \frac{(-1)^{k+1}2^{2k-1} }{(2k)!}t^{2k-2},
   $$

   其中 $t=0$ 补值为 $1$。该级数在任意有限区间一致收敛，故可从 $0$ 逐项积分。对 $x\ne0$ 再除以 $x$，并在 $x=0$ 按给定值连续延拓，得到

   $$
   f(x)=\sum_{m=0}^\infty
   \frac{(-1)^m2^{2m+1} }{(2m+1)(2m+2)!}x^{2m}
   =1-\frac{x^2}{9}+\frac{2x^4}{225}-\frac{x^6}{2205}+\cdots .
   $$

   系数的阶乘衰减保证收敛半径为无穷，此幂级数即 $f$ 在零点的 Taylor 展开。

6. 设数项级数 $\sum_{n=1}^{\infty}a_n$ 收敛，试证：函数项级数

   $$
   \sum_{n=1}^{\infty}\frac{a_n}{n!}\int_0^xt^ne^{-t}\,\mathrm{d} t
   $$

   在 $[0,+\infty)$ 一致收敛。

   （原卷此处印作 $e^{t}$，整理者注：应为 $e^{-t}$。）

   **【解答】** 令

   $$
   b_n(x)=\frac1{n!}\int_0^x t^ne^{-t}\,\mathrm{d} t.
   $$

   由分部积分递推及 $\int_0^\infty e^{-t}\,\mathrm{d} t=1$，有
   $\int_0^\infty t^ne^{-t}\,\mathrm{d} t=n!$，故 $0\le b_n(x)\le1$。
   又

   $$
   b_{n+1}(x)=b_n(x)-\frac{x^{n+1}e^{-x} }{(n+1)!}\le b_n(x).
   $$

   任给 $\varepsilon>0$，由 $\sum a_n$ 的 Cauchy 条件取 $M_0$，使 $N\ge M\ge M_0$ 时
   $|A_j|<\varepsilon$ 对所有 $M\le j\le N$ 成立，其中 $A_j=\sum_{n=M}^j a_n$。
   Abel 求和给出

   $$
   \sum_{n=M}^N a_nb_n(x)
   =A_Nb_N(x)+\sum_{n=M}^{N-1}A_n(b_n(x)-b_{n+1}(x)).
   $$

   其绝对值不超过
   $\varepsilon[b_N+\sum_{n=M}^{N-1}(b_n-b_{n+1})]
   =\varepsilon b_M\le\varepsilon$，与 $x\ge0$ 无关。故所给级数在全半轴一致收敛。

7. 函数 $f(x)$ 在 $[0,1]$ 上连续，且 $f(0)=0$，试证：存在奇数次多项式（非常数项的次数为奇数）列 $\{P_n(x)\}$ 在 $[0,1]$ 上一致逼近于 $f(x)$。

   **【解答】** 定义 $F(x)=f(x)$（$0\le x\le1$），$F(x)=-f(-x)$（$-1\le x<0$）。由 $f(0)=0$，$F$ 在 $[-1,1]$ 连续且为奇函数。
   由 Weierstrass 定理，对每个 $n$ 取多项式 $Q_n$ 使 $\|Q_n-F\|_{\infty,[-1,1]}<1/n$，令

   $$
   P_n(x)=\frac{Q_n(x)-Q_n(-x)}2.
   $$

   其偶次项和常数项全部消去，故只含奇次幂。利用 $F(-x)=-F(x)$，

   $$
   |P_n(x)-F(x)|
   \le\frac12|Q_n(x)-F(x)|
   +\frac12|Q_n(-x)-F(-x)|<1/n.
   $$

   限制于 $[0,1]$，即得所求一致逼近。

8. 给出如下假设：

   - 每个给定的 $n\in\mathbb N$，$\{f_n(x)\}_{n=1}^{\infty}$ 在 $[a,b]$ 连续；
   - 每个给定的 $x\in[a,b]$，$\{f_n(x)\}_{n=1}^{\infty}$ 有界。

   证明存在 $[a,b]$ 中的一个小区间，使函数列 $\{f_n(x)\}_{n=1}^{\infty}$ 在此小区间上一致有界。

   **【解答】** 令

   $$
   E_M=\bigcap_{n=1}^\infty\{x\in[a,b]:|f_n(x)|\le M\}
   \qquad(M=1,2,\ldots).
   $$

   连续性保证各 $E_M$ 在 $[a,b]$ 中闭。逐点有界性给出 $[a,b]=\bigcup_{M=1}^\infty E_M$。
   完备度量空间 $[a,b]$ 的 Baire 纲定理说明，某个 $E_{M_0}$ 有非空相对内部。按区间 $a<b$ 的通常约定，该相对开集含有一个非退化闭子区间 $J$。于是

   $$
   |f_n(x)|\le M_0\qquad(x\in J,\ n\ge1),
   $$

   即函数列在 $J$ 上一致有界。
