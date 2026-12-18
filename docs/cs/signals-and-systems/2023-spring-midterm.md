---
title: "2023 年春季学期信号与系统期中试卷"
---

# 2023 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2023-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2023-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2023-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2023-spring-midterm.pdf)

</div>

2021 级 6 系《信号与系统》期中考试试题  2023.4.18

1. 对下图所示连续时间函数 $x(t)$ 和离散时间序列 $x[n]$，分别试求：**（共 16 分）**

   1. 概写出 $x(t)$ 和 $x[n]$ 的闭合解析表达式；（4 分）
   2. 分别求 $\dfrac{\mathrm d}{\mathrm dt}x(t)$、$\displaystyle\int_{-\infty}^{t}x(\tau)\,\mathrm d\tau$，写出闭合解析表达式并画出波形。（8 分）
   3. 画出 $\displaystyle\sum_{k=-\infty}^{n}x[k]$ 和 $\Delta x[n]$ 的序列波形。（4 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-02.svg" alt="图 2" /></div>

2. 对于下列输入输出关系描述的每个系统，其中 $x(t)$ 或 $x[n]$ 表示输入，$y(t)$ 或 $y[n]$ 表示输出，试分别判断如下的每一个性质：**（10 分）**

   - (1) $y(t)=[x(t)+x(t-10)]u(t)$
   - (2) $y[n]=\displaystyle\sum_{k=-\infty}^{n}(1/2)^{n-k}x[k]$

   a) 记忆性  b) 因果性  c) 稳定性  d) 线性  e) 时不变性

3. 试求下列小题：**（每小题 10 分，共 20 分）**

   1. 已知周期信号 $x(t)$ 的图形如下，请问该信号是能量信号还是功率信号，如果是能量信号，求出信号的能量，如果是功率信号，求出其功率。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-03.svg" alt="图 3" /></div>

      图 3.1

   2. 对于下表所示的离散时间序列 $x_1[n]$ 和 $x_2[n]$，试求它们的互相关函数 $R_{x_1x_2}[n]$。

      | $n$ | $<-1$ | $-1$ | $0$ | $1$ | $2$ | $>2$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $x_1[n]$ | $0$ | $3$ | $-1$ | $0$ | $1$ | $0$ |

      | $n$ | $<0$ | $0$ | $1$ | $2$ | $3$ | $4$ | $>4$ |
      | --- | --- | --- | --- | --- | --- | --- | --- |
      | $x_2[n]$ | $0$ | $1$ | $-1$ | $1$ | $1$ | $1$ | $0$ |

4. 某连续时间 LTI 系统单位冲激响应 $h(t)$ 和输入 $\tilde x(t)$ 如下图所示，试求其输出 $y(t)$，并概画出它的波形。**（12 分）**

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-04.svg" alt="图 4" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2023-spring-midterm-fig-05.svg" alt="图 5" /></div>

5. 若已知一个离散时间因果稳定 LTI 系统的单位冲激响应为 $h[n]=\sum_{k=0}^{N}h_k\delta[n-k]$，$0\leqslant N<\infty$，且它的逆系统也是因果稳定的 LTI 系统，其单位冲激响应可表示成 $h_{\mathrm I}[n]=\sum_{k=0}^{N}g_k\delta[n-k]$，试确定 $g_k$ 满足的代数方程，并找出计算它的递推算法。**（12 分）**

6. 由如下方程和非零起始条件表征的离散时间因果系统：**（15 分）**

   $$
   \begin{cases}
   y[n]-(3/2)y[n-1]+(1/2)y[n-2]=x[n]+\displaystyle\sum_{k=-\infty}^{n}x[k]\\[2pt]
   y[-1]=1,\quad y[-2]=0.25,\quad y[n]=0,\ n<-2
   \end{cases}
   $$

   1. 试用差分方程的**递推算法**，计算该系统在输入 $x[n]=u[n]$ 时的零输入响应 $y_{zi}[n]$ 和零状态响应 $y_{zs}[n]$，至少分别计算出前 4 个序列值。**（10 分）**

   2. 对于用同样方程表示的离散时间因果 LTI 系统，试用**最少数目**的三种离散时间基本单元（离散时间数乘器、相加器和单位延时）实现该系统的直接实现结构。**（5 分）**

7. 由如下微分方程和起始条件表征的连续时间因果系统，试分别求：**（15 分）**

   $$
   y''(t)+3y'(t)+2y(t)=x(t);\qquad y(0_-)=3,\quad y'(0_-)=4
   $$

   1. $x(t)=4\mathrm e^{-3t}u(t)$ 时的系统输出 $y(t)$，$t\geqslant0$。并指出其零输入响应和零状态响应。（10 分）

   2. 对于用同样方程表示的连续时间因果 LTI 系统，试用**最少数目**的三种连续时间基本单元（连续时间数乘器、相加器和积分器）实现该系统的直接实现结构。（5 分）
