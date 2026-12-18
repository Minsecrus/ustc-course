---
title: "2023 年春季学期信号与系统期中试卷及参考解答"
---

# 2023 年春季学期信号与系统期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/signals-and-systems/2023-spring-midterm) / [答案](/cs/signals-and-systems/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2023-spring-midterm.pdf)

</div>

2021 级 6 系《信号与系统》期中考试试题  2023.4.18

1. 对下图所示连续时间函数 $x(t)$ 和离散时间序列 $x[n]$，分别试求：**（共 16 分）**

   1. 概写出 $x(t)$ 和 $x[n]$ 的闭合解析表达式；（4 分）
   2. 分别求 $\dfrac{\mathrm d}{\mathrm dt}x(t)$、$\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm d\tau$，写出闭合解析表达式并画出波形。（8 分）
   3. 画出 $\displaystyle\sum_{k=-\infty}^{n}x[k]$ 和 $\Delta x[n]$ 的序列波形。（4 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-02.svg" alt="图 2" /></div>

   **【解答】** 1. $x(t)=u(t+1)-u(t)+2u(t)-2u(t-1)+u(t-1)-u(t-2)=u(t+1)+u(t)-u(t-1)-u(t-2)$；

   $x[n]=u[n+2]+u[n+1]+u[n]-u[n-3]-u[n-4]-u[n-5]$。

   2. $\dfrac{\mathrm d}{\mathrm dt}x(t)=\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)$；

   $$
   \begin{aligned}
   \int_{-\infty}^{t}x(\tau)\,\mathrm d\tau&=x(t)*u(t)=u(t)*u(t)*[\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)]\\
   &=tu(t)*[\delta(t+1)+\delta(t)-\delta(t-1)-\delta(t-2)]\\
   &=(t+1)u(t+1)+tu(t)-(t-1)u(t-1)-(t-2)u(t-2).
   \end{aligned}
   $$

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-03.svg" alt="图 3" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-04.svg" alt="图 4" /></div>

   3. $\sum_{k=-\infty}^{n}x[k]$：$n=-2,-1,0,1,2,3$ 时依次为 $1,3,6,9,12,14$，$n\geqslant 4$ 时恒为 $15$，$n<-2$ 时为 $0$；

   $\Delta x[n]=x[n]-x[n-1]$：$n=-2,-1,0$ 时为 $1$，$n=3,4,5$ 时为 $-1$，其余为 $0$。

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-05.svg" alt="图 5" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-06.svg" alt="图 6" /></div>

2. 对于下列输入输出关系描述的每个系统，其中 $x(t)$ 或 $x[n]$ 表示输入，$y(t)$ 或 $y[n]$ 表示输出，试分别判断如下的每一个性质：**（10 分）**

   - (1) $y(t)=[x(t)+x(t-10)]u(t)$
   - (2) $y[n]=\displaystyle\sum_{k=-\infty}^{n}(1/2)^{n-k}x[k]$

   a) 记忆性  b) 因果性  c) 稳定性  d) 线性  e) 时不变性

   **【解答】** （$\checkmark$ 表示具有该性质，$\times$ 表示不具有；“记忆性 $\checkmark$”即为记忆系统。）

   (1) 记忆性 $\checkmark$，因果性 $\checkmark$，稳定性 $\checkmark$，线性 $\checkmark$，时不变性 $\times$。

   (2) 记忆性 $\checkmark$，因果性 $\checkmark$，稳定性 $\checkmark$，线性 $\checkmark$，时不变性 $\checkmark$。

3. 试求下列小题：**（每小题 10 分，共 20 分）**

   1. 已知周期信号 $x(t)$ 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-07.svg" alt="图 7" /></div>

      图 3.1

      **【解答】** 功率信号。由于信号具有对称性，只需取半个周期区间计算：

      $$
      P=\frac{1}{0.5-(-0.5)}\int_{-0.5}^{0.5}(2t)^2\,\mathrm dt=\frac13 .
      $$

   2. 对于下表所示的离散时间序列 $x_1[n]$ 和 $x_2[n]$，试求它们的互相关函数 $R_{x_1x_2}[n]$。

      | $n$ | $<-1$ | $-1$ | $0$ | $1$ | $2$ | $>2$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $x_1[n]$ | $0$ | $3$ | $-1$ | $0$ | $1$ | $0$ |

      | $n$ | $<0$ | $0$ | $1$ | $2$ | $3$ | $4$ | $>4$ |
      | --- | --- | --- | --- | --- | --- | --- | --- |
      | $x_2[n]$ | $0$ | $1$ | $-1$ | $1$ | $1$ | $1$ | $0$ |

      **【解答】** 记 $x_3[n]=x_2^*[-n]$，则 $R_{x_1x_2}[n]=x_1[n]*x_2^*[-n]=x_1[n]*x_3[n]$，其中 $x_3[n]$ 在 $n=-4,-3,-2,-1,0$ 处依次为 $1,1,1,-1,1$。作卷积得

      | $n$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
      | --- | --- | --- | --- | --- | --- | --- | --- | --- |
      | $R_{x_1x_2}[n]$ | $3$ | $2$ | $2$ | $-3$ | $5$ | $0$ | $-1$ | $1$ |

      $n$ 为其他值时 $R_{x_1x_2}[n]=0$。

4. 某连续时间 LTI 系统单位冲激响应 $h(t)$ 和输入 $\tilde x(t)$ 如下图所示，试求其输出 $y(t)$，并概画出它的波形。**（12 分）**

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-08.svg" alt="图 8" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-09.svg" alt="图 9" /></div>

   **【解答】** $h'(t)=\dfrac1T[u(t)-u(t-T)]-\dfrac1T[u(t-T)-u(t-2T)]$，
   $h''(t)=\dfrac1T\delta(t)-\dfrac2T\delta(t-T)+\dfrac1T\delta(t-2T)$。

   由于 $\tilde x(t)$ 以 $T$ 为周期，

   $$
   \tilde x(t)*h''(t)=\frac1T\bigl[\tilde x(t)-2\tilde x(t-T)+\tilde x(t-2T)\bigr]=0
   \ \Rightarrow\ \tilde x(t)*h'(t)\equiv\text{const}.
   $$

   又 $\tilde x(t)*h'(t)\big|_{t=0}=\int_{-\infty}^{\infty}\tilde x(\tau)h'(-\tau)\,\mathrm d\tau=0$（$h'(-\tau)$ 在 $(-T,0)$ 与 $(-2T,-T)$ 上分别为常数，$\tilde x$ 在一个周期上积分为零），故 $\tilde x(t)*h'(t)\equiv 0$，从而 $\tilde x(t)*h(t)\equiv\text{const}$。

   再由 $\tilde x(t)*h(t)\big|_{t=0}=\int_{-\infty}^{\infty}\tilde x(\tau)h(-\tau)\,\mathrm d\tau=0$（对照 $\tilde x(\tau)$ 与 $h(-\tau)$ 的图形可直接看出），得

   $$
   y(t)=\tilde x(t)*h(t)\equiv 0,
   $$

   其波形为与 $t$ 轴重合的直线。

5. 若已知一个离散时间因果稳定 LTI 系统的单位冲激响应为 $h[n]=\sum_{k=0}^{N}h_k\delta[n-k]$，$0\leqslant N<\infty$，且它的逆系统也是因果稳定的 LTI 系统，其单位冲激响应可表示成 $h_{\mathrm I}[n]=\sum_{k=0}^{N}g_k\delta[n-k]$，试确定 $g_k$ 满足的代数方程，并找出计算它的递推算法。**（12 分）**

   **【解答】** 

   $$
   h[n]*h_{\mathrm I}[n]=\delta[n]=\sum_{k=-\infty}^{+\infty}h[k]h_{\mathrm I}[n-k]=\sum_{k=-\infty}^{+\infty}h_kg_{n-k}=\Bigl(\sum_{k=0}^{n}h_kg_{n-k}\Bigr)u[n].
   $$

   即 $g_k$ 满足的方程为

   $$
   \sum_{k=0}^{n}g_kh_{n-k}=\begin{cases}1,&n=0,\\0,&n>0.\end{cases}
   $$

   $n=0$ 时，$\delta[0]=1=h_0g_0\Rightarrow g_0=\dfrac{1}{h_0}$；  1

   $n\neq0$ 时，$\delta[n]=0=\sum_{k=0}^{n}g_kh_{n-k}\Rightarrow g_n=-\dfrac{1}{h_0}\sum_{k=0}^{n-1}g_kh_{n-k}$。  2

   由式  1 2 即可递推求出 $g_n$。

6. 由如下方程和非零起始条件表征的离散时间因果系统：**（15 分）**

   $$
   \begin{cases}
   y[n]-(3/2)y[n-1]+(1/2)y[n-2]=x[n]+\displaystyle\sum_{k=-\infty}^{n}x[k]\\[2pt]
   y[-1]=1,\quad y[-2]=0.25,\quad y[n]=0,\ n<-2
   \end{cases}
   $$

   1. 试用差分方程的**递推算法**，计算该系统在输入 $x[n]=u[n]$ 时的零输入响应 $y_{zi}[n]$ 和零状态响应 $y_{zs}[n]$，至少分别计算出前 4 个序列值。**（10 分）**

      **【解答】** 零输入响应：$y_{zi}[n]=\frac32y_{zi}[n-1]-\frac12y_{zi}[n-2]$，$y_{zi}[-1]=1$，$y_{zi}[-2]=0.25$。

      $$
      \begin{aligned}
      y_{zi}[0]&=\tfrac32\times1-\tfrac12\times0.25=\tfrac{11}{8}, &
      y_{zi}[1]&=\tfrac32\times\tfrac{11}{8}-\tfrac12\times1=\tfrac{25}{16},\\
      y_{zi}[2]&=\tfrac32\times\tfrac{25}{16}-\tfrac12\times\tfrac{11}{8}=\tfrac{53}{32}, &
      y_{zi}[3]&=\tfrac32\times\tfrac{53}{32}-\tfrac12\times\tfrac{25}{16}=\tfrac{109}{64}.
      \end{aligned}
      $$

      零状态响应：$x[n]=u[n]$ 时，$y_{zs}[n]=\frac32y_{zs}[n-1]-\frac12y_{zs}[n-2]+(n+2)$（$n\geqslant0$），$y_{zs}[-1]=y_{zs}[-2]=0$。

      $$
      \begin{aligned}
      y_{zs}[0]&=0+2=2, & y_{zs}[1]&=\tfrac32\times2+(1+2)=6,\\
      y_{zs}[2]&=\tfrac32\times6-\tfrac12\times2+(2+2)=12, & y_{zs}[3]&=\tfrac32\times12-\tfrac12\times6+(3+2)=20.
      \end{aligned}
      $$

   2. 对于用同样方程表示的离散时间因果 LTI 系统，试用**最少数目**的三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。**（5 分）**

      **【解答】** 

      $$
      \begin{aligned}
      &y[n]-1.5y[n-1]+0.5y[n-2]=x[n]+\textstyle\sum_{k=-\infty}^{n}x[k] &&\text{\textcircled{\small 1} }\\
      &y[n-1]-1.5y[n-2]+0.5y[n-3]=x[n-1]+\textstyle\sum_{k=-\infty}^{n-1}x[k] &&\text{\textcircled{\small 2} }
      \end{aligned}
      $$

       1 $-$  2 得

      $$
      y[n]-2.5y[n-1]+2y[n-2]-0.5y[n-3]=2x[n]-x[n-1].
      $$

      直接 II 型实现（3 个单位延时）：

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-10.svg" alt="图 10" /></div>

7. 由如下微分方程和起始条件表征的连续时间因果系统，试分别求：**（15 分）**

   $$
   y''(t)+3y'(t)+2y(t)=x(t);\qquad y(0_-)=3,\quad y'(0_-)=4
   $$

   1. $x(t)=4\mathrm e^{-3t}u(t)$ 时的系统输出 $y(t)$，$t\geqslant0$。并指出其零输入响应和零状态响应。（10 分）

      **【解答】** 零输入响应：特征方程 $\lambda^2+3\lambda+2=0\Rightarrow\lambda_1=-1,\ \lambda_2=-2$，设 $y_{zi}(t)=A\mathrm e^{-t}+B\mathrm e^{-2t}$（$t\geqslant0$），

      $$
      \begin{cases}y_{zi}(0)=A+B=3\\ y_{zi}'(0)=-A-2B=4\end{cases}\Rightarrow A=10,\ B=-7,
      \qquad y_{zi}(t)=(10\mathrm e^{-t}-7\mathrm e^{-2t})u(t).
      $$

      零状态响应：单位冲激响应满足 $h''(t)+3h'(t)+2h(t)=0$（$t>0$），$h'(0^+)=1$，$h(0^+)=0$。设 $h(t)=C\mathrm e^{-t}+D\mathrm e^{-2t}$（$t>0$），

      $$
      \begin{cases}h'(0^+)=-C-2D=1\\ h(0^+)=C+D=0\end{cases}\Rightarrow C=1,\ D=-1,\qquad h(t)=(\mathrm e^{-t}-\mathrm e^{-2t})u(t).
      $$

      $$
      y_{zs}(t)=x(t)*h(t)=\Bigl(4\cdot\frac{\mathrm e^{-t}-\mathrm e^{-3t} }{3-1}-4\cdot\frac{\mathrm e^{-2t}-\mathrm e^{-3t} }{3-2}\Bigr)u(t)
      =(2\mathrm e^{-t}+2\mathrm e^{-3t}-4\mathrm e^{-2t})u(t).
      $$

      所以

      $$
      y(t)=y_{zs}(t)+y_{zi}(t)=(12\mathrm e^{-t}-11\mathrm e^{-2t}+2\mathrm e^{-3t})u(t).
      $$

   2. 对于用同样方程表示的连续时间因果 LTI 系统，试用**最少数目**的三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）

      **【解答】**

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-with-answers-fig-11.svg" alt="图 11" /></div>
