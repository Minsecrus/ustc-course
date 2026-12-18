---
title: "2018 年春季学期信号与系统期末试卷及参考解答"
---

# 2018 年春季学期信号与系统期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2018-spring-final) / [答案](/cs/signals-and-systems/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（107 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-final-2.pdf) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集（第 13-16,28-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

1. 计算以下问题：（每小题 6 分，共 60 分）

   1. 求信号 $x(t)=e^{-2t}u(t)+e^{-3t+1}\delta(t)$ 通过微分器的输出信号 $y(t)$。

      **【解答】** 由冲激函数的筛分性质，$x(t)=e^{-2t}u(t)+e\,\delta(t)$，故

      $$
      y(t)=x'(t)=-2e^{-2t}u(t)+\delta(t)+e\,\delta'(t).
      $$

   2. 对于长度为 $N$ 的有限长序列 $x[n]$，$n=0,1,2,\cdots,N-1$，试问对 $x[n]$ 进行 $N$ 点 DFT 运算所得到的序列 $X(k)$ 与 $x[n]$ 的傅里叶频谱 $X(e^{j\Omega})$ 有何关系？对该序列 $x[n]$ 以周期 $N$ 左右无限延拓构成周期序列 $\tilde{x}[n]$，试问 $\tilde{x}[n]$ 的傅里叶级数系数 $F_k$ 与 $X(k)$ 有何关系？

      **【解答】** 参考教材 P181（第五章，DFT 与 DFS 和 DTFT 的关系）：

      $$
      X(k)=X(e^{j\Omega})\Big|_{\Omega=k\frac{2\pi}{N} },\qquad X(k)=NF_k
      $$

      （习题课讲解中第二式写作 $X[k]=NF_k\,r_N[k]$。）

   3. 试求图 1.3 所示的半波正弦脉冲信号 $x(t)$ 的拉普拉斯变换和傅里叶变换。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-01.svg" alt="图 1" /></div>

      图 1.3

      **【解答】** 

      $$
      x(t)=\sin(\pi t)u(t)-\sin(\pi t)u(t-1)=\sin(\pi t)u(t)*[\delta(t)+\delta(t-1)]
      $$

      $$
      \mathscr{L}\{x(t)\}=\frac{\pi}{s^2+\pi^2}\left(1+e^{-s}\right),\qquad
      \mathscr{F}\{x(t)\}=\frac{\pi}{\pi^2-\omega^2}\left(1+e^{-j\omega}\right).
      $$

   4. 对信号 $x(t)=[\sin(5\pi t)/(\pi t)]^2$ 进行采样的奈奎斯特频率 $\omega_s$ 和奈奎斯特间隔 $T_s$ 分别是多少？

      **【解答】** 法  1：

      $$
      x(t)=\frac{1-\cos(10\pi t)}{2\pi^2t^2}\ \Rightarrow\ \omega_M=10\pi\ \Rightarrow\ \omega_s=2\omega_M=20\pi,\quad T_s=\frac{2\pi}{20\pi}=\frac{1}{10}.
      $$

      法  2：$x(t)=\left[\dfrac{5\pi}{\pi}\Sa(5\pi t)\right]^2$。记 $F(\omega)=\mathscr{F}\left\{\dfrac{5\pi}{\pi}\Sa(5\pi t)\right\}=u(\omega+5\pi)-u(\omega-5\pi)$，则

      $$
      \begin{aligned}
      X(\omega)=\frac{1}{2\pi}F(\omega)*F(\omega)=\frac{1}{2\pi}\big\{&(\omega+10\pi)[u(\omega+10\pi)-u(\omega)]\\
      &+(-\omega+10\pi)[u(\omega)-u(\omega-10\pi)]\big\}
      \end{aligned}
      $$

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-02.svg" alt="图 2" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-03.svg" alt="图 3" /></div>

      $\omega_M=10\pi\Rightarrow\omega_s$，$T_s$ 易求。

   5. 试求升余弦脉冲信号 $x(t)=\begin{cases}\dfrac{1}{2\tau}\left[1+\cos\left(\dfrac{\pi}{\tau}t\right)\right], & |t|<\tau\\[2mm] 0, & |t|>\tau\end{cases}$ 的频谱。

      **【解答】** 记 $R_{2\tau}(t)=\begin{cases}1, & |t|<\tau\\ 0, & |t|>\tau\end{cases}$，则 $x(t)=\dfrac{1}{2\tau}\left[1+\cos\left(\dfrac{\pi}{\tau}t\right)\right]\cdot R_{2\tau}(t)$。

      $$
      \mathscr{F}\left\{\frac{1}{2\tau}\left[1+\cos\left(\frac{\pi}{\tau}t\right)\right]\right\}=\frac{1}{2\tau}\left[2\pi\delta(\omega)+\pi\delta\left(\omega-\frac{\pi}{\tau}\right)+\pi\delta\left(\omega+\frac{\pi}{\tau}\right)\right],
      $$

      $$
      \mathscr{F}\{R_{2\tau}(t)\}=2\tau\Sa(\omega\tau)
      $$

      $$
      \begin{aligned}
      X(\omega)&=\frac{1}{2\pi}\,2\tau\Sa(\omega\tau)*\frac{1}{2\tau}\left[2\pi\delta(\omega)+\pi\delta\left(\omega-\frac{\pi}{\tau}\right)+\pi\delta\left(\omega+\frac{\pi}{\tau}\right)\right]\\
      &=\Sa(\omega\tau)+\frac12\Sa\left(\left(\omega-\frac{\pi}{\tau}\right)\tau\right)+\frac12\Sa\left(\left(\omega+\frac{\pi}{\tau}\right)\tau\right)\\
      &=\frac{\sin\omega\tau}{\omega\tau}+\frac12\cdot\frac{\sin(\omega\tau-\pi)}{\omega\tau-\pi}+\frac12\cdot\frac{\sin(\omega\tau+\pi)}{\omega\tau+\pi}
      =-\frac{\pi^2\sin\omega\tau}{\omega\tau(\omega^2\tau^2-\pi^2)}\\
      &=\frac{\Sa(\omega\tau)}{1-(\omega\tau/\pi)^2}.
      \end{aligned}
      $$

      （参考教材 P231。）

   6. 对于系统函数为 $H(s)=\dfrac{s+2}{s^2+7s+12}$，$-4<\operatorname{Re}\{s\}<-3$ 的某一个连续时间 LTI 系统，求它的单位冲激响应 $h(t)$。

      **【解答】** 

      $$
      H(s)=\frac{2}{s+4}-\frac{1}{s+3},\qquad h(t)=2e^{-4t}u(t)+e^{-3t}u(-t).
      $$

      （习题课讲解中此处结果写作 $h(t)=2e^{-4t}u(t)-e^{-3t}u(-t)$，第二项符号与上式相反。）

   7. 试分别求如下拉普拉斯变换和 $Z$ 变换的反变换 $f(t)$ 和 $f[n]$，

      $$
      F(s)=\ln(1+as^{-1}),\ a>0,\ \operatorname{Re}\{s\}>0\quad\text{和}\quad F(z)=\ln(1+az^{-1}),\ |z|>|a|
      $$

      **【解答】** 

      $$
      F'(s)=\frac{1}{1+as^{-1} }\cdot\frac{-a}{s^2}=-\frac1s+\frac{1}{s+a}\ \Rightarrow\ -tf(t)=-u(t)+e^{-at}u(t)\ \Rightarrow\ f(t)=\frac{(1-e^{-at})u(t)}{t}
      $$

      $$
      F(z)=\sum_{n=1}^{+\infty}\frac{(-1)^{n+1}a^n}{n}z^{-n}\ \Rightarrow\ f[n]=\frac{(-1)^{n+1} }{n}a^nu[n-1]
      $$

      （参考教材 P207 例 5.22。习题课讲解中 $f(t)$ 写作 $\dfrac1t\left(e^{-at}-1\right)u(t)$，符号与上式相反；$f[n]$ 写作 $\dfrac{-(-a)^n}{n}u[n-1]$，与上式一致。）

   8. 已知 $H(z)$ 为一个稳定的因果系统的系统函数，$h[n]$ 为其单位冲激响应。试证明 $\lim\limits_{n\to\infty}h[n]=\lim\limits_{z\to1}(z-1)H(z)$，给出推导过程。

      **【解答】** （证明过程见教材 P292，$Z$ 变换终值定理。）

      $$
      (z-1)F(z)=\sum_{n=-1}^{\infty}(f[n+1]-f[n])z^{-n}=f[0]z+\sum_{n=0}^{\infty}(f[n+1]-f[n])z^{-n}
      $$

      $$
      \lim_{z\to1}(z-1)F(z)=f[0]+\sum_{n=0}^{\infty}\big(f[n+1]-f[n]\big)=\lim_{n\to\infty}f[n]
      $$

   9. 微分方程 $y'(t)+3y(t)=2x(t)$ 描述一个起始松弛的连续时间系统，试求当输入信号 $x(t)=e^{2t}$，$-\infty<t<\infty$ 时系统的输出 $y(t)$。

      **【解答】** 

      $$
      H(s)=\frac{2}{s+3},\quad H(2)=\frac25\ \Rightarrow\ y(t)=\frac25e^{2t}.
      $$

   10. 已知系统的频率响应 $H(j\omega)=\dfrac{\omega e^{-j(\omega-3\pi/2)} }{10-\omega^2+6j\omega}$，求它的单位冲激响应 $h(t)$。

       **【解答】** 时移、频移性质的综合运用。

       $$
       H(s)=\frac{-se^{-s} }{s^2+6s+10}=\frac{-(s+3)+3}{(s+3)^2+1}\cdot e^{-s}
       $$

       $\mathscr{L}\{\cos(t)u(t)\}=\dfrac{s}{s^2+1}\Rightarrow\mathscr{L}\{e^{-3t}\cos(t)u(t)\}=\dfrac{s+3}{(s+3)^2+1}$；同理，$\mathscr{L}\{e^{-3t}\sin(t)u(t)\}=\dfrac{1}{(s+3)^2+1}$。故

       $$
       h(t)=e^{-3(t-1)}\left[-\cos(t-1)+3\sin(t-1)\right]u(t-1).
       $$

       （习题课讲解中此处结果写作 $h(t)=-3e^{-3(t-1)}\sin(t-1)u(t-1)+e^{-3(t-1)}\cos(t-1)u(t-1)$，符号与上式相反。）

2. 实序列 $x[n]$ 的离散时间傅里叶变换为 $X(e^{j\Omega})$，试确定满足下列 4 个条件的序列 $x[n]$：（1）$x[n]$ 在 $n>0$ 时等于 0；（2）在 $n=0$ 时 $x[0]>0$；（3）$\displaystyle\int_0^{2\pi}\left|X(e^{j\Omega})\right|^2\,\mathrm{d}\Omega=12\pi$；（4）$X(e^{j\Omega})=\operatorname{Re}[X(e^{j\Omega})]+j\operatorname{Im}[X(e^{j\Omega})]$，其中 $\operatorname{Im}[X(e^{j\Omega})]=\sin\Omega-\sin(2\Omega)$。（10分）

   **【解答】** 

   $$
   j\cdot\operatorname{Im}[X(e^{j\Omega})]=\frac12\left[e^{j\Omega}-e^{-j\Omega}-e^{2j\Omega}+e^{-2j\Omega}\right]\Rightarrow x_{\mathrm{odd} }[n]=\frac12\big(\delta[n+1]-\delta[n-1]-\delta[n+2]+\delta[n-2]\big)
   $$

   $x[n]$ 在 $n>0$ 时等于 0 $\Rightarrow x_{\mathrm{even} }[1]=\frac12$，$x_{\mathrm{even} }[2]=-\frac12\Rightarrow x_{\mathrm{even} }[-1]=\frac12$，$x_{\mathrm{even} }[-2]=-\frac12$

   $$
   \Rightarrow x[-1]=\frac12+\frac12=1,\quad x[-2]=-\frac12-\frac12=-1
   $$

   $$
   \sum_{n=-\infty}^{+\infty}|x[n]|^2=x^2[0]+x^2[-1]+x^2[-2]=x^2[0]+1^2+(-1)^2=\frac{1}{2\pi}\int_0^{2\pi}\left|X(e^{j\Omega})\right|^2\,\mathrm{d}\Omega=\frac{12\pi}{2\pi}=6
   $$

   $\Rightarrow x^2[0]=4$，又因为 $x[0]>0$，故 $x[0]=2$。

   $$
   \therefore\ x[n]=2\delta[n]+\delta[n+1]-\delta[n+2].
   $$

3. 由差分方程 $y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]$ 表示的因果系统，已知其附加条件为 $y[0]=1$，$y[-1]=-6$。（15分）

   **【解答】** （计算过程参考教材 P372 例 8.14；另一份答案注：本题参考 2021--2022 学年的期末。）

   1. 求系统函数 $H(z)$，画出 $H(z)$ 在 z 平面上零极点分布和收敛域；（5 分）

      **【解答】** 

      $$
      H(z)=\frac{1+3z^{-1} }{1+0.75z^{-1}+0.125z^{-2} }=\frac{1+3z^{-1} }{\left(1+\frac14z^{-1}\right)\left(1+\frac12z^{-1}\right)},\qquad |z|>\frac12
      $$

   2. 试画出用最少数目的三种离散时间基本单元（离散时间数乘器、相加器和单位延时器）实现该系统的规范型实现结构；（4 分）

      **【解答】**

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-04.svg" alt="图 4" /></div>

   3. 当输入 $x[n]=(0.5)^nu[n]$ 时，求该系统的零状态响应 $y_{zs}[n]$ 和零输入响应 $y_{zi}[n]$。（6 分）

      **【解答】** 

      $$
      X(z)=\frac{1}{1-\frac12z^{-1} },\qquad y[-2]=36,
      $$

      $$
      \begin{aligned}
      Y(z)&=H(z)X(z)-\frac{0.75y[-1]+0.125y[-2]+0.125y[-1]z^{-1} }{1+0.75z^{-1}+0.125z^{-2} }\\
      &=\frac{11/3}{1+\frac14z^{-1} }+\frac{-5}{1+\frac12z^{-1} }+\frac{7/3}{1-\frac12z^{-1} }+\frac{3}{1+\frac14z^{-1} }-\frac{3}{1+0.5z^{-1} }
      \end{aligned}
      $$

4. 在图 4 所示的离散时间系统中，子系统 $H_1(e^{j\Omega})$ 的单位冲激响应为

   $$
   h_1[n]=[\sin(\pi n/3)\sin(\pi n/6)]/(\pi n^2)\text{。}
   $$

   （共 15分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-05.svg" alt="图 5" /></div>

   图 4

   1. 求整个系统的单位冲激响应 $h[n]$；（4 分）

      **【解答】** $x[n]=\delta[n]$ 时，$(-1)^nx[n]=\delta[n]$，$\delta[n]*h_1[n]=h_1[n]$，

      $$
      h[n]=(-1)^nh_1[n]=(-1)^n\frac{\sin\frac{n\pi}{3}\sin\frac{n\pi}{6} }{\pi n^2}.
      $$

   2. 画出整个系统频率响应 $H(e^{j\Omega})$ 的频率响应特性曲线，并判断它是什么类型（低通、高通、带通等）的滤波器；（5 分）

      **【解答】** $h_1[n]=\pi\cdot\dfrac{\sin(n\pi/3)}{\pi n}\cdot\dfrac{\sin(n\pi/6)}{\pi n}$，记 $\tilde{F}_1(\Omega)=\mathscr{F}\left\{\dfrac{\sin(n\pi/3)}{\pi n}\right\}$，$\tilde{F}_2(\Omega)=\mathscr{F}\left\{\dfrac{\sin(n\pi/6)}{\pi n}\right\}$，则

      $$
      \tilde{H}_1(\Omega)=\frac{\pi}{2\pi}\tilde{F}_1(\Omega)\circledast\tilde{F}_2(\Omega)
      $$

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-06.svg" alt="图 6" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-07.svg" alt="图 7" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-08.svg" alt="图 8" /></div>

      $$
      (-1)^n=\cos(n\pi)=\frac{e^{jn\pi}+e^{-jn\pi} }{2},
      $$

      $$
      \begin{aligned}
      \mathscr{F}\{\cos(n\pi)\}&=2\pi\sum_{m=-\infty}^{+\infty}\frac12\big[\delta(\Omega-\pi-2m\pi)+\delta(\Omega+\pi-2m\pi)\big]\\
      &=2\pi\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)
      \end{aligned}
      $$

      $$
      \tilde{H}(\Omega)=\frac{1}{2\pi}\tilde{H}_1(\Omega)\circledast2\pi\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)=\tilde{H}_1(\Omega)\circledast\sum_{m=-\infty}^{+\infty}\delta(\Omega+\pi-2m\pi)
      $$

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-final-with-answers-fig-09.svg" alt="图 9" /></div>

      该系统为高通滤波器。

   3. 当系统的输入 $x[n]=\displaystyle\sum_{k=-\infty}^{\infty}\delta[n-2k]e^{jk\pi}+\sum_{k=0}^{2}2^{-k}\cos(\pi kn/3)+\sin\left(\frac{(31n-1)\pi}{12}\right)$ 时，求系统的输出 $y[n]$。（6 分）

      **【解答】** 

      $$
      x[n]=\cos\left(\frac{\pi n}{2}\right)+1+\frac12\cos\left(\frac{\pi n}{3}\right)+\frac14\cos\left(\frac{2\pi n}{3}\right)+\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)
      $$

      $$
      \begin{aligned}
      y[n]&=\frac14\cos\left(\frac{2\pi n}{3}\right)\times\frac12\times\frac{\pi}{6}+\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)\times\frac14\times\frac{\pi}{6}\\
      &=\frac{\pi}{48}\cos\left(\frac{2\pi n}{3}\right)+\frac{\pi}{24}\sin\left(\frac{7\pi n}{12}-\frac{1}{12}\pi\right)
      \end{aligned}
      $$
