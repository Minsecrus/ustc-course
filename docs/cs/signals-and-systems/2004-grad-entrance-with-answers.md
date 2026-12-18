---
title: "2004 年硕士研究生入学考试信号与系统试卷及参考解答"
---

# 2004 年硕士研究生入学考试信号与系统试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2004-grad-entrance) / [答案](/cs/signals-and-systems/2004-grad-entrance-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance-with-answers.pdf) · [⬇️ 下载 PDF（161 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2004-grad-entrance-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2004-grad-entrance/2004-grad-entrance.tex) · [🗂️ 原合集（第 30-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

## 一、试求下列两小题：（共 25 分）

1. 已知单位**阶跃**响应为 $s(t)=tu(t)-2(t-T)u(t-T)+(t-2T)u(t-2T)$ 的连续时间 LTI 系统，试求并**概画**出输入为 $x(t)=(\pi/T)\sin(2\pi t/T)u(t)$ 的输出 $y(t)$。（15 分）

   **【解答】** 

   $$
   \begin{aligned}
   y(t)&=x(t)*h(t)=\Big[\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\Big]*\frac{\mathrm{d} }{\mathrm{d}t}h(t) \mpts{4}\\
   h(t)&=\frac{\mathrm{d} }{\mathrm{d}t}s(t)=u(t)-2u(t-T)+u(t-2T) \mpts{2}\\
   \frac{\mathrm{d} }{\mathrm{d}t}h(t)&=\delta(t)-2\delta(t-T)+\delta(t-2T) \mpts{1}
   \end{aligned}
   $$

   令

   $$
   \begin{aligned}
   y_0(t)&=\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau=\int_{-\infty}^{t}\frac{\pi}{T}\sin\Big(\frac{2\pi\tau}{T}\Big)u(\tau)\,\mathrm{d}\tau=\Big[\int_{0}^{t}\frac{\pi}{T}\sin\Big(\frac{2\pi\tau}{T}\Big)\,\mathrm{d}\tau\Big]u(t)\\
   &=\frac{1}{2}\Big[1-\cos\Big(\frac{2\pi t}{T}\Big)\Big]u(t) \mpts{4}
   \end{aligned}
   $$

   $y_0(t)$ 的波形如下图 (a) 所示，因此

   $$
   \begin{aligned}
   y(t)&=y_0(t)*\big[\delta(t)-2\delta(t-T)+\delta(t-2T)\big]\\
   &=y_0(t)-2y_0(t-T)+y_0(t-2T) \mpts{2}
   \end{aligned}
   $$

   它的波形如下图 (b) 所示。（2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-02.svg" alt="图 2" /></div>

2. 用**递推算法**求如下差分方程表示的离散时间因果 LTI 系统的单位冲激响应 $h[n]$，**至少计算前 4 个序列值**。（10 分）

   $$
   y[n]+\frac{1}{2}y[n-1]-\frac{1}{2}y[n-1]=\sum_{k=0}^{\infty}x[n-k]\quad\text{（原文如此）}
   $$

   **【解答】** 当输入 $x[n]=\delta[n]$ 时，原方程的右边为 $\displaystyle\sum_{k=0}^{\infty}\delta[n-k]=u[n]$，因此系统的单位冲激响应 $h[n]$ 满足的差分方程为：

   $$
   h[n]+0.5h[n-1]-0.5h[n-2]=u[n]. \mpts{3}
   $$

   由于系统为因果 LTI 系统，故有 $h[n]=0$，$n<0$，只要用后推方程逐推出 $h[n]$，$n\ge 0$ 的各个序列值，后推方程为

   $$
   h[n]=u[n]-0.5h[n-1]+0.5h[n-2] \mpts{3}
   $$

   $$
   \left.\begin{aligned}
   &\text{当}\ n=0 \text{ 时，}& h[0]&=u[0]-0.5h[-1]+0.5h[-2]=1\\
   &n=1 \text{ 时，}& h[1]&=u[1]-0.5h[0]+0.5h[-1]=0.5\\
   &n=2 \text{ 时，}& h[2]&=u[2]-0.5h[1]+0.5h[0]=1.25\\
   &n=3 \text{ 时，}& h[3]&=u[3]-0.5h[2]+0.5h[1]=0.625\\
   &n=4 \text{ 时，}& h[4]&=u[4]-0.5h[3]+0.5h[2]=1.3125\\
   &\quad\vdots & &\quad\vdots
   \end{aligned}\right\}\text{（4分）}
   $$

## 二、试求下列各小题：（每小题 15 分，共 45 分）

1. 已知单位冲激响应为 $h(t)=\dfrac{\sin[\omega_0(t-1)]\sin[2\omega_0(t-1)]}{\pi^2(t-1)^2}$ 的连续时间 LTI 系统，试求它的频率响应 $H(\omega)$，并**概画**出幅频响应 $|H(\omega)|$ 和相频响应 $\varphi(\omega)$。

   **【解答】** 

   $$
   h(t)=h_0(t-1),\qquad h_0(t)=\frac{\sin\omega_0 t}{\pi t}\cdot\frac{\sin 2\omega_0 t}{\pi t} \mpts{2}
   $$

   $H(\omega)=H_0(\omega)\mathrm{e}^{-\mathrm{j}\omega}$，利用频域卷积性质，可求得 $h_0(t)$ 的傅里叶变换，即 $H_0(\omega)=\dfrac{1}{2\pi}H_1(\omega)*H_2(\omega)$，其中

   $$
   H_1(\omega)=\FT\Big\{\frac{\sin\omega_0 t}{\pi t}\Big\}=\begin{cases}1, & |\omega|<\omega_0\\ 0, & |\omega|>\omega_0\end{cases},\qquad
   H_2(\omega)=\FT\Big\{\frac{\sin 2\omega_0 t}{\pi t}\Big\}=\begin{cases}1, & |\omega|<2\omega_0\\ 0, & |\omega|>2\omega_0\end{cases}
   $$

   它们分别为截止频率为 $\omega_0$ 和 $2\omega_0$ 的理想低通滤波器，分别如下图所示。（6分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-03.svg" alt="图 3" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-04.svg" alt="图 4" /></div>

   利用图解法求卷积，可以求得

   $$
   H_0(\omega)=\begin{cases}
   (\omega+3\omega_0)/2\pi, & -3\omega_0\le\omega\le-\omega_0\\
   \omega_0/\pi, & |\omega|<\omega_0\\
   (3\omega_0-\omega)/2\pi, & \omega_0\le\omega\le 3\omega_0\\
   0, & |\omega|>3\omega_0
   \end{cases} \mpts{4}
   $$

   系统的频率响应 $H(\omega)$ 为

   $$
   H(\omega)=\FT\{h(t)\}=\FT\{h_0(t-1)\}=H_0(\omega)\mathrm{e}^{-\mathrm{j}\omega} \mpts{1}
   $$

   故幅频响应 $|H(\omega)|=H_0(\omega)$，相频响应为 $\varphi(\omega)=-\omega$，它们的图形如下图所示。（每图 1 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-05.svg" alt="图 5" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-06.svg" alt="图 6" /></div>

2. 已知**单位阶跃响应**的拉氏变换为 $S(s)=\dfrac{2}{(s^2+2s+10)(\mathrm{e}^{4s}-1)}$，$\mathrm{Re}\{s\}>0$ 的连续时间 LTI 系统，试求其**单位冲激响应** $h(t)$。

   **【解答】** 由于连续时间 LTI 系统的单位冲激响应 $h(t)$ 和其单位阶跃响应的关系为 $h(t)=\dfrac{\mathrm{d} }{\mathrm{d}t}s(t)$，因此系统函数 $H(s)=s\cdot S(s)$，即

   $$
   H(s)=\frac{2s}{(s^2+2s+10)(\mathrm{e}^{4s}-1)},\quad \mathrm{Re}\{s\}>0. \mpts{2}
   $$

   并可改写成

   $$
   H(s)=\frac{2s\,\mathrm{e}^{-4s} }{[(s+1)^2+9](1-\mathrm{e}^{-4s})}=H_0(s)\frac{1}{1-\mathrm{e}^{-4s} }\cdot\mathrm{e}^{-4s} \mpts{2}
   $$

   其中

   $$
   H_0(s)=\frac{2(s+1)-2}{(s+1)^2+3^2}=\frac{2(s+1)}{(s+1)^2+3^2}-\frac{2}{3}\cdot\frac{3}{(s+1)^2+3^2},\quad \mathrm{Re}\{s\}>-1
   $$

   $$
   \begin{aligned}
   h_0(t)&=\LT^{-1}\{H_0(s)\}=2\mathrm{e}^{-t}\cos 3t\,u(t)-\frac{2}{3}\mathrm{e}^{-t}\sin 3t\,u(t) \mpts{3}\\
   &\LT^{-1}\Big\{\frac{1}{1-\mathrm{e}^{-4s} },\ \mathrm{Re}\{s\}>0\Big\}=\sum_{n=0}^{\infty}\delta(t-4n) \mpts{2}\\
   &\LT^{-1}\{\mathrm{e}^{-4s}\}=\delta(t-4) \mpts{1}
   \end{aligned}
   $$

   因此，运用拉氏变换的时域卷积性质，可求得

   $$
   \begin{aligned}
   h(t)&=h_0(t)*\Big[\sum_{n=0}^{\infty}\delta(t-4n)\Big]*\delta(t-4)\\
   &=\sum_{n=0}^{\infty}h_0\big(t-4(n+1)\big)=\sum_{n=1}^{\infty}h_0(t-4n) \mpts{3}
   \end{aligned}
   $$

   其中 $h_0(t)=\mathrm{e}^{-t}\Big[2\cos 3t-\dfrac{2}{3}\sin 3t\Big]u(t)$。

   该系统既因果，又稳定。（2分）

3. 一个长度为 $M$ 点的**数字信号** $x[n]$ **分别通过**两个均为 $L$ 点的 FIR **数字滤波器**（它们的单位冲激响应分别为 $h_1[n]$ 和 $h_2[n]$）的输出分别是 $y_1[n]$ 和 $y_2[n]$，现有一个 $N$ 点 FFT 程序（$N\ge M+L-1$）。试画出**仅用这个 $\bm{N}$ 点 FFT 程序**，高效快速地同时分别计算出 $y_1[n]$ 和 $y_2[n]$ 的**算法框图**，并加以**必要的说明**。（**提示：**数字信号 $x[n]$，以及 $h_1[n]$ 和 $h_2[n]$ 都属于**实序列**）

   **【解答】** 仅用 3 次调用的 $N$ 点 FFT 程序，同时分别计算出实序列卷积 $y_1[n]=x[n]*h_1[n]$ 和 $y_2[n]=x[n]*h_2[n]$ 的算法框图如下：（5分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-07.svg" alt="图 7" /></div>

   该算法说明如下：

    1 首先用补零的方法把 $x[n]$、$h_1[n]$ 和 $h_2[n]$ 构造成 3 个 $N$ 点实序列，即

   $$
   \begin{aligned}
   x_0[n]&=\begin{cases}x[n], & n=0,1,\cdots,M-1\\ 0, & n=M,M+1,\cdots,N-1\end{cases} &&\xleftrightarrow{\ N\text{ 点 DFT}\ } X_0(k)\\
   \hat h_1[n]&=\begin{cases}h_1[n], & n=0,1,\cdots,L-1\\ 0, & n=L,L+1,\cdots,N-1\end{cases} &&\xleftrightarrow{\ N\text{ 点 DFT}\ } \hat H_1(k)\\
   \hat h_2[n]&=\begin{cases}h_2[n], & n=0,1,\cdots,L-1\\ 0, & n=L,L+1,\cdots,N-1\end{cases} &&\xleftrightarrow{\ N\text{ 点 DFT}\ } \hat H_2(k)
   \end{aligned}
   $$

   再把两个 $N$ 点实序列 $\hat h_1[n]$ 和 $\hat h_2[n]$ 分别作为实部和虚部，构成一个 $N$ 点复序列 $g[n]$，即

   $$
   g[n]=\hat h_1[n]+\mathrm{j}\,\hat h_2[n]\ \xleftrightarrow{\ N\text{ 点 DFT}\ }\ G(k)=\hat H_1(k)+\mathrm{j}\,\hat H_2(k) \mpts{2}
   $$

    2 然后，分别用 $N$ 点 FFT 程序计算 $x_0[n]$ 和 $g[n]$ 的 $N$ 点 DFT $X_0(k)$ 和 $G(k)$，这两个 $N$ 点 DFT 相乘得到 $Y_0(k)$，即

   $$
   Y_0(k)=X_0(k)G(k)=X_0(k)\hat H_1(k)+\mathrm{j}\,X_0(k)\hat H_2(k)
   $$

   再根据 DFT 的正反变换公式，则有

   $$
   y_0[n]=\mathrm{IDFT}\{Y_0(k)\}=\mathrm{DFT}\Big\{\frac{1}{N}Y_0^{*}(k)\Big\}
   $$

   可以用 $N$ 点 DFT 程序计算 $Y_0(k)$ 的 $N$ 点 IDFT $y_0[n]$。（4分）

    3

   $$
   \begin{aligned}
   y_0[n]&=\mathrm{IDFT}\{Y_0(k)\}=\mathrm{IDFT}\big\{X_0(k)\hat H_1(k)+\mathrm{j}\,X_0(k)\hat H_2(k)\big\}\\
   &=x_0[n]*\hat h_1[n]+\mathrm{j}\,x_0[n]*\hat h_2[n]\\
   &=y_1[n]+\mathrm{j}\,y_2[n].
   \end{aligned}
   $$

   由于 $x_0[n]$，$\hat h_1[n]$ 和 $\hat h_2[n]$ 分别是 $M$ 点序列 $x[n]$ 和 $L$ 点序列 $h_1[n]$ 与 $h_2[n]$ 补零加长的序列，且 $N\ge M+L-1$，因此，上述计算出的 $y_0[n]$ 的实部 $y_1[n]$ 和虚部 $y_2[n]$ 正是 $x[n]*h_1[n]$ 和 $x[n]*h_2[n]$。因此只要对 $y_0[n]$ 取实部和虚部，分别可得到 $x[n]*h_1[n]$ 和 $x[n]*h_2[n]$，即

   $$
   y_1[n]=\mathrm{Re}\{y_0[n]\},\qquad y_2[n]=\mathrm{Im}\{y_0[n]\} \mpts{4}
   $$

## 三、（共 25 分）

已知单位冲激响应为 $h(t)=\dfrac{1}{2T}\Big\{\mathrm{Sa}\Big(\dfrac{\pi t}{T}\Big)+2\,\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\dfrac{\pi}{2}\Big)+\mathrm{Sa}\Big(\dfrac{\pi t}{T}-\pi\Big)\Big\}$ 的连续时间 LTI 系统，其中的函数 $\mathrm{Sa}(x)=\dfrac{\sin x}{x}$，试求：

1. 该系统的频率响应 $H(\omega)$，**并概画出它的幅频响应 $\bm{|H(\omega)|}$ 和相频响应** $\varphi(\omega)$，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（15 分）

   **【解答】** $h(t)$ 可以写成

   $$
   h(t)=\frac{1}{2T}\mathrm{Sa}\Big(\frac{\pi}{T}t\Big)*\Big[\delta(t)+2\delta\Big(t-\frac{T}{2}\Big)+\delta(t-T)\Big] \mpts{3}
   $$

   由于

   $$
   \frac{1}{T}\mathrm{Sa}\Big(\frac{\pi}{T}t\Big)\ \xleftrightarrow{\ \FT\ }\ H_{\mathrm{LP} }(\omega)=\begin{cases}1, & |\omega|<\pi/T\\ 0, & |\omega|>\pi/T\end{cases} \mpts{2}
   $$

   利用傅里叶变换的时域卷积性质，可以得到该连续时间 LTI 系统的频率响应 $H(\omega)$

   $$
   \begin{aligned}
   H(\omega)&=\frac{1}{2}H_{\mathrm{LP} }(\omega)\Big[1+2\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2} }+\mathrm{e}^{-\mathrm{j}\omega T}\Big]\\
   &=\frac{1}{2}H_{\mathrm{LP} }(\omega)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2} }\Big[\mathrm{e}^{\mathrm{j}\frac{\omega T}{2} }+\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2} }\Big]^2\quad\text{（原文如此）}\\
   &=\frac{1}{2}(1+\cos\omega T)H_{\mathrm{LP} }(\omega)\mathrm{e}^{-\mathrm{j}\frac{\omega T}{2} } \mpts{5}
   \end{aligned}
   $$

   因此，有

   $$
   \left.\begin{aligned}
   &|H(\omega)|=\begin{cases}\dfrac{1+\cos\omega T}{2}, & |\omega|<\pi/T\\[1ex] 0, & |\omega|>\pi/T\end{cases}\\
   &\varphi(\omega)=-\frac{\omega T}{2}
   \end{aligned}\right\}\text{（1分）}
   $$

   幅频响应 $|H(\omega)|$ 和相频响应 $\varphi(\omega)$ 的图形如下图所示（每图 1 分），它是一个具有线性相位的升余弦低通滤波器。（2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-08.svg" alt="图 8" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-09.svg" alt="图 9" /></div>

2. 当系统的输入为 $x(t)=\dfrac{\sin(\pi t/2T)}{\pi t}\sin\Big(\dfrac{2\pi t}{T}\Big)+\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\Big(\frac{\pi}{2T}t+\frac{\pi}{4}\Big)\Big]$ 时，试求统（原文如此）的输出 $y(t)$。（10 分）

   **【解答】** 输入 $x(t)$ 可以看成有两部分之和，即 $x(t)=x_1(t)+x_2(t)$。（1分）

   其中 $x_1(t)=x_0(t)\sin\Big(\dfrac{2\pi}{T}t\Big)$。由于

   $$
   x_0(t)=\frac{\sin\big(\frac{\pi}{2T}t\big)}{\pi t}\ \xleftrightarrow{\ \FT\ }\ X_0(\omega)=\begin{cases}1, & |\omega|<\pi/2T\\ 0, & |\omega|>\pi/2T\end{cases}
   $$

   故 $x_1(t)$ 是带限于 $(\pi/2T)$ 的矩形频谱信号 $x_0(t)$ 的正弦调制信号，正弦载波频率为 $\dfrac{2\pi}{T}$，它的频谱为：

   $$
   X_1(\omega)=\FT\{x_1(t)\}=\frac{\mathrm{j} }{2}\Big[X_0\Big(\omega+\frac{2\pi}{T}\Big)-X_0\Big(\omega-\frac{2\pi}{T}\Big)\Big].
   $$

   由此 $x_1(t)$ 通过滤波器的输出频谱 $Y_1(\omega)=X_1(\omega)H(\omega)=0$。故 $x_1(t)$ 通过滤波器的输出 $y_1(t)=0$。（4分）

   $x(t)$ 中的第 2 部分 $x_2(t)=\displaystyle\sum_{k=0}^{\infty}2^{-k}\cos\Big[k\frac{\pi}{2T}t+\frac{k\pi}{4}\Big]$，这是一个实周期信号的三角级数展开，基波频率 $\omega_0=\pi/2T$。由于滤波器的频率响应在 $k\dfrac{\pi}{2T}$ 处为：

   $$
   H\Big(k\frac{\pi}{2T}\Big)=\begin{cases}1, & k=0\\ \frac{1}{2}\mathrm{e}^{-\mathrm{j}\frac{\pi}{4} }, & k=1\\ 0, & k\ge 2\end{cases}
   $$

   因此只有 $x_2(t)$ 中的直流分量和基波分量可以通过该滤波器，二次及二次以上的谐波均被抑制，故 $x_2(t)$ 通过滤波器的那部分输出为

   $$
   y_2(t)=1+\frac{1}{4}\cos\Big[\frac{\pi}{2T}t\Big] \mpts{4}
   $$

   最后，$x(t)$ 通过系统的输出为

   $$
   y(t)=y_1(t)+y_2(t)=1+\frac{1}{4}\cos\Big(\frac{\pi}{2T}t\Big) \mpts{1}
   $$

## 四、（共 35 分）

某数字滤波器在 Z 平面上只有一个 $2N$ 阶极点 $z=0$ 和一个 $2N$ 阶零点 $z=-1$，并已知该滤波器对常数序列输入具有单位增益。试求：

1. 数字滤波器的系统函数 $H(z)$（应确定常数 $H_0$）及其收敛域；（5 分）

   **【解答】** 根据数字滤波器的零、极点分布，其系统函数为

   $$
   H(z)=H_0(1+z^{-1})^{2N},\quad |z|>0. \mpts{4}
   $$

   由于滤波器对常数输入的增益为 1，即 $H(z)\big|_{z=1}=1$，故 $H_0=\dfrac{1}{2^{2N} }$，因此有

   $$
   H(z)=\frac{1}{2^{2N} }(1+z^{-1})^{2N},\quad |z|>0. \mpts{1}
   $$

2. 数字滤波器的频率响应 $\tilde H(\Omega)$（或 $H(\mathrm{e}^{\mathrm{j}\Omega})$），并仍以 $N=2$ 为例，**概画出幅频响应** $|\tilde H(\Omega)|$ 和相频响应 $\tilde\varphi(\Omega)$，它是什么类型（低通、高通、带通、全通、线性相位等）滤波器？（7 分）

   **【解答】** 

   $$
   \begin{aligned}
   \tilde H(\Omega)&=H(z)\big|_{z=\mathrm{e}^{\mathrm{j}\Omega} }=\frac{1}{2^{2N} }(1+\mathrm{e}^{-\mathrm{j}\Omega})^{2N}\\
   &=\Big[\cos\frac{\Omega}{2}\Big]^{2N}\mathrm{e}^{-\mathrm{j}N\Omega} \mpts{3}
   \end{aligned}
   $$

   $$
   \left.\begin{aligned}
   &\text{当}\ N=2 \text{ 时，}\ \tilde H(\Omega)=\Big[\cos\frac{\Omega}{2}\Big]^4\mathrm{e}^{-\mathrm{j}2\Omega}\\
   &\text{幅频响应 } |\tilde H(\Omega)|=\Big[\cos\frac{\Omega}{2}\Big]^4\\
   &\text{相频响应为 } \tilde\varphi(\Omega)=-2\Omega
   \end{aligned}\right\}\text{（1分）}
   $$

   它们的图形如下图所示（每图 1 分）。可见该数字滤波器是线性相位的低通滤波器。（1分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-10.svg" alt="图 10" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-11.svg" alt="图 11" /></div>

3. 数字滤波器的单位冲激响应 $h[n]$，它是 FIR 还是 IIR 滤波器？并以 $N=2$ 为例，概画出 $h[n]$ 的序列图形。（6 分）

   **【解答】** 

   $$
   \begin{aligned}
   h[n]&=\ZT^{-1}\{H(z)\}=\ZT^{-1}\Big\{\frac{(1+z^{-1})^{2N} }{2^{2N} },\ |z|>0\Big\}\\
   &=\ZT^{-1}\Big\{\sum_{k=0}^{2N}\frac{(2N)!}{k!\,(2N-k)!}z^{-k},\ |z|>0\Big\}\frac{1}{2^{2N} }\\
   &=\sum_{k=0}^{2N}\frac{1}{2^{2N} }\frac{(2N)!}{k!\,(2N-k)!}\delta[n-k]. \mpts{4}
   \end{aligned}
   $$

   这是一个 $(2N+1)$ 点的二项式系数序列，它是 FIR 数字滤波器。当 $N=2$ 时，

   $$
   h[n]=\frac{1}{16}\big(\delta[n]+4\delta[n-1]+6\delta[n-2]+4\delta[n-3]+\delta[n-4]\big) \mpts{1}
   $$

   序列图形如下图所示。（1分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-12.svg" alt="图 12" /></div>

4. 仍以 $N=2$ 为例，试分别画出基于**系统函数** $H(z)$ 和**单位冲激响应** $h[n]$ 的、该滤波器的**两种**实现结构（或信号流图）；（10 分）

   **【解答】** 当 $N=2$ 时，基于系统函数的数字滤波器的级联实现结构为（其中 [baseline=-0.6ex,&gt;=stealth]{[-&gt;](0,0)--(0.3,0);[dly,minimum width=0.6cm,minimum height=0.4cm] at (0.6,0){$z^{-1}$};[-&gt;](0.9,0)--(1.2,0);} 为单位延时单元）（5分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-13.svg" alt="图 13" /></div>

   基于单位冲激响应 $h[n]$ 的 FIR 滤波器直接实现结构为：（5分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-14.svg" alt="图 14" /></div>

5. 为了设计频率响应 $\tilde H_1(\Omega)=\tilde H(\Omega-\pi)$ 的**新的**数字滤波器，它又是什么类型（低通、高通、带通、全通、线性相位、FIR 和 IIR 等）滤波器？并仍以 $N=2$ 为例，画出**新滤波器的两种相应的结构**（或信号流图）。（7 分）

   **【解答】** 新滤波器

   $$
   \tilde H_1(\Omega)=\tilde H(\Omega-\pi)=\frac{1}{2^{2N} }(1-\mathrm{e}^{-\mathrm{j}\Omega})^{2N} \mpts{1}
   $$

   其系统函数为

   $$
   H_1(z)=\frac{1}{2^{2N} }(1-z^{-1})^{2N}. \mpts{1}
   $$

   单位冲激响应为

   $$
   h_1[n]=\sum_{k=0}^{2N}(-1)^k\frac{1}{2^{2N} }\frac{(2N)!}{k!\,(2N-k)!}\delta[n-k]. \mpts{1}
   $$

   因此，当 $N=2$ 时的两种结构分别为：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-15.svg" alt="图 15" /></div>

   （2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-16.svg" alt="图 16" /></div>

   （2分）

## 五、（本题共 20 分）

长途电信网中由于传输线两端负载不匹配，会产生反射现象，若发射信号为 $x_c(t)$，经两端多次反射到接收端的信号 $y_c(t)$ 可以表示如下，其中，$\alpha$ 为信号来回反射一次的衰减，$T_0$ 为来回一次的传输延时。

$$
y_c(t)=\sum_{l=0}^{\infty}\alpha^l x_c(t-lT_0)
$$

1. 试问从 $x_c(t)$ 到 $y_c(t)$ 的系统是否是的 LTI 系统，并写出它的 $h(t)$，什么条件下系统稳定？然后，求出它的**逆系统**的单位冲激响应 $h_I(t)$，此逆系统因果、稳定吗？并画出用连续时间相加器、数乘器和纯延时器构成 $h_I(t)$ 的方框图。（8 分）

   **【解答】** 接收端信号 $y_c(t)$ 可写成

   $$
   \left.\begin{aligned}
   &y_c(t)=x_c(t)*\Big[\sum_{l=0}^{\infty}\alpha^l\delta(t-lT_0)\Big]\\
   &\text{故它是一个单位冲激响应 } h(t)=\sum_{l=0}^{\infty}\alpha^l\delta(t-lT_0) \text{ 的因果 LTI 系统，}\\
   &\text{系统稳定的条件为 } |\alpha|<1.
   \end{aligned}\right\}\text{（3分）}
   $$

   其系统函数

   $$
   H(s)=\LT\{h(t)\}=\sum_{l=0}^{\infty}\big(\alpha\mathrm{e}^{-sT_0}\big)^l=\frac{1}{1-\alpha\mathrm{e}^{-sT_0} }\qquad\text{（\textcolor{red}{[原卷字迹不清：此处分值已涂改]}）}
   $$

   它的逆系统的系统函数为

   $$
   H_I(s)=\frac{1}{H(s)}=1-\alpha\mathrm{e}^{-sT_0} \mpts{2}
   $$

   此逆系统既因果，又稳定。逆系统的单位冲激响应为

   $$
   h_I(t)=\delta(t)-\alpha\delta(t-T_0) \mpts{1}
   $$

   其方框图实现如下图所示。（2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-17.svg" alt="图 17" /></div>

2. 如果 $x_c(t)$ 是带限于 $\omega_M$ 的**带限信号**，即其频谱 $X(\omega)=0$，$|\omega|>\omega_M$，可以用离散时间（数字）信号处理的方法，从 $y_c(t)$ 中恢复出 $x_c(t)$，处理的方框图如下：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-18.svg" alt="图 18" /></div>

   又已知反射延时 $T_0$ 满足 $\pi/\omega_M<T_0<\pi/2\omega_M$（原文如此），若取抽样间隔 $T=T_0/2$，会产生混叠吗？。并试求在 $T=T_0/2$ 时，上图中数字滤波器的单位冲激响应 $h_d[n]$，写出其差分方程表示，画出它用三种离散时间基本单元构成的系统方框图（或信号流图）。（12 分）

   **【解答】** 由于 $x_c(t)$ 是带限于 $\omega_M$ 的带限信号，且 $\dfrac{\pi}{\omega_M}<T_0<\dfrac{2\pi}{\omega_M}$，故题图中的抽样间隔选 $T=T_0/2$ 满足不产生混叠的条件 $T\le\dfrac{\pi}{\omega}$。（1分）

   抽样信号

   $$
   \begin{aligned}
   y_p(t)&=y_c(t)\cdot\sum_{n=-\infty}^{\infty}\delta(t-nT)=\sum_{n=-\infty}^{\infty}y_c(nT)\delta(t-nT)\\
   &=\sum_{n=-\infty}^{\infty}\Big\{\sum_{l=0}^{\infty}\alpha^l x_c[(n-2l)T]\Big\}\delta(t-nT)
   \end{aligned}
   $$

   转换成的离散时间序列

   $$
   y[n]=y_c(nT)=\sum_{l=0}^{\infty}\alpha^l x_c[(n-2l)\text{\textcolor{red}{[原卷字迹不清]} }] \mpts{3}
   $$

   为使题图中最后的输出恢复成 $x_c(t)$，则理想内插滤波器 $H_L(\omega)$ 的输入应为 $x_p(t)=\displaystyle\sum_{n=-\infty}^{\infty}x_c(nT)\delta(t-nT)$，故序列/冲激串转换器前的离散时间系统的输出应为

   $$
   x[n]=x_c(nT) \mpts{2}
   $$

   因此，离散时间系统的系统函数 $H_d(z)$ 应为

   $$
   H_d(z)=\frac{X(z)}{Y(z)}=\frac{X(z)}{\ZT\Big\{\sum\limits_{l=0}^{\infty}(\alpha z^{-2})^l\Big\} }=\frac{X(z)}{X(z)\big/(1-\alpha z^{-2})}=1-\alpha z^{-2} \mpts{2}
   $$

   $$
   h_d[n]=\ZT^{-1}\{H_d(z)\}=\ZT^{-1}\{1-\alpha z^{-2}\}=\delta[n]-\alpha\delta[n-2] \mpts{1}
   $$

   其差分方程表示为

   $$
   x[n]=y[n]-\alpha y[n-2] \mpts{1}
   $$

   其中 $y[n]$ 是离散时间系统的输入，$x[n]$ 为输出。它的三种基本单元构成的实现结构如下图所示。（2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2004-grad-entrance-with-answers-fig-19.svg" alt="图 19" /></div>
