---
title: "2022 年春季学期信号与系统期中试卷及参考解答"
---

# 2022 年春季学期信号与系统期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2022-spring-midterm) / [答案](/cs/signals-and-systems/2022-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-midterm.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

1. 对下列连续或离散时间 LTI 系统的 $h(t)$ 或 $h[n]$ 和 $x(t)$ 或 $x[n]$，分别试求：**（共 20 分）**

   - (a) $h(t)=[\sin\pi t]u(t-1)$，  $x(t)=u(t)-u(t-2)$
   - (b) $h[n]=\delta[n]+a^nu[n-1]$，  $x[n]=u[n+2]-u[n-3]$

   1. 概画出 $h(t)$ 或 $h[n]$ 和 $x(t)$ 或 $x[n]$ 的波形或序列图形；（8 分）
   2. 该连续或离散时间系统的输出 $y(t)$ 或 $y[n]$，并概画出它们的波形或序列图形；（8 分）
   3. 写出该连续或离散时间 LTI 系统的单位阶跃响应 $s(t)$ 或 $s[n]$。（4 分）

   **【解答】** (a)

   $$
   \begin{aligned}
   y(t)&=h(t)*x(t)\\
   &=-\sin(\pi t)u(t)*\delta(t-1)*u(t)*[\delta(t)-\delta(t-2)]\\
   &=-\frac{1+\cos(\pi t)}{\pi}[u(t-1)-u(t-3)]\\
   s(t)&=h(t)*u(t)\\
   &=-\sin(\pi t)u(t)*\delta(t-1)*u(t)\\
   &=-\frac{1+\cos(\pi t)}{\pi}u(t-1)
   \end{aligned}
   $$

   (b)
   $h[n]$ 的序列图形要按照 $a$ 的大小分类讨论，$y[n]$ 和 $s[n]$ 也要按 $a=1$ 和 $a\neq 1$ 分类讨论。这里只讨论 $a\neq 1$ 的情况。

   $$
   \begin{aligned}
   h[n]&=a^nu[n]\\
   y[n]&=h[n]*x[n]\\
   &=a^nu[n]*u[n]*(\delta[n+2]-\delta[n-3])\\
   &=\frac{1-a^{n+1} }{1-a}u[n]*(\delta[n+2]-\delta[n-3])\\
   &=\frac{1-a^{n+3} }{1-a}u[n+2]-\frac{1-a^{n-2} }{1-a}u[n-3]\\
   s[n]&=h[n]*u[n]=\frac{1-a^{n+1} }{1-a}u[n]
   \end{aligned}
   $$

2. 对下列连续或离散时间系统，写出关系并判断性质。**（共 20 分）**

   1. 由图 2.1 和图 2.2 所示的连续和离散时间系统，试写出它们的输入输出信号变换关系（8 分）

      （右图离散时间系统中基本单元分别为以 2 为单位的抽取及内插零）

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

      图 2.1

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-02.svg" alt="图 2" /></div>

      图 2.2

      **【解答】** 图 2.1：

      $$
      \begin{aligned}
      z(t)&=x(t)*e^{-2t}u(t)\\
      R_{xz}(t)&=x(t)*z^*(-t)\\
      &=x(t)*x^*(-t)*e^{2t}u(-t)
      \end{aligned}
      $$

      不要太纠结这道题（）

      图 2.2：

      抽取--内插零--单位延时：先取偶数序号的信号，再延时；

      单位延时--抽取--内插零：先延时，再取延时后的偶数序号的信号，也就是延时前奇数序号的信号。

      以上两个相加，整体效果就是原始信号被单位延时，即 $x[n-1]$。

      $$
      y[n]=x[n-1]-x[n]=-\Delta x[n]
      $$

   2. 在 1. 小题的基础上判断系统的四个性质，即**a)线性，b)时不变性，c)因果性，d)稳定性 e)记忆性 f)可逆性**。不要求严格证明，但需说明作出判断的主要理由。**（12 分）**

      **【解答】** （原参考答案仅对图 2.2 所示离散时间系统 $y[n]=x[n-1]-x[n]$ 作出判断。）

      线性：$\checkmark$

      时不变：$\checkmark$

      因果：$\checkmark$  输出只与 $n$ 和 $n$ 之前的输入有关

      稳定性：$\checkmark$

      记忆性：$\checkmark$  输出与 $x[n-1]$ 有关

      可逆性：$\times$  输入任意常信号，输出均为 0

3. 试求下列小题：**（每小题 10 分，共 20 分）**

   1. 已知周期信号 $\tilde{x}(t)$ 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-03.svg" alt="图 3" /></div>

      图 3.1

      **【解答】** 功率信号，$P=0.5$。

   2. 对于下图所示的连续时间信号 $x_1(t)$ 和 $x_2(t)$，试求它们的互相关函数 $R_{x_1x_2}(t)$，并概画出其波形。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-04.svg" alt="图 4" /></div>

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-05.svg" alt="图 5" /></div>

      **【解答】** 

      $$
      \begin{aligned}
      R_{x_1x_2}&=x_1(t)*x_2^*(-t)\\
      &=x_1(t)*x_2(t)\\
      &=j\{x_1(t)*[-\delta(t+4)+\delta(t-4)]\}\\
      &=j\{-(t+9)u(t+9)+2(t+8)u(t+8)-(t+7)u(t+7)\\
      &\qquad+(t-7)u(t-7)-2(t-8)u(t-8)+(t-9)u(t-9)\}
      \end{aligned}
      $$

4. 某连续时间 LTI 系统单位冲激响应 $h(t)$ 和输入 $x(t)$ 如下图所示，$x(t)$ 中的每一段曲线均为**半个周期的余弦曲线，且** $x(t)=0;\ t<0$。试求其输出 $y(t)$，并概画出它的波形。（10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-06.svg" alt="图 6" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-midterm-with-answers-fig-07.svg" alt="图 7" /></div>

   **【解答】** 

   $$
   \begin{aligned}
   h'(t)*x(t)&=\pi\cos(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
   h(t)*x(t)&=\int_0^t h'(t)*x(t)\,dt\\
   &=2\sin(\pi t/2)[u(t)-u(t-2)]*[\delta(t)+\delta(t-2)]\\
   &=2\sin(\pi t/2)[u(t)-2u(t-2)+u(t-4)]
   \end{aligned}
   $$

5. 由如下方程和非零起始条件表征的离散时间**因果**系统：**（15 分）**

   $$
   \begin{cases}
   y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\displaystyle\sum_{k=1}^{\infty}x[n-k]\\[2ex]
   y[-1]=3,\quad y[-2]=1
   \end{cases}
   $$

   1. 试用差分方程的**递推算法**，计算该系统在输入 $x[n]=\delta[n]$ 时的零输入响应 $y_{zi}[n]$ 和零状态响应 $y_{zs}[n]$，至少分别计算出前 4 个序列值。（10 分）

      **【解答】**

      | $n$ | 0 | 1 | 2 | 3 |
      | --- | --- | --- | --- | --- |
      | $y_{zi}[n]$ | 4 | 4.5 | 4.75 | 4.875 |
      | $y_{zs}[n]$ | 1 | 2.5 | 4.25 | 6.125 |

   2. 对于用同样方程表示的离散时间**因果 LTI 系统**，试用**最少数目的**三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。（5 分）

      **【解答】** 

      $$
      \left\{\begin{array}{c}
      y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\sum_{k=1}^{\infty}x[n-k]\\
      y[n-1]-1.5y[n-2]+0.5y[n-3]=x[n-1]+\sum_{k=1}^{\infty}x[n-1-k]
      \end{array}\right.
      $$

      两式相减得

      $$
      y[n]-2.5y[n-1]+2y[n-2]-0.5y[n-3]=x[n]
      $$

6. 由如下微分方程和起始条件表征的连续时间因果系统，试分别求：**（15 分）**

   $$
   y''(t)+2y'(t)+y(t)=x'(t)\ ;\qquad y(0_-)=1\ ,\quad y'(0_-)=2
   $$

   1. $x(t)=\mathrm{e}^{-3t}u(t)$ 时的系统输出 $y(t)$，$t\geq 0$。并指出其零输入响应和零状态响应。（10 分）

      **【解答】** 零输入：

      $$
      y_{zi}=(3t+1)e^{-t}u(t)
      $$

      零状态：

      级联法

      $$
      \begin{aligned}
      h_1(t)&=\delta'(t)\\
      h_2(t)&=te^{-t}u(t)\\
      h(t)&=h_1(t)*h_2(t)=(1-t)e^{-t}u(t)\\
      y_{zs}(t)&=h(t)*x(t)=\left(\frac{3}{4}e^{-t}-\frac{3}{4}e^{-3t}-\frac{1}{2}te^{-t}\right)u(t)
      \end{aligned}
      $$

      函数项匹配法

      $$
      \begin{aligned}
      \text{设 }h(t)&=(Ate^{-t}+Be^{-t})u(t)\\
      \Rightarrow h'(t)&=(Ae^{-t}-Ate^{-t}-Be^{-t})u(t)+B\delta(t)\\
      h''(t)&=(-2Ae^{-t}+Ate^{-t}+Be^{-t})u(t)+(A-B)\delta(t)+B\delta'(t)
      \end{aligned}
      $$

      对比系数解得 $A=-1$，$B=1$，结果与级联法一致。

      总响应：

      $$
      y(t)=y_{zi}(t)+y_{zs}(t)=\left(\frac{7}{4}e^{-t}-\frac{3}{4}e^{-3t}+\frac{5}{2}te^{-t}\right)u(t)
      $$

   2. 对于用同样方程表示的连续时间**因果 LTI 系统**，试用**最少数目的**三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）
