---
title: "1997 年硕士研究生入学考试信号与系统试卷"
---

# 1997 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1997-grad-entrance.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1997-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1997-grad-entrance/1997-grad-entrance.tex) · [🗂️ 原合集（第 1-3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

1. 已知用如下输入输出关系表示的两个线性时不变系统，一个为

   $$
   y(t)=x(t)+6\left[e^{-t}\int_0^t x(\tau)e^{\tau}\,d\tau-2\int_0^{\infty}x(t-\tau)e^{-2\tau}\,d\tau\right]
   $$

   表示的连续时间 LTI 系统；另一个为

   $$
   y[n]=x[n]-2x[n-1]+x[n-2]
   $$

   表示的离散时间 LTI 系统。

   1. 试分别求出它们的：

      - (a) 单位冲击响应 $h(t)$ 和 $h[n]$；
      - (b) 系统函数 $H(s)$ 和 $H(z)$，并画出各自的收敛域和零、极点图；
      - (c) 频率响应 $H(\omega)$ 和 $H(e^{j\Omega})$，并概画出各自的幅频特性；
      - (d) 各自的微分方程或差分方程表示；
      - (e) 各自用三种基本单元实现的一种方框图或信号流图；
      - (f) 系统状态变量描述的 **A**、**B**、**C**、**D** 矩阵，要求 **A** 为对角阵。（36 分）

   2. 这两个系统是否因果？是否稳定？（4 分）
   3. 它们各是什么滤波器？线性相位否？第二个系统是 FIR 还是 IIR？（5 分）

2. 已知 $x(t)\xleftrightarrow{\;F\;}X(\omega)$、$h(t)\xleftrightarrow{\;F\;}H(\omega)$，且 $x(t)$、$h(t)$ 波形如右图。试求：

   1. $\displaystyle\int_{-\infty}^{\infty}X^{*}(\omega)H(-\omega)\,d\omega$
   2. $\displaystyle\int_{-\infty}^{\infty}\omega^{2}\left|X(\omega)H^{*}(\omega)\right|^{2}d\omega$

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-02.svg" alt="图 2" /></div>

3. 已知一离散时间 LTI 系统的单位冲击响应 $h[n]$ 及序列 $x_0[n]$ 为：

   $$
   h[n]=\begin{cases}\left(1-\dfrac{|n|}{2M+1}\right), & |n|\le 2M+1\\[3mm] 0, & |n|>2M+1\end{cases}
   \qquad\qquad
   x_0[n]=\begin{cases}a^{n}, & 0\le n\le M\\[3mm] 0, & \text{其它 } n\end{cases}
   $$

   试求该系统在 $x[n]=\sum\limits_{l=-\infty}^{\infty}x_0[n-(2M+1)l]$ 输入时的输出 $y[n]$。（14 分）

4. 某连续 LTI 系统如下图所示，其中：
   [baseline=-0.6ex,&gt;=Latex]{[draw,minimum width=6mm,minimum height=8mm,inner sep=1pt] (I) {$\int$};
   [-&gt;] ([xshift=-9mm]I.west)--(I.west); [-&gt;] (I.east)--([xshift=9mm]I.east);}
   为积分器，并已知：$h_2(t)=\dfrac{\sin t}{\pi t}$，试求当系统在右图周期锯齿波输入时的书橱（原文如此），并概画出波形。（14 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-03.svg" alt="图 3" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1997-grad-entrance-fig-04.svg" alt="图 4" /></div>

5. 线性调频 Z 变换（CZT）是对一个 $N$ 点序列的 Z 变换沿螺旋周线的等角间距取样（$z_k=AW^{-k}$，$k=0,1,\cdots,M-1$；$A$、$W$ 为任意复数）

   1. 根据以上定义，试导出 CZT 的表达式；（4 分）
   2. 可用快速卷积方法实现 CZT，请给出运算步骤、相应公式和实现框图；（8 分）
   3. 若用 CZT 来计算一个 $N$ 点 DFT（$N$ 为素数），试分析其运算量（仅指复数乘法运算次数）。（3 分）
