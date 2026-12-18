---
title: "信号与系统期中试卷（年份不详）"
---

# 信号与系统期中试卷（年份不详）

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/undated-midterm-answers) / [试题+答案](/cs/signals-and-systems/undated-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-midterm.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-midterm/undated-midterm.tex) · [🗂️ 原合集（第 7-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-past-papers-collection.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-midterm-answers.md)

</div>

1.

   1. 试判断下列信号是否是周期信号？若是，给出其基本周期。

      1）$x(t)=\cos(3t+\pi/4)$   2）$x[n]=\cos\!\left(\dfrac{n}{4}\right)\cos\!\left(\dfrac{\pi n}{4}\right)$

   2. 已知信号 $x(t)$ 如图 1.2 所示，画出 $x\!\left(2-\dfrac{t}{2}\right)$ 的波形图和 $\dfrac{d}{dt}x(t)$ 的波形图。

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-fig-01.svg" alt="图 1" /></div>

   3. 对于以输入输出关系 $y(t)=e^{2t}\displaystyle\int_{-\infty}^{t}(e^{-\tau})^2x(\tau)d\tau$ 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性以及可逆性；如果系统是可逆的，试求它的逆系统的单位冲激响应。

   4. 对于起始松弛的离散时间 LTI 系统，当输入为 $x[n]=(0.5)^nu[n]$ 时，系统的输出为 $y[n]=(0.5)^n\{u[n-2]-u[n-5]\}$，求系统的单位冲激响应 $h[n]$。

   5. 已知离散时间因果稳定的 LTI 系统单位冲激响应为 $h[n]=\sum_{k=0}^{\infty}h_k\delta[n-k]$，它的逆系统是因果稳定 LTI 系统，其单位冲激响应为 $h_{inv}[n]=\sum_{k=0}^{\infty}g_k\delta[n-k]$。试确定 $g_k$ 满足的代数方程并找出计算的递推算法。

   6. 求信号 $x(t)=u(t)-u(t-2)$ 与 $y(t)=\cos(\pi t)[u(t)-u(t-2)]$ 的互相关函数 $R_{xy}(t)$。

   7. 对方程 $y[n]-0.25y[n-2]=x[n]-x[n-1]$ 和起始条件 $y[-1]=8,\ y[-2]=-4$ 表示的离散时间因果系统，用递推方法计算输入 $x[n]=\cos(\pi n/2)u[n]$ 时系统的零状态响应 $y_{zs}[n]$ 和零输入响应 $y_{zi}[n]$，分别计算前 4 个序列值。

2. 某系统当输入 $x(t)=\begin{cases}1, & 0<t<2\\ 0, & \text{其它}\end{cases}$ 时，输出为 $y(t)=\begin{cases}1-\cos\pi t, & 0\le t\le 2\\ 0, & \text{其它}\end{cases}$。已知该系统是因果的连续时间 LTI 系统。试求：（共 16 分）

   1. 该系统的单位冲激响应 $h(t)$，并概画出 $h(t)$ 的波形；（10 分）
   2. 试求该系统对于输入信号为 $x_1(t)=u(t)-u(t-1)$ 时系统的响应 $y_1(t)$，并概画出 $y_1(t)$ 的波形。（6 分）

3. 微分方程 $y'(t)+2y(t)=x'(t)-x(t)$ 表示因果 LTI 系统。试求：（共 16 分）

   1. 该系统的单位冲激响应 $h(t)$ 和单位阶跃响应 $s(t)$；（12 分）

   2. 用最少的基本单元（积分器、相加器、数乘器）实现该系统。（4 分）

4. 某系统如图 4（a）所示。试求：（共 12 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-midterm-fig-03.svg" alt="图 3" /></div>

   图 4

   1. 求系统的单位阶跃响应 $s(t)$，并画出 $s(t)$ 的波形；（6 分）

   2. 当系统输入信号 $x(t)$ 如图 4（b）所示，求系统的响应 $y(t)$，并画出 $y(t)$ 的波形。（6 分）
