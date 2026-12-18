---
title: "2017 年春季学期信号与系统期中试卷参考解答"
---

# 2017 年春季学期信号与系统期中试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2017-spring-midterm) / **答案** / [试题+答案](/cs/signals-and-systems/2017-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2017-spring-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2017-spring-midterm/2017-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2017-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

## 一、计算以下问题：（每小题 6 分，共 60 分）

1. $\displaystyle\int_{-\infty}^{t/2}x(\tau)d\tau$ 如下图所示：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-01.svg" alt="图 1" /></div>

   （6分）

2. $y_1[n]=\displaystyle\sum_{k=-\infty}^{n}x[k]=2[1-(0.5)^{n+1}]u[n]$ 或者该式分段表达。（2分）

   $$
   y_2[n]=\Delta x[n]=x[n]-x[n-1]=\begin{cases}0, & n<0\\ 1, & n=0\\ -(0.5)^n, & n>0\end{cases}
   $$

   （2分）

   （原答案中间一行印作“$n=1$”，红笔改为“$n=0$”。）

   它们的波形如下图所示。

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-02.svg" alt="图 2" /></div>

   （每个小图各 1 分）

3. （注：原答案所印题干中积分下限为 $-\infty$，以下印刷解答按此作答；红笔将下限改为 $t-2$，并补充了相应解答，见后。）

   该输入输出关系可以表示为 $y(t)=x(t)*h(t)$，其中 $h(t)=e^{-2t}u(t)$，据此可以判断系统是有记忆的、线性的，时不变的，因果的、稳定的、可逆的。（各 1 分；原印“各 0.5 分，共 3 分”，手写将 0.5 改为 1）

   其逆系统单位冲激响应 $h_I(t)$ 满足关系：$h_I(t)*h(t)=\delta(t)$。对 $h(t)$ 做微分运算：

   $$
   \frac{d}{dt}h(t)=\frac{d}{dt}\left(e^{-2t}u(t)\right)=\left(\frac{d}{dt}e^{-2t}\right)u(t)+e^{-2t}\frac{d}{dt}u(t)=-2e^{-2t}u(t)+\delta(t)
   $$

   $h'(t)+2h(t)=\delta(t)$，那么 $h_I(t)=\delta'(t)+2\delta(t)$。（原印“3 分”，已被划去）

   **手写批注（积分下限为 $t-2$ 时）：**$h(t)=e^{-2t}[u(t)-u(t-2)]$（其右侧另有一段被涂改、超出页边的手写式“$-e^{-2(t\,\cdots)}u(t-\cdots)$”，red{[原卷字迹不清]}），

   $$
   \begin{cases}
   h_1(t)+e^{-4}h_1(t-2)=\delta'(t)+2\delta(t)\quad\text{（原文如此，按推导应为“$-$”）}\\[2pt]
   h_1(t)=\displaystyle\sum_{k=0}^{+\infty}e^{-4k}\big(2\delta(t-2k)+\delta'(t-2k)\big)
   \end{cases}
   $$

   **补充解答：**

   $$
   \begin{aligned}
   &2h(t)+h'(t)=\delta(t)-e^{-4}\delta(t-2)\\
   \Rightarrow\ &\sum_{k=0}^{+\infty}e^{-4k}[2h(t-2k)+h'(t-2k)]=\delta(t)\\
   \Rightarrow\ &h_{inv}(t)=\sum_{k=0}^{+\infty}e^{-4k}[2\delta(t-2k)+\delta'(t-2k)]
   \end{aligned}
   $$

4. $y(t)=R_{xf}(t)=\displaystyle\int_{-\infty}^{\infty}x(\tau)f^*(\tau-t)d\tau=x(t)*f^*(-t)$，那么图 1.5（原文如此）所示系统是 LTI 系统，它的单位冲激响应 $h(t)=f^*(-t)$。（2分）

   系统具有线性、时不变性。（1分）

   系统的有记忆性、因果性、稳定性要根据 $h(t)$ 来判断，即：

   如果 $h(t)=0,\ t\neq0$，那么系统具有无记忆性。（1分）

   如果 $h(t)=0,\ t<0$ 或 $h(t)$ 为因果信号，那么系统具有因果性。（1分）

   如果 $\displaystyle\int_{-\infty}^{\infty}|h(t)|<\infty$ 或 $h(t)$ 为模可积信号，那么系统具有稳定性。（1分）

5. 

   $$
   h(t)*\phi_1(t)=\delta(t-T)*\sum_{k=-\infty}^{\infty}\delta(t-kT)=\sum_{k=-\infty}^{\infty}\delta(t-kT)=1\times\phi_1(t)
   $$

   按照 LTI 系统特征函数特征值的定义，可知 $\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)$ 为该系统的特征函数，相应的特征值为 1；（3分）

   与此类似，考虑 $\phi_2(t)=\displaystyle\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)$ 的情况，即

   $$
   \begin{aligned}
   h(t)*\phi_2(t)&=\delta(t-T)*\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)=\sum_{k=-\infty}^{\infty}\left\{\left(\frac{1}{2}\right)^k\delta(t-kT)\right\}*\delta(t-T)\\
   &=\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT-T)\xlongequal{m=k+1}\sum_{m=-\infty}^{\infty}\left(\frac{1}{2}\right)^{m-1}\delta(t-mT)\\
   &=2\sum_{m=-\infty}^{\infty}\left(\frac{1}{2}\right)^m\delta(t-mT)=2\times\phi_2(t)
   \end{aligned}
   $$

   可见 $\phi_2(t)=\displaystyle\sum_{k=-\infty}^{\infty}\left(\frac{1}{2}\right)^k\delta(t-kT)$ 是相应的特征值为 2 的另外一个特征函数。（3分）

6. $x(t)=\displaystyle\sum_{k=0}^{\infty}\sin\pi(t-3k)[u(t-3k)-u(t-3k-2)]$ （2分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-03.svg" alt="图 3" /></div>

7. 将 $h[n]$ 序列图形以及对 $h[n]$ 做一阶差分运算得到的序列 $\Delta h[n]$ 图形表示如下：

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-04.svg" alt="图 4" /></div>

   由图可见：

   $$
   \begin{aligned}
   &\Delta h[n]=\delta[n]+h[n-2]\\
   &\Delta h[n]=\{\delta[n]-\delta[n-1]\}*h[n]\\
   &h[n-2]=\delta[n-2]*h[n]
   \end{aligned}
   $$

   那么：

   $$
   \begin{aligned}
   &\{\delta[n]-\delta[n-1]\}*h[n]=\delta[n]+\delta[n-2]*h[n]\\
   &\{\delta[n]-\delta[n-1]-\delta[n-2]\}*h[n]=\delta[n]
   \end{aligned}
   $$

   （第一式原答案印作 $\{\delta[n]-\delta[n]\}*h[n]$，有红笔更正标记。）

   所以该系统是可逆的，其逆系统单位冲激响应为：

   $$
   h_{inv}[n]=\delta[n]-\delta[n-1]-\delta[n-2]
   $$

   （6分）

   （批注：简而言之，$h[n]-h[n-1]-h[n-2]=\delta[n]$。）

8. 根据后推方程 $h[n]=-0.5h[n-1]+0.5h[n-2]+\sum_{k=0}^{\infty}\delta[n-k]$，可得

   $$
   \begin{aligned}
   h[0]&=-0.5h[-1]+0.5h[-2]+\textstyle\sum_{k=0}^{\infty}\delta[0-k]=-0.5\times0+0.5\times0+1+0+0+\dots=1\\
   h[1]&=-0.5h[0]+0.5h[-1]+\textstyle\sum_{k=0}^{\infty}\delta[1-k]=-0.5\times1+0.5\times0+0+1+0+\dots=0.5\\
   h[2]&=-0.5h[1]+0.5h[0]+\textstyle\sum_{k=0}^{\infty}\delta[2-k]=-0.5\times0.5+0.5\times1+0+0+1+\dots=1.25
   \end{aligned}
   $$

   依次可得 $h[0]=1,\ h[1]=\dfrac{1}{2},\ h[2]=\dfrac{5}{4},\ h[3]=\dfrac{5}{8},\ h[4]=\dfrac{21}{16},\ h[5]=\dfrac{21}{32}$ （各 1分）

9. $R_{xy}(t)=x(t)*y^*(-t)=x(t)*y_0(t)$，$y_0(t)=y^*(-t)=\cos(\pi t)[u(t+2)-u(t)]$

   利用卷积的性质：$x(t)*y_0(t)=\dfrac{dx(t)}{dt}*\displaystyle\int_{-\infty}^{t}y_0(\tau)d\tau$

   其中 $\dfrac{dx(t)}{dt}=\delta(t)-\delta(t-2)$，$\displaystyle\int_{-\infty}^{t}y_0(\tau)d\tau=\frac{1}{\pi}\sin\pi t[u(t+2)-u(t)]$

   $$
   \begin{aligned}
   R_{xy}(t)&=(1/\pi)\sin(\pi t)[u(t+2)-u(t)]*[\delta(t)-\delta(t-2)]\\
   &=(1/\pi)\{\sin(\pi t)u(t+2)-2\sin(\pi t)u(t)+\sin(\pi t)u(t-2)]\}
   \end{aligned}
   $$

   （6分）

   **补充解答**（暴力计算）：

   $$
   \begin{aligned}
   R_{xy}(t)&=\int_{-\infty}^{+\infty}[u(t+\tau)-u(t+\tau-2)]\cdot\cos(\pi\tau)[u(\tau)-u(\tau-2)]d\tau\\
   &=[u(t+2)-u(t)]\int_{-t}^{2-t}\cos(\pi\tau)d\tau+[u(t)-u(t-2)]\int_{0}^{2-t}\cos(\pi\tau)d\tau\\
   &=\frac{1}{\pi}\{[u(t+2)-u(t)]\sin(\pi t)+[u(t)-u(t-2)]\sin(2\pi-\pi t)\}\\
   &=\frac{1}{\pi}[u(t+2)-2u(t)+u(t-2)]\sin(\pi t)
   \end{aligned}
   $$

10. 该信号是功率信号。（2分）

    信号 $x(t)$ 的功率为

    $$
    P_x=\frac{1}{T}\int_{-T/2}^{T/2}|x(t)|^2dt=\frac{1}{2}\int_{-1}^{1}|x(t)|^2dt
    $$

    根据信号 $x(t)$ 的对称特性，$P_x=\dfrac{1}{2}\displaystyle\int_{-1}^{1}|x(t)|^2dt=4\times\frac{1}{2}\int_{0}^{0.5}(2t)^2dt=\frac{1}{3}$ （4分）

## 二、（共 10 分）

该系统是非因果的。（1分）

该系统是稳定的。（1分）

输出信号 $y(t)=0$ （8分）

**补充解答：**

$$
\begin{aligned}
&x(t)*h''(t)=0\Rightarrow x(t)*h'(t)\equiv \mathrm{const}\\
&x(t)*h'(t)|_{t=0}=0\Rightarrow x(t)*h'(t)\equiv 0 \Rightarrow x(t)*h(t)\equiv \mathrm{const}\\
&x(t)*h(t)|_{t=0}=0\Rightarrow y(t)\equiv 0
\end{aligned}
$$

## 三、（15 分）

1. $x(t)*h(t)=y(t)$，利用卷积的微分性质则有 $x'(t)*h(t)=y'(t)$

$$
x(t)=u(t)-u(t-2),\quad x'(t)=\delta(t)-\delta(t-2)
$$

$$
y(t)=[1-\cos\pi t][u(t)-u(t-2)],\quad y'(t)=\pi\sin\pi t[u(t)-u(t-2)]
$$

由于 $\delta(t)=x'(t)+x'(t-2)+x'(t-4)+\cdots=\displaystyle\sum_{l=0}^{\infty}x'(t-2l)$，根据线性时不变性质：

$$
h(t)=y'(t)+y'(t-2)+y'(t-4)+\cdots=\sum_{l=0}^{\infty}y'(t-2l)
$$

$$
\begin{aligned}
h(t)&=\pi\sin\pi t[u(t)-u(t-2)]+\pi\sin\pi(t-2)[u(t-2)-u(t-4)]+\cdots\\
&=\pi\sin\pi t\,u(t)
\end{aligned}
$$

（6分）

$h(t)$ 的波形如图 3.1 所示：（3分）

<div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-05.svg" alt="图 5" /></div>

<div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-06.svg" alt="图 6" /></div>

2. 当输入信号为 $x_1(t)=u(t)-u(t-1)$ 时，可把 $x_1(t)$ 表示为原来 $x(t)$ 的线性组合

$$
x_1(t)=x(t)-x(t-1)+x(t-2)+\cdots=\sum_{l=0}^{\infty}(-1)^l x(t-l)
$$

根据线性时不变性质：

$$
y_1(t)=y(t)-y(t-1)+y(t-2)+\cdots=\sum_{l=0}^{\infty}(-1)^l y(t-l)=\sum_{l=0}^{\infty}y(t-2l)-\sum_{l=0}^{\infty}y(t-2l-1)
$$

$$
y_1(t)=[1-\cos\pi t]u(t)-[1-\cos\pi(t-1)]u(t-1)
$$

（3分）

（手写批注：$1-\cos\pi(t-1)=1+\cos\pi t$。）

$y_1(t)$ 的波形如图 3.2 所示。（3分）

**补充解答：**

1.

$$
\begin{aligned}
&u(t)=\sum_{k=0}^{+\infty}x(t-2k)\\
\Rightarrow\ &s(t)=\sum_{k=0}^{+\infty}y(t-2k)=u(t)\cdot(1-\cos\pi t)\\
\Rightarrow\ &h(t)=s'(t)=\pi\sin(\pi t)u(t)
\end{aligned}
$$

2.

$$
y_1(t)=s(t)-s(t-1)=[u(t)-u(t-1)]-[u(t)+u(t-1)]\cos(\pi t)
$$

## 四、（共 15 分）

1. 表示该因果系统的方程简化为 $\dfrac{d^2y(t)}{dt^2}+4\dfrac{dy(t)}{dt}+3y(t)=x(t)*u(t)$

该系统可以表示为两个因果系统的级联，其中表示系统 1 的方程为：

$$
\frac{d^2y(t)}{dt^2}+4\frac{dy(t)}{dt}+3y(t)=x(t)
$$

系统 2 的单位冲激响应为 $h_2(t)=u(t)$。

则整个系统在 $x(t)=\delta(t)$ 时的零状态响应 $y_{zs}(t)$ 就是整个系统的在起始静止情况下，作为 LTI 系统的单位冲激响应 $h(t)=h_1(t)*h_2(t)$，那么先求系统 1 的单位冲激响应 $h_1(t)$：

$$
\frac{d^2h_1(t)}{dt^2}+4\frac{dh_1(t)}{dt}+3h_1(t)=\delta(t)
$$

利用方程两边奇异函数匹配的方法，可以得到 $h_1(t)$ 应满足的非零初始条件的齐次方程：

$$
\begin{cases}
\dfrac{d^2h_1(t)}{dt^2}+4\dfrac{dh_1(t)}{dt}+3h_1(t)=0\\[8pt]
h_1'(0+)=1,\ h_1(0+)=0
\end{cases}
$$

它相应的特征方程是 $\lambda^2+4\lambda+3=0$，两个特征根为 $\lambda_1=-1$，$\lambda_2=-3$，则

$$
h_1(t)=\begin{cases}A_1e^{-t}+A_2e^{-3t}, & t>0\\ 0, & t<0\end{cases}
$$

利用上述初始条件可得 $\begin{cases}A_1+A_2=0\\ -A_1-3A_2=1\end{cases}$，由此可得 $A_1=0.5$，$A_2=-0.5$。

则 $h_1(t)=(0.5e^{-t}-0.5e^{-3t})u(t)$

$$
\begin{aligned}
y_{zs}(t)&=h_1(t)*h_2(t)=(0.5e^{-t}-0.5e^{-3t})u(t)*u(t)\\
&=\frac{1}{2}(1-e^{-t})u(t)-\frac{1}{6}(1-e^{-3t})u(t)\\
&=\left(\frac{1}{6}e^{-3t}-\frac{1}{2}e^{-t}+\frac{1}{3}\right)u(t)
\end{aligned}
$$

（5分）

（以上 $y_{zs}(t)$ 的计算结果及以下零输入响应、第 2 问均为原答案上的手写解答。）

再求零输入响应 $y_{zi}(t)$：

$$
\begin{cases}
y_{zi}''(t)+4y_{zi}'(t)+3y_{zi}(t)=0\\
y_{zi}(0_-)=1,\ y_{zi}'(0_-)=5
\end{cases}
$$

$y_{zi}(t)=B_1e^{-t}+B_2e^{-3t}$

$y_{zi}(0_-)=B_1+B_2=1$

$y_{zi}'(0_-)=-B_1-3B_2=5$

$B_1=4$，$B_2=-3$

$\therefore\ y_{zi}(t)=4e^{-t}-3e^{-3t}$ （5分）

2. （原答案手写框图，重绘如下）

<div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2017-spring-midterm-answers-fig-07.svg" alt="图 7" /></div>
