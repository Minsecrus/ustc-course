---
title: "2004 年硕士研究生入学考试信号与系统试卷"
---

# 2004 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2004-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2004-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2004-grad-entrance/2004-grad-entrance.tex) · [🗂️ 原合集（第 30-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

## 一、试求下列两小题：（共 25 分）

1. 已知单位**阶跃**响应为 $s(t)=tu(t)-2(t-T)u(t-T)+(t-2T)u(t-2T)$ 的连续时间 LTI 系统，试求并**概画**出输入为 $x(t)=(\pi/T)\sin(2\pi t/T)u(t)$ 的输出 $y(t)$。（15 分）

2. 用**递推算法**求如下差分方程表示的离散时间因果 LTI 系统的单位冲激响应 $h[n]$，**至少计算前 4 个序列值**。（10 分）

   $$
   y[n]+\frac{1}{2}y[n-1]-\frac{1}{2}y[n-1]=\sum_{k=0}^{\infty}x[n-k]\quad\text{（原文如此）}
   $$

## 二、试求下列各小题：（每小题 15 分，共 45 分）

1. 已知单位冲激响应为 $h(t)=\dfrac{\sin[\omega_0(t-1)]\sin[2\omega_0(t-1)]}{\pi^2(t-1)^2}$ 的连续时间 LTI 系统，试求它的频率响应 $H(\omega)$，并**概画**出幅频响应 $|H(\omega)|$ 和相频响应 $\varphi(\omega)$。

2. 已知**单位阶跃响应**的拉氏变换为 $S(s)=\dfrac{2}{(s^2+2s+10)(\mathrm{e}^{4s}-1)}$，$\mathrm{Re}\{s\}>0$ 的连续时间 LTI 系统，试求其**单位冲激响应** $h(t)$。

3. 一个长度为 $M$ 点的**数字信号** $x[n]$ **分别通过**两个均为 $L$ 点的 FIR **数字滤波器**（它们的单位冲激响应分别为 $h_1[n]$ 和 $h_2[n]$）的输出分别是 $y_1[n]$ 和 $y_2[n]$，现有一个 $N$ 点 FFT 程序（$N\ge M+L-1$）。试画出**仅用这个 $\bm{N}$ 点 FFT 程序**，高效快速地同时分别计算出 $y_1[n]$ 和 $y_2[n]$ 的**算法框图**，并加以**必要的说明**。（**提示：**数字信号 $x[n]$，以及 $h_1[n]$ 和 $h_2[n]$ 都属于**实序列**）

## 三、（共 25 分）

已知单位冲激响应为 $h(t)=\dfrac{1}{2T}\Big\{\mathrm{Sa}\Big(\dfrac{\pi t}{T}\Big)+2\,\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\dfrac{\pi}{2}\Big)+\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\pi\Big)\Big\}$ 的连续时间 LTI 系统，其中的函数 $\mathrm{Sa}(x)=\dfrac{\sin x}{x}$，试求：

1. 该系统的频率响应 $H(\omega)$，**并概画出它的幅频响应 $\bm{|H(\omega)|}$ 和相频响应** $\varphi(\omega)$，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（15 分）

2. 当系统的输入为 $x(t)=\dfrac{\sin(\pi t/2T)}{\pi t}\sin\Big(\dfrac{2\pi t}{T}\Big)+\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\Big(\frac{\pi}{2T}t+\frac{\pi}{4}\Big)\Big]$ 时，试求统（原文如此）的输出 $y(t)$。（10 分）

## 四、（共 35 分）

某数字滤波器在 Z 平面上只有一个 $2N$ 阶极点 $z=0$ 和一个 $2N$ 阶零点 $z=-1$，并已知该滤波器对常数序列输入具有单位增益。试求：

1. 数字滤波器的系统函数 $H(z)$（应确定常数 $H_0$）及其收敛域；（5 分）

2. 数字滤波器的频率响应 $\tilde H(\Omega)$（或 $H(\mathrm{e}^{\mathrm{j}\Omega})$），并仍以 $N=2$ 为例，**概画出幅频响应** $|\tilde H(\Omega)|$ 和相频响应 $\tilde\varphi(\Omega)$，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（7 分）

3. 数字滤波器的单位冲激响应 $h[n]$，它是 FIR 还是 IIR 滤波器？并以 $N=2$ 为例，概画出 $h[n]$ 的序列图形。（6 分）

4. 仍以 $N=2$ 为例，试分别画出基于**系统函数** $H(z)$ 和**单位冲激响应** $h[n]$ 的、该滤波器的**两种**实现结构（或信号流图）；（10 分）

5. 为了设计频率响应 $\tilde H_1(\Omega)=\tilde H(\Omega-\pi)$ 的**新的**数字滤波器，它又是什么类型（低通、高通、带通、全通、线性相位、FIR 和 IIR 等）滤波器？并仍以 $N=2$ 为例，画出**新滤波器的两种相应的结构**（或信号流图）。（7 分）

## 五、（本题共 20 分）

长途电信网中由于传输线两端负载不匹配，会产生反射现象，若发射信号为 $x_c(t)$，经两端多次反射到接收端的信号 $y_c(t)$ 可以表示如下，其中，$\alpha$ 为信号来回反射一次的衰减，$T_0$ 为来回一次的传输延时。

$$
y_c(t)=\sum_{l=0}^{\infty}\alpha^l x_c(t-lT_0)
$$

1. 试问从 $x_c(t)$ 到 $y_c(t)$ 的系统是否是的 LTI 系统，并写出它的 $h(t)$，什么条件下系统稳定？然后，求出它的**逆系统**的单位冲激响应 $h_I(t)$，此逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 $h_I(t)$ 的方框图。（8 分）

2. 如果 $x_c(t)$ 是带限于 $\omega_M$ 的**带限信号**，即其频谱 $X(\omega)=0$，$|\omega|>\omega_M$，可以用离散时间（数字）信号处理的方法，从 $y_c(t)$ 中恢复出 $x_c(t)$，处理的方框图如下：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-fig-01.svg" alt="图 1" /></div>

   又已知反射延时 $T_0$ 满足 $\pi/\omega_M<T_0<\pi/2\omega_M$（原文如此），若取抽样间隔 $T=T_0/2$，会产生混叠吗？。并试求在 $T=T_0/2$ 时，上图中数字滤波器的单位冲激响应 $h_d[n]$，写出其差分方程表示，画出它用三种离散时间基本单元构成的系统方框图（或信号流图）。（12 分）
