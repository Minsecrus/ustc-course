---
title: "2001 年硕士研究生入学考试信号与系统试卷"
---

# 2001 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2001-grad-entrance.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2001-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2001-grad-entrance/2001-grad-entrance.tex) · [🗂️ 原合集（第 12-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

- **一、** 本题包含五个小题，共 36 分。

  1. 某离散时间序列 $x[n]$ 通过单位冲激响应 $h[n]=a^n u[n]$ 的离散时间 LTI 系统，输出为

     $$
     y[n]=\frac{u[n]-u[n-N]-a^{n+1}\bigl(u[n]-a^{-N}u[n-N]\bigr)}{1-a},
     $$

     试求 $x[n]$，画出其序列图。（8 分）

  2. 已知一个 4 点 DFT 系数依次为 0、0、4、0，试求它的 IDFT。（4 分）

  3. 某连续时间 LTI 系统的频率响应 $H(\omega)$ 为

     $$
     H(\omega)=\begin{cases}
     |\sin(\pi\omega/\omega_M)|\,\mathrm{e}^{-\mathrm{j}(\pi\omega/\omega_M)}, & |\omega|\le\omega_M\\[2pt]
     0, & |\omega|>\omega_M
     \end{cases}
     $$

     试求该系统的单位冲激响应 $h(t)$。（8 分）

  4. $2N+1$ 点的 FIR 滤波器的单位冲激响应 $h[n]$ 为如下的二项式序列：

     $$
     h[n]=\begin{cases}
     \dfrac{(-1)^n}{2^{2N} }\,\dfrac{(2N)!}{(2N-n)!\,n!}, & 0\le n\le 2N\\[8pt]
     0, & n<0,\ n>2N
     \end{cases}
     $$

     试求该滤波器的系统函数 $H(z)$ 及其收敛域、频率响应 $\widetilde{H}(\varOmega)$（或 $H(\mathrm{e}^{\mathrm{j}\varOmega})$），并概画出 $N=2$ 时的滤波器幅频特性 $\bigl|\widetilde{H}(\varOmega)\bigr|$（或 $\bigl|H(\mathrm{e}^{\mathrm{j}\varOmega})\bigr|$）和相频特性 $\tilde{\varphi}(\varOmega)$。（8 分）

  5. 某连续时间信号 $x(t)$ 的波形如图 1 所示，试求其拉普拉斯变换 $X(s)$，并概画出它的零、极点分布和收敛域。（8 分）

     <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-01.svg" alt="图 1" /></div>

[2pt]
     图 1

- **二、** 某离散时间因果 LTI 系统如图 2 所示，图中的系统 1 是一个频率响应为 $H_1(\mathrm{e}^{\mathrm{j}\varOmega})$ 的 LTI 系统，且已知 $H_1(\mathrm{e}^{\mathrm{j}\varOmega})=\mathrm{e}^{-\mathrm{j}\varOmega}\cos^2(\varOmega/2)$，试求：（本题共 20 分）

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-02.svg" alt="图 2" /></div>

[2pt]
  图 2

  1. 系统 1 的单位冲激响应 $h_1[n]$，并概画出它的幅频特性和相频特性；（6 分）
  2. 整个系统的系统函数 $H(z)$，并概画出它的单零、极点分布和收敛域；（4 分）
  3. 系统 1 和整个系统分别是什么类型的滤波器（低通、高通、带通，和 FIR 或 IIR 等滤波器）？（4 分）
  4. 对图 2 的整个系统，试画出用相加器、数乘器和单位延时构成的滤波器结构或信号流图，要求其中的数乘器为实数数乘器。（6 分）

- **三、** 如下方程和非零起始条件表示的连续时间因果 LTI 系统，

  $$
  \begin{cases}
  \dfrac{\mathrm{d}^2y(t)}{\mathrm{d}t^2}+3\dfrac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau+x(t)\\[10pt]
  y(0_-)=2,\quad y'(0_-)=-3
  \end{cases}
  $$

  试求当 $x(t)=\mathrm{e}^{-t}u(t)$ 时，系统的零状态响应 $y_{zs}(t)$ 和零输入响应 $y_{z}(t)$，$t\ge0$，以及系统的全响应 $y(t)$，$t\ge0$。（12 分）

- **四、** 某连续时间 LTI 系统如图 3 所示，且已知：$h_1(t)=\dfrac{\sin\omega_M t}{\pi t}=\dfrac{\omega_M}{\pi}\mathrm{Sa}(\omega_M t)$；$H_2(s)=s^{-1}$；系统 3 为微分方程

  $$
  \frac{\mathrm{d}y(t)}{\mathrm{d}t}+\omega_M y(t)=-x(t)
  $$

  表示的因果 LTI 系统；$H_4(\omega)=\mathrm{e}^{-\mathrm{j}\omega T}$，$T=\dfrac{2\pi}{\omega_M}$；$H_5(\omega)=\mathrm{j}\omega$，$0<\alpha<1$。

  <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2001-grad-entrance-fig-03.svg" alt="图 3" /></div>

[2pt]
  图 3

  试求：（本题共 20 分）

  1. 该系统的频率响应 $H(\omega)$，概画出其幅频特性 $|H(\omega)|$ 和相频特性 $\varphi(\omega)$，请注意在图 3 中，$0<\alpha<1$。并写出系统的输入输出信号变换关系。（10 分）
  2. 若输入 $x(t)$ 是带限于 $\omega_M$ 的带限信号，现以不产生混叠的最大抽样间隔 $T_{s\max}$，对系统的输出信号 $y(t)$ 进行抽样，获得样本序列 $y[n]=y(nT_{s\max})$，试问 $y[n]$ 通过什么离散时间滤波器，能获得 $x(t)$ 以同样间隔抽样得到的样本序列 $x[n]=x(nT_{s\max})$？试求出这个离散时间滤波器的差分方程表示，并画出用三种离散时间基本单元构成的滤波器实现结构（10 分）

- **五、** 若你要用 $N$ 点的 FFT 程序计算一个 $2N$ 点的实序列 $x[n]$，$n=0,1,2\cdots2N-1$，的 DFT，一种可行的办法是把 $x[n]$ 构成一个 $N$ 点的复序列 $y[n]$，即

  $$
  y[n]=a[n]+\mathrm{j}b[n],\quad n=0,1,2\cdots N-1
  $$

  其中，$a[n]$ 是 $x[n]$ 的偶数点序列（即 $a[n]=x[2n]$，$n=0,1,2\cdots N-1$），$b[n]$ 是 $x[n]$ 的奇数点序列（即 $b[n]=x[2n+1]$，$n=0,1,2\cdots N-1$）。试写出用 $y[n]$ 的 $N$ 点 DFT 系数 $Y(k)$ 计算 $x[n]$ 的 $2N$ 点 DFT 系数 $X(k)$ 的表达式。（12 分）

说明：请看清题意和题中要求，特别是要求画图的必须概画出波形或函数图形，并注明座标尺度。
