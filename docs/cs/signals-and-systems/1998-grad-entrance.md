---
title: "1998 年硕士研究生入学考试信号与系统试卷"
---

# 1998 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1998-grad-entrance.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1998-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1998-grad-entrance/1998-grad-entrance.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

1. 试求下列各小题：（每小题 8 分）

   1. $x(t)=\dfrac{t}{t^{2}+1}$ 的频谱 $X(\omega)$，并概画出 $X(\omega)$ 的图形；
   2. $X(s)=\dfrac{-se^{-s} }{s^{2}+4s+5}$，$R_e\{s\}>-2$，试求其反拉氏变换 $x(t)$；
   3. $h[n]=\sum\limits_{k=0}^{M}\dfrac{M!}{(M-K)!\,K!}\delta[n-k]$，$M$ 为偶数，试求频率响应 $\tilde{H}(\Omega)$，并概画出 $M=4$ 时的 $\tilde{H}(\Omega)$ 图形；
   4. $\overline{X}(z)=\dfrac{1}{z-1-z^{-N+1}+z^{-N} }$，$|z|>1$；试求反 Z 变换 $x[n]$。

2. 由如下差分方程描述的离散时间因果系统

   $$
   y[n]-\frac{1}{3}y[n-1]=x[n]-\left(\frac{1}{2}\right)^{n}\sum_{k=-\infty}^{n-1}x[k]\left(\frac{1}{2}\right)^{-k}
   $$

   已知 $y=[-1]=-3$（原文如此），试求当输入 $x[n]=u[n]$ 时系统的输出 $y[n]$，并写出其中的零输入响应和零状态响应分量。（12 分）

3. 下图所示的连续时间 LTI 系统

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-03.svg" alt="图 3" /></div>

   已知：$h_1(t)=\dfrac{\sin t}{\pi t}$，$H_2(\omega)=\begin{cases}e^{-j\omega}, & |\omega|\le 1\\ 0, & |\omega|>1\end{cases}$，$H_3(s)=\dfrac{1}{s}$；系统 4 为一个因果 LTI 系统，其零、极点图如右上图所示，且其直流增益等于 1。

   试求：

   1. 当 $x(t)=\sum\limits_{n=-\infty}^{\infty}x_0(t-4n)$，$x_0(t)$ 的波形如右下图所示，试求输出 $y(t)$；（6 分）
   2. 该 LTI 系统的单位冲激响应 $h(t)$。（10 分）

4. 如下图所示的连续时间 LTI 系统，试求或写、画出该系统的：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-04.svg" alt="图 4" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-05.svg" alt="图 5" /></div>

   1. 系统函数 $H(s)$ 和收敛域；
   2. 频率响应 $H(\omega)$，并概画出 $|H(\omega)|$；
   3. 单位冲激响应 $h(t)$，并概画出其波形；
   4. 微分方程表示；
   5. 用相加器、数乘器、积分器和连续时间延时系统实现它的方框图。

   （每小题 4 分，共 20 分）

5. 如下图所示的离散时间系统，其中：系统 1 为差分方程 $v[n]-\dfrac{1}{2}v[n-1]=x[n]$ 表示的因果 LTI 系统；图中符号“$\rightarrow$D$\rightarrow$”为单位延时，
   [baseline=-0.6ex,&gt;=Latex,font=]{[draw,minimum width=9mm,inner sep=2pt] (b) {$\downarrow 2$};
   [-&gt;] ([xshift=-9mm]b.west) node[above right,inner sep=1pt]{$x[n]$} -- (b.west);
   [-&gt;] (b.east) -- ([xshift=9mm]b.east) node[above left,inner sep=1pt]{$y[n]$};}
   为 2:1 抽取，即 $y[n]=x[2n]$，而
   [baseline=-0.6ex,&gt;=Latex,font=]{[draw,minimum width=9mm,inner sep=2pt] (b) {$\uparrow 2$};
   [-&gt;] ([xshift=-9mm]b.west) node[above right,inner sep=1pt]{$x[n]$} -- (b.west);
   [-&gt;] (b.east) -- ([xshift=9mm]b.east) node[above left,inner sep=1pt]{$y[n]$};}
   为 2:1 内插零，即

   $$
   y(n)=x_{(2)}[n]=\begin{cases}x\left[\dfrac{n}{2}\right], & n \text{ 为偶数}\\[2mm] 0, & n \text{ 为奇数}\end{cases}
   $$

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1998-grad-entrance-fig-06.svg" alt="图 6" /></div>

   试求：

   1. 该系统的差分方程表示（8 分）

      提示：先考虑从 $v[n]\rightarrow y[n]$ 的系统可等价为一个因果 LTI 系统
   2. 该系统的系统函数 $H(z)$，并概画出零、极点和收敛域图形（3 分）
   3. 该系统的频率响应 $\tilde{H}(\Omega)$，并概画出其幅频响应 $|\tilde{H}(\Omega)|$（3 分）
   4. 该系统的单位冲激响应 $h[n]$（3 分）
   5. 用离散时间三种基本单元实现的方框图，要求最经济的实现。（3 分）
