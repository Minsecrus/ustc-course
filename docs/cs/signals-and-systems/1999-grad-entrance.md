---
title: "1999 年硕士研究生入学考试信号与系统试卷"
---

# 1999 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/1999-grad-entrance.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/1999-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/1999-grad-entrance/1999-grad-entrance.tex) · [🗂️ 原合集（第 7-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

1. 本题包含五个小题，每小题 8 分，共 40 分。

   1. 试求如下连续时间信号 $x(t)$ 的频谱 $X(\omega)$，并概画出 $X(\omega)$ 的函数图形。

      $$
      x(t)=\begin{cases}(1-|t|)\,\mathrm{e}^{-\mathrm{j}(\pi/2)}\left[\sin 5\pi t+\mathrm{j}\cos 5\pi t\right], & |t|\le 1\\ 0, & |t|>1\end{cases}
      $$

   2. 已知离散时间序列 $x[n]$ 的频谱 $X(\mathrm{e}^{\mathrm{j}\Omega})$ 为

      $$
      X(\mathrm{e}^{\mathrm{j}\Omega})=\frac{\pi}{8}\sum_{k=-\infty}^{\infty}\frac{\sin[7k(\pi/16)]}{\sin[k(\pi/16)]}\,\mathrm{e}^{-\mathrm{j}3(\pi/8)}\,\delta\!\left(\Omega-k\frac{\pi}{8}\right)
      $$

      试问 $x[n]$ 是什么信号？若是是（原文如此）能量信号，试计算其能量；若是功率受限信号，则计算其平均功率。
   3. 试概画出如下连续时间信号 $x(t)$ 的波形，并求其双边拉普拉斯变换及其收敛域。

      $$
      x(t)=\sum_{n=0}^{\infty}\left(1-e^{-2(t-n)}\right)\left[u(t-n)-u(t-n-1)\right]
      $$

   4. 试求如下 Z 变换的反 Z 变换：

      $$
      X(z)=\ln\left(\frac{1-z^{-1} }{1-az^{-1} }\right),\qquad |z|>1>|a|
      $$

   5. 某连续时间 LTI 系统的 $h(t)$ 如右图所示，试求当输入 $x(t)=\pi[\delta(t)-\pi\sin\pi t\,u(t)]$ 时，系统的输出 $y(t)$，并概画出其波形。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-01.svg" alt="图 1" /></div>

2. 对于如下方程表示的连续时间因果 LTI 系统，试求：

   $$
   \frac{\mathrm{d}y(t)}{\mathrm{d}t}+2y(t)=\int_{-\infty}^{t}e^{-2(t-\tau)}\left[\frac{\mathrm{d}^2x(\tau)}{\mathrm{d}\tau^2}+2\frac{\mathrm{d}x(\tau)}{\mathrm{d}\tau}+x(\tau)\right]\mathrm{d}\tau
   $$

   1. 该系统的系统函数 $H(s)$，并概画出其零、极点图和收敛域；（6 分）
   2. 试求并概画出该系统的单位冲激响应 $h(t)$；（4 分）
   3. 若系统稳定，概画出其幅频响应和相频响应。它是什么滤波器？（4 分）
   4. 以级联结构形式、用连续时间积分器、相加器和数乘器实现该系统，画出其方框图或信号流图。（6 分）

3. 设一个连续时间能量信号 $x(t)$，通过单位冲激响应为 $h(t)$ 的稳定连续时间 LTI 系统，得到输出是 $y(t)$。假设连续时间稳定 LTI 系统的延迟时间 $t_h$ 定义为 $t_h=t_y-t_x$。其中：$t_y$ 和 $t_x$ 分别为该系统的输入和输出能量信号的时域分布重心，即

   $$
   t_x=\int_{-\infty}^{\infty}tx(t)\,\mathrm{d}t\Big/\int_{-\infty}^{\infty}x(t)\,\mathrm{d}t
   \qquad\text{和}\qquad
   t_y=\int_{-\infty}^{\infty}ty(t)\,\mathrm{d}t\Big/\int_{-\infty}^{\infty}y(t)\,\mathrm{d}t
   $$

   可以证明，上述定义的系统延时时间与输入信号无关，仅与系统有关。试求出用 $h(t)$ 表示系统延时时间 $t_h$ 的表达式。（本题 10分）

4. 离散时间 $90^\circ$ 移相器的频率响应 $H(\mathrm{e}^{\mathrm{j}\Omega})$ 在主值区间 $(-\pi,\pi)$ 内为

   $$
   H(\mathrm{e}^{\mathrm{j}\Omega})=-\mathrm{j}\operatorname{sgn}(\Omega),\qquad -\pi<\Omega<\pi
   $$

   1. 试画出其幅频响应 $|H(\mathrm{e}^{\mathrm{j}\Omega})|$ 和相频响应 $\varphi(\Omega)$；（2 分）
   2. 试求并概画出其单位冲激响应 $h[n]$，并确定该系统是否因果？是否稳定？（5 分）
   3. 现用一个矩形加窗的 $2N+1$ 因果数字滤波器 $h_d[n]$ 来逼近 $90^\circ$ 移相器，即

      $$
      h_d[n]=\begin{cases}h[n-N], & 0\le n\le 2N\\ 0, & n<0,\ n>2N\end{cases}
      $$

      试概画出数字滤波器的频率响应 $H_d(\mathrm{e}^{\mathrm{j}\Omega})$，并讨论参数 $N$ 和窗形状对逼近的 $90^\circ$ 移相器性能的影响。（8 分）

5. 长途电信网中信号传输常有反射现象，若反射信号为 $x_c(t)$，经两端多次反射到接收端的信号为

   $$
   s_c(t)=\sum_{l=0}^{\infty}\alpha^{l}x_c(t-lT_0)
   $$

   其中：信号来回反射一次的衰减为 $\alpha$，延时为 $T_0$。

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-02.svg" alt="图 2" /></div>

   1. 试问从 $x_c(t)$ 到 $s_c(t)$ 的系统是否是的 LTI 系统，若是，试写出它的 $h(t)$，它因果稳定码（原文如此）？然后求出它的逆系统的单位冲激响应 $h_1(t)$，这个逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 $h(t)$ 和 $h_1(t)$ 的方框图。如果该逆系统能够实现，让接收信号 $s_c(t)$ 通过它，就能恢复出 $x_c(t)$。但这个逆系统实际实现时有什么困难？（7 分）
   2. 如果 $x_c(t)$ 是带限于 $\omega_M$ 的带限信号，即其频谱 $X_c(\omega)=0$，$|\omega|>\omega_M$，可以用离散时间（数字）信号处理的方法，从 $s_c(t)$ 中恢复出 $x_c(t)$，处理的方框图如下：

      !{

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/1999-grad-entrance-fig-03.svg" alt="图 3" /></div>

      }

      若已知反射延时 $T_0$ 满足：$\pi/\omega_M<T_0<\pi/2\omega_M$，取抽样间隔 $T=T_0/2$。试求上图中数字滤波器的单位冲激响应 $h_d[n]$，写出其差分方程表示，并画出它用三种离散时间基本单元构成的系统方框图或信号流图。（8 分）

说明：请看清题意和题中要求，特别是要求画图的必须画出波形或函数图形。
