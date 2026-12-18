---
title: "2006 年硕士研究生入学考试信号与系统试卷"
---

# 2006 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2006-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2006-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2006-grad-entrance.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2006-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2006-grad-entrance/2006-grad-entrance.tex) · [🗂️ 原合集（第 54-64 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

说明：1. 本试卷共六大题，总共 150 分。2. 请看清每题的要求，特别注意黑体字。若结果是实函数，必须写出实函数表达式；若要求概画出图形的，必须作必要的标注。

1. 试求解下列小题：（共 6 小题，每小题 10 分，合计 60 分）

   1. 已知一个以微分方程 $\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=x(t)$ 表示的连续时间因果 LTI 系统，当其输入信号为 $x(t)=u(t)-u(t-2)$ 时，试**必须用时域方法**求该系统的输出 $y(t)$，并概画出 $x(t)$ 和 $y(t)$ 的波形。

   2. **稳定**的连续时间 LTI 系统的频率响为（原文如此）$H(\omega)=\dfrac{1-\mathrm{e}^{-(\mathrm{j}\omega+1)} }{\mathrm{j}\omega+1}$，试求其单位**阶跃**响应 $s(t)$；

   3. 已知序列值为 2、1、0、1 的 **4 点**序列 $x[n]$，试计算 **8 点**序列 $y[n]=\begin{cases}x[n/2], & n=2l\\ 0, & n\neq 2l\end{cases}$（其中 $l$ 为整数）离散傅里叶变换 $Y(k)$，$k=0$，1，2，3，4，5，6，7。

   4. 概画出离散时间序列 $x[n]=\sum\limits_{k=0}^{\infty}(-1)^{k}u[n-4k]$ 的序列图形，并求它的 Z 变换 $X(z)$，以及概画出 $X(z)$ 的零极点图和收敛域。

   5. 某个实际测量系统（LTI 系统）的单位**阶跃**响应 $s(t)=(1-\mathrm{e}^{-t/\tau})u(t)$，$\tau$ 为系统的时间常数。显然，它不能瞬时响应被测信号的变化。试设计一个补偿系统，使得原测量系统与它级联后的输出信号，能对被测信号作出瞬时的响应，即能准确地表示被测信号。请给出你设计的补偿系统的特性（单位冲激响应或频率响应）。

   6. 图 1.6 信号流图所示的数字滤波器，已知**有始**输入数字信号 $x[n]$ 的序列值依次为 4，1，2，0，$-4$，2，4，$\cdots$，试求该数字滤波器输出 $y[n]$ 的前 5 个序列值。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-01.svg" alt="图 1" /></div>

2. 已知当输入信号为 $x(t)=u(t)-u(t-2)$ 时，某连续时间因果 LTI 系统的输出信号为 $y(t)=\sin\pi t\,u(t)+\sin\pi(t-1)u(t-1)$。试求：（每小题 10 分，共 20 分）

   1. 该系统的单位冲激响应 $h(t)$，并概画出 $h(t)$ 的波形；
   2. 当该系统输入为 $x_1(t)=u(t)-u(t-1)$ 时的输出信号 $y_1(t)$，并概画出 $y_1(t)$ 的波形。

3. 已知由差分方程 $y[n]+\dfrac{1}{4}y[n-1]-\dfrac{1}{8}y[n-2]=x[n]-x[n-1]-\dfrac{3}{4}\sum\limits_{k=0}^{\infty}\dfrac{1}{2^{k} }x[n-k-1]$ 表示的因果数字滤波器（即离散时间因果 LTI 系统），试求：（共 20 分）

   1. 该滤波器的系统函数 $H(z)$，并概画出其零极点图和收敛域；（8 分）
   2. 该滤波器稳定吗？若稳定，概画出它的幅频响应 $\bigl|\tilde{H}(\Omega)\bigr|$ 或 $\bigl|H(\mathrm{e}^{\mathrm{j}\Omega})\bigr|$，并指出它是什么类型的滤波器（低通、高通、带通、全通、最小相移等）；（6 分）
   3. 画出它用离散时间三种基本单元构成的**级联实现结构**的方框图或信号流图；（6 分）

4. 已知一个以微分方程 $\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=x(t-1)$ 和 $y(0_-)=1$ 的起始条件表示的连续时间因果系统，试求当输入为 $x(t)=(\sin 2t)u(t)$ 时，该系统的输出 $y(t)$，并写出其中的零状态响应 $y_{\mathrm{zs} }(t)$ 和零输入响应分量 $y_{\mathrm{zi} }(t)$，以及暂态响应和稳态响应分量。（15 分）

5. 某因果数字滤波器的零、极点如图 5(a)所示，并已知其 $\tilde{H}(\pi)=-1$。试求：（共 15 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-03.svg" alt="图 3" /></div>

   1. 它的系统函数 $H(z)$ 及其收敛域，且回答它是 IIR、还是 FIR 的什么类型(低通、高通、带通、带阻或全通)滤波器？（6 分）
   2. 写出图 5(b)所示周期信号 $\tilde{x}[n]$ 的表达式，并求其离散傅里叶级数的系数；（5 分）
   3. 该滤波器对周期输入 $\tilde{x}[n]$ 的响应 $y[n]$。（4 分）

6. 图 6 所示的连续时间信号抽样传输系统，已知系统的输入信号 $x(t)=\dfrac{\sin^2(4\pi\times 10^3 t)}{\pi^2 t^2}$，抽样间隔 $T=0.1$ ms，图 6 中的信道滤波器是一个**实**的升余弦滚降带通滤波器，其频率响应 $H_{\mathrm{BP} }(f)$ 如图 6(a)所示。试求：（共 20 分）

   1. $x(t)$ 的频谱 $X(\omega)$，并概画出 $X(\omega)$ 以及 $x_{\mathrm{p} }(t)$、$y(t)$ 的频谱 $X_{\mathrm{p} }(\omega)$、$Y(\omega)$；（12 分）
   2. 试设计由系统输出 $y(t)$ 恢复出 $x(t)$ 的系统，画出该恢复系统的方框图，并给出其中所用系统的系统特性（例如，滤波器的频率响应等）。（8 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-04.svg" alt="图 4" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2006-grad-entrance-fig-05.svg" alt="图 5" /></div>
