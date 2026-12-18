---
title: "2023 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2023-fall-midterm) / [答案](/math/mathematical-analysis-a3/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2023-fall-midterm.pdf)

</div>

## 一、（每题 6 分，共计 24 分）

讨论级数或无穷乘积的敛散性。

**【解答】** **评分标准.**

- (1) 每道小题，结论错误（扣6分）；使用判别法的条件没写全（或未经证明给出一个断言，断言本身很难证），且那题根本不能用该判别法做（扣6分）；
- (2) 每道小题，使用判别法的条件没写全，但那题可以用该判别法做（扣3分），使用课后习题的结论（扣3分），证明过程出现核心步骤有错误（扣3分）；
- (3) 每道小题，某些计算出错（扣2分），如第(1)问计算 $\displaystyle\lim_{n\to\infty}\left(1-\frac1n\right)^n=\frac1e$ 出错，第(4)问计算 $\cos\frac1n$ 的二阶展开出错；
- (4) 第(4)问没有判断保号，或者过程中没有能够得到保号的式子（扣3分）。

- (1) $\displaystyle\sum_{n=1}^\infty\left(1-\frac1n\right)^n$；

  **【解答】** $n=1$ 时通项为零。对 $n\ge2$，

  $$
  n\ln(1-1/n)=-1+O(1/n),
  \quad (1-1/n)^n\longrightarrow e^{-1}\ne0.
  $$

  通项不趋零，故级数发散。

- (2) $\displaystyle\sum_{n=1}^\infty(-1)^n\frac{\cos n!}{n(n+1)}$；

  **【解答】** 因为

  $$
  \left|(-1)^n\frac{\cos(n!)}{n(n+1)}\right|
  \le\frac1{n(n+1)},
  \qquad
  \sum_{n=1}^N\frac1{n(n+1)}
  =1-\frac1{N+1}\longrightarrow1,
  $$

  由比较判别法原级数绝对收敛。

- (3) $\displaystyle\sum_{n=3}^\infty\frac1{(\ln n)^{\ln n} }$；

  **【解答】** 对 $n\ge3$，

  $$
  \frac1{(\ln n)^{\ln n} }=n^{-\ln\ln n}.
  $$

  因 $\ln\ln n\to\infty$，充分大时 $\ln\ln n\ge2$，故通项不超过 $n^{-2}$。与收敛的 $p$ 级数比较，原级数收敛。

- (4) $\displaystyle\prod_{n=1}^\infty\cos\frac1n$。

  **【解答】** 每个因子 $\cos(1/n)$ 均严格为正，且 $\log\cos(1/n)=-1/(2n^2)+O(n^{-4})$。故对数级数绝对收敛，原乘积收敛到严格正的实数。

## 二、（12 分）

讨论级数 $\displaystyle\sum_{n=2}^\infty(-1)^n\frac{\cos2n}{n^p}$ 的敛散性和绝对收敛性，其中 $p\in\mathbb R$。

**【解答】** 有

$$
(-1)^n\cos(2n)=\tfrac12\{\cos(n(\pi+2))+\cos(n(\pi-2))\}.
$$

对 $\theta\notin2\pi\mathbb Z$，几何和保证
$\left|\sum_{n=2}^Ne^{in\theta}\right|\le2/|1-e^{i\theta}|$。
这里 $\pi\pm2$ 均非 $2\pi$ 整数倍，故当 $p>0$ 时，由 $n^{-p}$ 单调趋零及 Dirichlet 判别法，原级数收敛。
若 $p\le0$ 且通项趋零，则因 $n^{-p}\ge1$ 必有 $\cos(2n)\to0$；于是 $\cos(4n)$ 作为子列趋零，但由倍角式又趋于 $-1$，矛盾。
当 $p>1$ 时，绝对值项不超过 $n^{-p}$，所以绝对收敛。
当 $0<p\le1$ 时，

$$
\frac{|\cos(2n)|}{n^p}
\ge\frac{\cos^2(2n)}{n^p}
=\frac1{2n^p}+\frac{\cos(4n)}{2n^p}.
$$

右边第一部分的部分和趋于无穷，第二部分由 Dirichlet 判别法收敛，因此绝对值级数发散。
综上：$p>1$ 绝对收敛，$0<p\le1$ 条件收敛，$p\le0$ 发散。

## 三、（10 分）

计算 $\displaystyle\int_{\ln2}^{\ln5}f(x)\,\mathrm{d} x$，其中 $\displaystyle f(x)=\sum_{n=1}^\infty ne^{-nx}$。

**【解答】** **评分标准.**

- (1) 证明级数一致收敛（6分）；计算积分（4分）；
- (2) 证明一致收敛部分：写出一致收敛结论（2分），但一致收敛的范围写错（写了 $(0,+\infty)$ 一致收敛）不得分；
- (3) 证明一致收敛部分：用了正确的方法，但重要步骤出现错误（扣2分）；对通项用上确界判别法证一致收敛的不得分；直接写出 $f(x)$ 表达式，没有计算过程的（扣2分）；没写一致收敛的范围，或者没有任何地方写出讨论一致收敛性的 $x$ 的范围（扣1分）；
- (4) 计算部分：结果错误（扣2分），结果错误的会视计算步骤适当给分。

**注.**

- (1) 这里之所以强调要写一致收敛范围，或限制 $x$ 的范围来讨论一致收敛性，是因为本题的级数在 $(0,+\infty)$ 不一致收敛；
- (2) 选择直接计算 $f(x)$ 表达式来做这题的同学，如果计算出现严重错误，丢分会很严重，所以涉及计算的题目大家一定要细心再细心！

**参考解答.**
$x\in[\ln2,\ln5]$ 时 $0\le ne^{-nx}\le n2^{-n}$，后者可和，故可逐项积分：

$$
\int_{\ln2}^{\ln5}f(x)\,\mathrm{d} x
=\sum_{n=1}^\infty(2^{-n}-5^{-n})=1-\tfrac14=\tfrac34 .
$$

在全正半轴上 $\sup_{x>0} ne^{-nx}=n$，通项不一致趋零。

## 四、（10 分）

求级数 $\displaystyle\sum_{n=1}^\infty\frac n{2^n}$ 的和。

**【解答】** 在 $|x|<1$ 内，对 $\sum_{n=0}^\infty x^n=(1-x)^{-1}$ 逐项求导再乘 $x$，得

$$
\sum_{n=1}^\infty nx^n=\frac{x}{(1-x)^2}.
$$

令 $x=1/2$，得到 $\sum_{n=1}^\infty n/2^n=2$。

## 五、（20 分）

- (1) 研究函数列 $\{f_n(x)=e^{-(x-n)^2}\}$ 在下列区间上的一致收敛性：

  $$
  (a)\ (-1,1),\qquad (b)\ (-\infty,+\infty);
  $$

- (2) 研究函数项级数 $\displaystyle\sum_{n=1}^\infty2^n\sin\frac1{3^nx}$ 在 $(0,+\infty)$ 上的收敛性和一致收敛性。

**【解答】** **评分标准.**

- (1) 每个部分各占5分；
- (2) 结论错误（扣5分）；每有一个结论正确（2分）（共4个结论，全写对可以拿8分）；
- (3) 第(1)问的(a)，使用上确界判别法计算 $\beta_n=e^{-(n-1)^2}$ 出错（扣2分）；其他计算，如(b)中 $\beta_n$ 的值算错，第(2)问取点代入计算函数值验证通项不一致趋于0算错（扣1分）。

**参考解答.**

(1) 对每个固定实数 $x$，$(x-n)^2\to\infty$，故 $f_n(x)\to0$。

(a) 在 $(-1,1)$ 上，$n>1$ 时

$$
0<f_n(x)\le e^{-(n-1)^2}\longrightarrow0,
$$

界与 $x$ 无关，因此一致收敛于零。

(b) 在 $\mathbb R$ 上，$f_n(n)=1$ 且 $f_n(x)\le1$，故
$\sup_{x\in\mathbb R}|f_n(x)|=1$，不一致收敛。

(2) 固定 $x>0$，由 $|2^n\sin(1/(3^nx))|\le(2/3)^n/x$ 知绝对收敛。但取 $x_n=2/(\pi3^n)$ 时第 $n$ 项为 $2^n$，故通项不一致趋零，级数在 $(0,+\infty)$ 上不一致收敛。

## 六、（8 分）

设正数列 $\{a_n\}$ 单调递减，且 $\displaystyle\sum_{n=1}^\infty(-1)^na_n$ 发散，试问 $\displaystyle\sum_{n=1}^\infty\left(\frac1{1+a_n}\right)^n$ 是否收敛？并说明理由。

**【解答】** 正数列 $a_n$ 单调递减，故有有限极限 $a\ge0$。若 $a=0$，Leibniz 判别法将给出 $\sum(-1)^na_n$ 收敛，与题设矛盾。因此 $a>0$，且 $a_n\ge a$。
令 $q=(1+a)^{-1}<1$，则

$$
0<\left(\frac1{1+a_n}\right)^n\le q^n.
$$

右边为收敛几何级数，所以所求级数收敛。

## 七、（8 分）

设函数 $f(x)$ 在 $[0,1]$ 上有任意阶导数且 $f(0)=0$。若存在 $\alpha\in(0,1)$ 使得 $f'(x)=f(\alpha x),x\in[0,1]$，则 $f(x)=0$。

**【解答】** **评分标准.**

- (1) 对比较多见的做法而言，证明 $f^{(n)}(x)$ 的某个表达式（3分），证明 $f(x)$ 可以在 $x=0$ 附近做幂级数展开（3分），推导 $f(x)=0$（2分）；
- (2) 没有证明直接说 $f(x)$ 可以做幂级数展开（扣2分）；
- (3) 写出了 $f^{(n)}(x)$ 表达式的（中间没有做任何的放缩），$f^{(n)}(x)=\alpha^{\frac{n(n-1)}2}f(\alpha^nx)$，系数和括号内系数各1分。

**参考解答.**
$f$ 连续，且 $f'(x)=f(\alpha x)$ 连续，所以基本定理给出

$$
f(x)=\int_0^x f(\alpha t)\,\mathrm{d} t.
$$

令 $M=\max_{[0,1]}|f|$。归纳证明对每个整数 $k\ge0$，
$|f(x)|\le Mx^k/k!$（$0\le x\le1$）。
$k=0$ 显然；若对 $k$ 成立，则

$$
|f(x)|\le\int_0^x\frac{M(\alpha t)^k}{k!}\,\mathrm{d} t
=\frac{M\alpha^k x^{k+1} }{(k+1)!}
\le\frac{Mx^{k+1} }{(k+1)!}.
$$

归纳完成。令 $k\to\infty$，右边趋零，故对所有 $x\in[0,1]$ 有 $f(x)=0$。

## 八、（8 分）

设对每个 $n\ge1$，函数 $f_n:[0,1]\to[0,1]$ 为单调增函数，若 $f_n(x)$ 在 $[0,1]$ 中收敛于连续函数 $f(x)$，证明 $f_n(x)$ 在 $[0,1]$ 中一致收敛于 $f(x)$。（注意 $f_n$ 不一定是连续函数）

**【解答】** 每个 $f_n:[0,1]\to[0,1]$ 关于自变量单调递增，且逐点收敛于连续函数 $f$，则收敛一致。逐点取极限知 $f$ 也单调递增。给定 $\varepsilon>0$，由 $f$ 在紧区间上一致连续，取分点 $0=t_0<\cdots<t_m=1$，使 $f(t_{i+1})-f(t_i)<\varepsilon/3$。分点有限，可取同一 $N$，使 $n\ge N$ 时所有分点都有 $|f_n(t_i)-f(t_i)|<\varepsilon/3$。对 $x\in[t_i,t_{i+1}]$，用 $f_n(t_i)\le f_n(x)\le f_n(t_{i+1})$ 及 $f(t_i)\le f(x)\le f(t_{i+1})$，得 $|f_n(x)-f(x)|<2\varepsilon/3$。故 $\sup_{x\in[0,1]}|f_n(x)-f(x)|\le 2\varepsilon/3<\varepsilon$。证明无须各 $f_n$ 连续，也无须关于指标 $n$ 单调。
