---
title: "2017 年春季学期信号与系统期末试卷及参考解答"
---

# 2017 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2017-spring-final) / [答案](/cs/signals-and-systems/2017-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-final.pdf) · [🗂️ 原合集（第 3-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 8-12,25-27 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

1. 信号 $x(t)$ 的傅里叶频谱为 $X(j\omega)$，那么信号 $x(t)$ 的偶分量 $x_e(t)$、奇分量 $x_o(t)$ 各自的频谱与 $X(j\omega)$ 有什么关系？

   **【解答】** $x(t)$ 的频谱 $X(j\omega)=R(j\omega)+jI(j\omega)$，则 $x(t)$ 偶分量的频谱为 $X(j\omega)$ 的实部 $R(j\omega)$，$x(t)$ 奇分量的频谱为 $X(j\omega)$ 的虚部 $jI(j\omega)$。

   （考点：奇偶虚实性）

2. 信号 $x(t)$ 为实的因果信号且在 $t=0$ 时不包含 $\delta(t)$ 及其导数项，它的傅里叶频谱按实部虚部表示为 $X(j\omega)=R(j\omega)+jI(j\omega)$，请问 $R(j\omega)$、$I(j\omega)$ 各自有何特性？$R(j\omega)$ 与 $I(j\omega)$ 有何联系？

   **【解答】** $R(j\omega)$ 具有偶对称性，$I(j\omega)$ 具有奇对称性；

   该信号的傅里叶频谱具有实部或虚部自满性，即 $R(j\omega)$ 与 $I(j\omega)$ 可以表示成连续希尔伯特变换关系：

   $$
   R(j\omega)=I(j\omega)*\frac{1}{\pi\omega}=\frac{1}{\pi}\int_{-\infty}^{\infty}\frac{I(j\sigma)}{\omega-\sigma}d\sigma,\qquad
   I(j\omega)=-R(j\omega)*\frac{1}{\pi\omega}=-\frac{1}{\pi}\int_{-\infty}^{\infty}\frac{R(j\sigma)}{\omega-\sigma}d\sigma
   $$

   （考点：奇偶虚实性，希尔伯特变换）

3. 微分方程 $y'(t)+2y(t)=x(t)$ 描述一个起始松弛的连续时间系统，试求当输入信号 $x(t)=\cos(2t)$，$-\infty<t<\infty$ 时系统的输出 $y(t)$。

   **【解答】** 根据微分方程得到系统函数 $H(s)=\dfrac{1}{s+2}$。

   利用欧拉公式 $x(t)=\cos(2t)=0.5(e^{j2t}+e^{-j2t})$。

   因为 $e^{s_0t}\xrightarrow{\ H(s)\ }H(s_0)e^{s_0t}$，所以

   $$
   y(t)=0.5[H(j2)e^{j2t}+H(-j2)e^{-j2t}]
   =0.5\Bigl[\frac{1}{2+j2}e^{j2t}+\frac{1}{2-j2}e^{-j2t}\Bigr]
   =\frac{\sqrt{2} }{4}\cos\Bigl(2t-\frac{\pi}{4}\Bigr)
   $$

   （考点：LTI 系统对复指数输入的响应）

4. 信号 $x(t)$ 的傅里叶频谱函数为 $X(j\omega)=-j\operatorname{sgn}(\omega)=\begin{cases}-j, & \omega>0\\ j, & \omega<0\end{cases}$，试求 $x(t)$。

   **【解答】** （6.10.2 节）利用傅里叶变换的对称性质，或者直接根据表 6.3 得到

   $$
   x(t)=\frac{1}{\pi t}
   $$

   根据例题 5.12，

   $$
   F(\omega)=\mathcal{F}\{\operatorname{sgn}(t)\}=\int_0^{\infty}e^{-j\omega t}\mathrm{d}t-\int_{-\infty}^{0}e^{-j\omega t}\mathrm{d}t=\frac{2}{j\omega}
   $$

   对称性质，

   $$
   f(t)\xrightarrow{\ CFT\ }F(\omega),\qquad F(t)\xrightarrow{\ CFT\ }2\pi f(-\omega)
   $$

   所以，

   $$
   \frac{2}{jt}\xrightarrow{\ CFT\ }2\pi\operatorname{sgn}(-\omega)=-2\pi\operatorname{sgn}(\omega)
   $$

   （考点：傅里叶变换的对称性质）

5. 利用傅里叶变换求 $\displaystyle\int_0^{\infty}\cos(\omega t)d\omega$ 的积分值。

   **【解答】** $\delta(t)\xrightarrow{\ CFT\ }1$，

   $$
   \therefore\ \delta(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{j\omega t}d\omega=\frac{1}{2\pi}\int_{-\infty}^{\infty}[\cos\omega t+j\sin\omega t]d\omega\qquad\text{（傅里叶反变换公式）}
   $$

   考虑到 $\cos$ 为偶函数，$\sin$ 为奇函数，所以

   $$
   \int_{-\infty}^{\infty}\sin\omega t\,d\omega=0,\quad
   \frac{1}{2\pi}\int_{-\infty}^{\infty}\cos\omega t\,d\omega=\delta(t)\ \Rightarrow\ \int_0^{\infty}\cos\omega t\,d\omega=\pi\delta(t)
   $$

   （考点：傅里叶反变换）

6. 试画出信号 $x(t)=\dfrac{\sin(\pi t/2)}{\pi t}+\dfrac{\sin(\pi t/2-\pi)}{\pi t-2\pi}$ 的幅度频谱曲线 $|X(\omega)|$ 和相位频谱曲线 $\varphi(\omega)$，并求出对这个信号进行采样的奈奎斯特间隔 $T_s$。

   **【解答】** 记 $x_0(t)=\dfrac{\sin(\pi t/2)}{\pi t}\xrightarrow{\ CFT\ }X_0(\omega)=u(\omega+\pi/2)-u(\omega-\pi/2)$，则有

   $$
   \begin{aligned}
   x(t)=x_0(t)+x_0(t-2)\xrightarrow{\ CFT\ }X(\omega)&=X_0(\omega)+X_0(\omega)\mathrm{e}^{-j2\omega}\\
   &=[u(\omega+\pi/2)-u(\omega-\pi/2)](1+\mathrm{e}^{-j2\omega})\\
   &=[u(\omega+\pi/2)-u(\omega-\pi/2)](\mathrm{e}^{j\omega}+\mathrm{e}^{-j\omega})\mathrm{e}^{-j\omega}\\
   &=2\cos\omega\,\mathrm{e}^{-j\omega}[u(\omega+\pi/2)-u(\omega-\pi/2)]
   \end{aligned}
   $$

   所以，$|X(\omega)|=2\cos\omega[u(\omega+\pi/2)-u(\omega-\pi/2)]$，$\varphi(\omega)=e^{-j\omega}$（原文如此）。

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-02.svg" alt="图 2" /></div>

   非零频谱范围为 $[-\pi/2,\pi/2]$，所以奈奎斯特间隔 $T_s=\pi/\omega_M=\dfrac{\pi}{\pi/2}=2$。

   （考点：时移性质、采样定理）

7. 试求频率响应为 $H(\omega)=\dfrac{\omega^2}{5-\omega^2+2\mathrm{j}\omega}$ 的连续时间因果 LTI 系统的单位阶跃响应 $s(t)$。

   **【解答】** $H(s)=-s^2\big/\bigl(s^2+2s+5\bigr)$，

   $$
   S(s)=\frac{H(s)}{s}=\frac{-s}{s^2+2s+5}=\frac{-(s+1)+1}{(s+1)^2+2^2}
   $$

   由

   $$
   \cos\omega_0t\,u(t)\xrightarrow{\ LT\ }\frac{s}{s^2+\omega_0^2},\qquad \sin\omega_0t\,u(t)\xrightarrow{\ LT\ }\frac{\omega_0}{s^2+\omega_0^2}
   $$

   得到

   $$
   s(t)=0.5e^{-t}\sin 2t\,u(t)-e^{-t}\cos 2t\,u(t)
   $$

   （考点：单位阶跃响应）

8. 已知 $X(z)$ 为序列 $x[n]$ 的 Z 变换，$X(z)=Z\{x[n]\}$。试求以下序列的 Z 变换，要求用 $X(z)$ 表达：1）$x[-n]$；2）$x^*[n]$。

   **【解答】** 

   $$
   \begin{aligned}
   Z\{x[-n]\}&=\sum_{n=-\infty}^{\infty}x[-n]z^{-n}=\sum_{m=-\infty}^{\infty}x[m](z^{-1})^{-m}=X(z^{-1})\\
   Z\{x^*[n]\}&=\sum_{n=-\infty}^{\infty}x^*[n]z^{-n}=\Bigl\{\sum_{n=-\infty}^{\infty}x[n](z^*)^{-n}\Bigr\}^*=X^*(z^*)
   \end{aligned}
   $$

   （考点：Z 变换的对称性质）

9. 已知序列 $x[n]=r^n\sin(\omega_0n)u[n]$，$-\infty<n<+\infty$。求 $x[n]$ 的 Z 变换 $X(z)$，并给出相应的收敛域。

   **【解答】** 

   $$
   x[n]=\frac{1}{2j}(re^{j\omega_0})^nu[n]-\frac{1}{2j}(re^{-j\omega_0})^nu[n]
   $$

   根据 $a^nu[n]\xrightarrow{\ Z\ }\dfrac{1}{1-az^{-1} }$，$|z|>|a|$，

   $$
   X(z)=\frac{1}{2j}\frac{1}{1-re^{j\omega_0}z^{-1} }-\frac{1}{2j}\frac{1}{1-re^{-j\omega_0}z^{-1} }
   =\frac{r(\sin\omega_0)z^{-1} }{1-2r(\cos\omega_0)z^{-1}+r^2z^{-2} },\qquad |z|>r
   $$

   （考点：Z 变换；P236 例 6.11）

10. 试求信号 $x(t)=e^{-\pi t^2}$ 的自相关函数 $R_x(t)$、信号 $x(t)$ 的能量 $E_x$ 及其能量谱密度函数 $\psi_x(\omega)$。可能利用的数学式：$\displaystyle\int_0^{\infty}e^{-(t/\tau)^2}dt=\sqrt{\pi}\tau/2$

    **【解答】** $R_x(t)=x(t)*x^*(-t)=e^{-\pi t^2}*e^{-\pi t^2}$。

    利用高斯变换对

    $$
    e^{-(t/\tau)^2}\xrightarrow{\ CFT\ }\sqrt{\pi}\tau e^{-(\omega\tau/2)^2}\xrightarrow{\ \tau=1/\sqrt{\pi}\ }e^{-\pi t^2}\xrightarrow{\ CFT\ }e^{-\omega^2/4\pi}
    $$

    $$
    R_x(t)=e^{-\pi t^2}*e^{-\pi t^2}\xrightarrow{\ CFT\ }e^{-\omega^2/4\pi}\times e^{-\omega^2/4\pi}=e^{-\omega^2/2\pi}=e^{-(\omega/2)^2(\sqrt{2}/\sqrt{\pi})^2}
    $$

    取 $\tau=\sqrt{2}\big/\sqrt{\pi}$，得到

    $$
    R_x(t)=\frac{1}{\sqrt{2} }e^{-(\sqrt{\pi}t/\sqrt{2})^2}=\frac{1}{\sqrt{2} }e^{-\frac{\pi}{2}t^2}
    $$

    能量 $E_x=R_x(0)=1\big/\sqrt{2}$。

    能量谱密度

    $$
    \varPsi_x(\omega)=|X(\omega)|^2=[e^{-\omega^2/4\pi}]^2=e^{-\omega^2/2\pi}
    $$

    （考点：高斯函数的傅里叶变换，相关定理，能量谱密度）

1. 信号 $x(t)=\displaystyle\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t}$，$0<\alpha<1$ 通过频率响应 $H(\omega)=\begin{cases}1, & |\omega|<W\\ 0, & |\omega|>W\end{cases}$ 的 LTI 系统。试确定 $W$ 值取多大时，才能确保系统输出信号 $y(t)$ 的平均功率至少是输入信号 $x(t)$ 平均功率的 80%。（10分）

   **【解答】** $x(t)$ 的 DFS 为 $a_k=\alpha^{|k|}$，则 $x(t)$ 的功率

   $$
   P_x=\sum_{k=-\infty}^{+\infty}|a_k|^2=\sum_{k=-\infty}^{+\infty}\alpha^{2|k|}=2\sum_{k=0}^{\infty}\alpha^{2k}-1
   =\frac{2}{1-\alpha^2}-1=\frac{1+\alpha^2}{1-\alpha^2},\quad 0<\alpha<1
   $$

   $x(t)$ 的频谱 $X(j\omega)=\displaystyle\sum_{k=-\infty}^{+\infty}2\pi a_k\delta\Bigl(\omega-k\frac{2\pi}{T}\Bigr)$。

   $x(t)$ 通过带宽为 $(-W,W)$ 的理想低通滤波器，则能通过的最大谐波频率为 $N<W\big/\bigl(\frac{2\pi}{T}\bigr)$，输出

   $$
   Y(j\omega)=\sum_{k=-N}^{N}2\pi a_k\delta\Bigl(\omega-k\frac{2\pi}{T}\Bigr)
   $$

   对应 $y(t)$ 的功率

   $$
   P_Y=\sum_{k=-N}^{N}|a_k|^2=\sum_{k=-N}^{N}\alpha^{2|k|}=2\sum_{k=0}^{N}\alpha^{2k}-1
   =2\,\frac{1-\alpha^{2(N+1)} }{1-\alpha^2}-1=\frac{1+\alpha^2-2\alpha^{2(N+1)} }{1-\alpha^2}
   $$

   $$
   \therefore\ \frac{P_Y}{P_x}=\frac{1+\alpha^2-2\alpha^{2(N+1)} }{1+\alpha^2}\geqslant 0.8,\qquad
   N\geqslant\frac{\log(1+\alpha^2)-2\log\alpha-1}{2\log\alpha}
   $$

   取 $N_0$ 为满足条件的最小整数，则 $W>2\pi N_0/T$。

   （考点：帕什瓦尔定理）

2. 已知 $x[n]$ 是周期为 4 的周期序列，对序列 $x[n]$ 在 $0\leqslant n\leqslant 7$ 做 8 点 DFT 运算，得到 DFT 系数为：$X(0)=X(2)=X(4)=X(6)=1$，$X(1)=X(3)=X(5)=X(7)=0$。试求：（共 15分）

   1. 周期序列 $x[n]$，并概画出它的序列图形；（5 分）

      **【解答】** 首先通过 IDFT 求解 $x[n]$，$x[n]=IDFT\{X[k]\}=\dfrac{1}{N}\displaystyle\sum_{k=0}^{N-1}X_ke^{j\frac{2k\pi}{N}n}$，

      $$
      \begin{aligned}
      x[n]&=IDFT\{X[k]\}=\frac{1}{8}\sum_{k=0}^{7}X_ke^{j\frac{2k\pi}{8}n}=\frac{1}{8}[1+e^{j\pi n/2}+(-1)^n+e^{-j\pi n/2}]\\
      &=\frac{1}{8}\Bigl[1+(-1)^n+2\cos\frac{\pi n}{2}\Bigr]
      \end{aligned}
      $$

      计算得到，$x[n]=\begin{cases}0.5, & n=0,4\\ 0, & n\neq 0,4\end{cases}$，$0\leqslant n\leqslant 7$。

      进行周期延拓，得到 $x[n]=\dfrac{1}{2}\displaystyle\sum_{l=-\infty}^{\infty}\delta[n-4l]$。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-03.svg" alt="图 3" /></div>

   2. 该周期序列 $x[n]$ 通过单位冲激响应为 $h[n]=(-1)^n\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}$ 的数字滤波器后的输出 $y[n]$，并概画出它的序列图形。（10 分）

      **【解答】** 

      $$
      h_1[n]=\frac{\sin(\pi n/2)}{\pi n}\xrightarrow{\ \mathrm{DTFT}\ }H_1(\Omega)=\begin{cases}1, & |\Omega|<\pi/2\\ 0, & |\Omega|>\pi/2\end{cases}
      $$

      $$
      h[n]=(-1)^nh_1^2[n]=e^{j\pi n}h_1[n]\times h_1[n]\xrightarrow{\ \mathrm{DTFT}\ }H(\Omega)
      $$

      根据卷积性质，$H(\Omega)=\dfrac{1}{2\pi}H_1(\Omega)*H_1(\Omega)*\delta(\Omega-\pi)$。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-04.svg" alt="图 4" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-05.svg" alt="图 5" /></div>

      根据 DFS 的公式 $X_k=\dfrac{1}{N}\displaystyle\sum_{k=0}^{N-1}x[n]e^{-j\frac{2k\pi}{N}n}$ 计算得到，$X_k=\dfrac{1}{8}$，$k=0,\pm1,\cdots$

      所以，$x[n]$ 的 DTFT 为 $X(\Omega)=\dfrac{\pi}{4}\displaystyle\sum_{k=-\infty}^{\infty}\delta(\Omega-k\pi/2)$，

      $$
      Y(\Omega)=X(\Omega)H(\Omega)=\frac{\pi}{16}\sum_{k=-\infty}^{\infty}\delta\Bigl[\Omega-(2k-1)\frac{\pi}{2}\Bigr]+\frac{\pi}{8}\sum_{k=-\infty}^{\infty}\delta[\Omega-(2k-1)\pi]
      $$

      得到 $Y_0=0$，$Y_1=1/32$，$Y_2=1/16$，$Y_3=1/32$，

      $$
      y[n]=\frac{1}{4}\sum_{k=0}^{3}Y_ke^{j\frac{2k\pi}{4}n}=\frac{1}{16}e^{j\pi n}+\frac{1}{32}[e^{j\pi n/2}+e^{-j\pi n/2}]
      =\frac{1}{16}\Bigl[(-1)^n+2\cos\frac{\pi n}{2}\Bigr]\quad\text{（原文如此）}
      $$

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-06.svg" alt="图 6" /></div>

3. 微分方程 $y''(t)+5y'(t)+6y(t)=x''(t)-3x'(t)+2x(t)$ 所描述的因果连续时间系统的起始条件为 $y(0_-)=1$，$y'(0_-)=-1$。（共 15分）

   1. 试求该微分方程所描述的 LTI 系统的系统函数 $H(s)$，并画出 $H(s)$ 在 $s$ 平面的零极点分布和收敛域；（5 分）

      **【解答】** 系统函数

      $$
      H(s)=\frac{s^2-3s+2}{s^2+5s+6}=\frac{(s-1)(s-2)}{(s+2)(s+3)}
      $$

      因为系统因果，所以收敛域为 $\mathrm{Re}\{s\}>2$（原文如此）。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-07.svg" alt="图 7" /></div>

   2. 画出该 LTI 系统的幅频响应特性曲线；（2 分）

      **【解答】** $H(s)=\dfrac{s-2}{s+2}\,\dfrac{s-1}{s+3}$ 可分为两个一阶系统级联，其中 $H_1(s)=\dfrac{s-2}{s+2}$，$H_2(s)=\dfrac{s-1}{s+3}$。

      系统 1 为全通系统，系统 2 具有高通特性。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-final-with-answers-fig-08.svg" alt="图 8" /></div>

   3. 当输入 $x(t)=e^{-2t}u(t)$ 时，试求系统的零输入响应 $y_{zi}(t)$，$t\geqslant 0$、零状态响应 $y_{zs}(t)$，$t\geqslant 0$。（8 分）

      **【解答】** 两边作单边 Laplace 变换，

      $$
      \begin{aligned}
      &[s^2Y_u(s)-sy(0_-)-y'(0_-)]+5[sY_u(s)-y(0_-)]+6Y_u(s)\\
      &\quad=[s^2X_u(s)-sx(0_-)-x'(0_-)]-3[sX_u(s)-x(0_-)]+2X_u(s)
      \end{aligned}
      $$

      $\because x(t)=e^{-2t}u(t)$，$\therefore x(0_-)=0$，$x'(0_-)=0$。

      所以

      $$
      Y_u(s)=\frac{s^2-3s+2}{s^2+5s+6}X_u(s)+\frac{sy(0_-)+5y(0_-)+y'(0_-)}{s^2+5s+6}
      $$

      零输入响应

      $$
      Y_{uzi}(s)=\frac{s+4}{s^2+5s+6}=\frac{2}{s+2}+\frac{-1}{s+3},\qquad
      y_{zi}(t)=(2e^{-2t}-e^{-3t})u(t)
      $$

      $\because X(s)=\dfrac{1}{s+2}$，$\therefore$ 零状态响应

      $$
      Y_{uzs}(s)=\frac{s^2-3s+2}{s^2+5s+6}\cdot\frac{1}{(s+2)}=\frac{-19}{s+2}+\frac{12}{(s+2)^2}+\frac{20}{s+3}
      $$

      $$
      y_{zs}(t)=(-19e^{-2t}+12te^{-2t}+20e^{-3t})u(t)
      $$
