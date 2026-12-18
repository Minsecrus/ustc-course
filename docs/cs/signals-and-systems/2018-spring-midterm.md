---
title: "2018 年春季学期信号与系统期中试卷"
---

# 2018 年春季学期信号与系统期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2018-spring-midterm-answers) / [试题+答案](/cs/signals-and-systems/2018-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2018-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2018-spring-midterm-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

1. 计算以下问题：（每小题 8 分，共 48 分）

   1. 对于以输入输出关系 $y(t)=e^{-2t}\displaystyle\int_{-\infty}^{t}(e^{\tau})^2x(\tau)d\tau$ 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性，如果系统是可逆的，试求它的逆系统的单位冲激响应。

   2. 对于以输入输出关系 $y[n]=(0.5)^n\displaystyle\sum_{k=-\infty}^{n}2^kx[k]$ 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性，如果系统是可逆的，试求它的逆系统的单位冲激响应。

   3. 对于单位冲激响应为 $h(t)=\delta(t-T)$ 的 LTI 系统，试证明 $\phi_1(t)=\displaystyle\sum_{k=-\infty}^{\infty}\delta(t-kT)$ 是该系统的特征函数，并给出相应的特征值；与此类似，试找出相应的特征值为 2 的另外一个特征函数 $\phi_2(t)$。

   4. 试写出图 1.4 所示信号的闭合表达式，概画信号 $\dfrac{\mathrm{d} }{\mathrm{d}t}x(t)$ 和 $\dfrac{\mathrm{d}^2}{\mathrm{d}t^2}x(t)$ 的波形。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-fig-01.svg" alt="图 1" /></div>

      图 1.4

   5. 已知离散时间因果稳定的 LTI 系统单位冲激响应为 $h[n]=\sum_{k=0}^{\infty}h_k\delta[n-k]$，它的逆系统是因果稳定 LTI 系统，其单位冲激响应为 $h_{inv}[n]=\sum_{k=0}^{\infty}g_k\delta[n-k]$。试确定 $g_k$ 满足的代数方程并找出计算的递推算法。

   6. 由差分方程 $y[n]-\dfrac{1}{2}y[n-1]=\displaystyle\sum_{k=0}^{2}\bigl(x[n-k]-2x[n-k-1]\bigr)$ 和起始条件 $y[-1]=1$ 表示的离散时间因果系统，当系统输入 $x[n]=u[n]$ 时，试用递推算法求系统的零状态响应 $y_{zs}[n]$ 和零输入响应 $y_{zi}[n]$（各计算出前 4 个序列值）。

2. 某连续时间 LTI 系统的单位冲激响应 $h(t)=tu(t)-2(t-2)u(t-2)+(t-4)u(t-4)$，该系统因果吗？稳定吗？并求该系统对图 2 所示周期输入信号 $x(t)$ 下的输出信号 $y(t)$。（共 12 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2018-spring-midterm-fig-02.svg" alt="图 2" /></div>

   图 2

3. 已知单位阶跃响应为 $s(t)=0.5\pi[tu(t)-(t-2)u(t-2)-(t-4)u(t-4)+(t-6)u(t-6)]$ 的连续时间 LTI 系统，当输入信号 $x(t)=\sin\pi tu(t)-\sin\pi(t-2)u(t-2)$，试分别概画出 $x(t)$ 和 $s(t)$ 的波形，并求出该系统对输入 $x(t)$ 的响应 $y(t)$，且概画出 $y(t)$ 的波形。（共 18 分）

4. 由如下微分方程和非零起始条件表示的连续时间因果系统，试求：（共 22 分）

   $$
   \begin{cases}
   \dfrac{d^2y(t)}{dt^2}+3\dfrac{dy(t)}{dt}+2y(t)=\dfrac{dx(t)}{dt}+x(t)\\[2mm]
   \qquad\qquad y(0_-)=1,\ y'(0_-)=-3
   \end{cases}
   $$

   1. 该系统在 $x(t)=u(t)$ 时的零状态响应 $y_{zs}(t)$ 和零输入响应 $y_{zi}(t)$；（16 分）

   2. 如何用**最少**的基本单元（积分器、相加器、数乘器）实现上述方程描述的连续**时间因果 LTI 系统**。（6 分）
