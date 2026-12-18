---
title: "2022 年春季学期信号与系统期末试卷"
---

# 2022 年春季学期信号与系统期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2022-spring-final-answers) / [试题+答案](/cs/signals-and-systems/2022-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2022-spring-final-2.pdf)

</div>

1. 计算下列各小题：（每小题 6 分、共 48 分）

   1. 已知连续时间函数 $x(t)=1$，离散时间序列 $x[n]=1$，试分别求其傅里叶变换的像函数。

   2. 求 $\dfrac{1}{2}[1+(-1)^n]u[n]$ 的 $Z$ 变换

   3. 已知一个 4 点序列 $x[n]$ 的值分别为 1，0，2，$-2$，试求其 4 点的 DFT 系数 $X[k]$

   4. 求信号 $x(t)=\sin(\pi t)\sin(2\pi t)\big/(\pi t)^2$ 的频谱密度函数 $X(\omega)$ 表达式并画出图形，再给出对信号 $x(t)$ 进行采样时不发生频谱混叠的最低采样频率 $\omega_s$。

   5. 试求 $F(z)=\dfrac{1}{(1+az^{-1})^2}$， $|z|>|a|$ $Z$ 变换的反变换

   6. 因果连续时间信号 $x(t)$ 的拉普拉斯变换的像函数为 $X(s)=(s+6)\big/(s^2+7s+10)$，试求信号 $x(t)$ 的初值 $\lim\limits_{t\to 0^+}x(t)$ 和终值 $\lim\limits_{t\to\infty}x(t)$。

   7. 已知 $x(t)=\begin{cases}1/t, & t\neq 0\\ 0, & t=0\end{cases}$，求 $y(t)=x(t)*x(t)$，其中 $*$ 表示卷积运算。

   8. 已知 $y[n]+\dfrac16y[n-1]-\dfrac13y[n-2]=x[n]-\dfrac12x[n-1]-3x[n-2]$ 表示的因果 LTI 系统，请概画出该系统的幅频响应。

2. 假设某连续时间周期信号 $\tilde{x}(t)$ 的傅里叶级数表示和一个 LTI 系统的频率响应 $H(\omega)$ 分别为

   $$
   \tilde{x}(t)=\sum_{k=-\infty}^{\infty}\alpha^{|k|}e^{jk(2\pi/T)t},\quad 0<\alpha<1\qquad\text{和}\qquad
   H(\omega)=\begin{cases}1, & |\omega|<W\\ 0, & |\omega|>W\end{cases}
   $$

   如果让 $\tilde{x}(t)$ 通过该连续时间 LTI 系统，试确定 $W$ 值应取多大时，才能确保系统输出 $\tilde{y}(t)$ 的平均功率至少是 $\tilde{x}(t)$ 平均功率的 90%。（12 分）

3. 由差分方程 $y[n]+0.75y[n-1]+0.125y[n-2]=x[n]+3x[n-1]$ 表示的因果系统。（共 20 分）

   - (1) 对于其描述的 LTI 系统，求系统函数 $H(z)$，画出 $H(z)$ 在 z 平面上零极点分布和收敛域；（4 分）

   - (2) 对于差分方程描述的系统，用并联型和级联型结构实现结构，要求延时单元不多于 2 个。（6 分）

   - (3) 已知其附加条件为 $y[0]=1,\ y[-1]=-6$，当输入 $x[n]=(0.5)^nu[n]$ 时，求系统的零状态响应 $y_{zs}[n]$ 和零输入响应 $y_{zi}[n]$。（10 分）

4. 已知实的离散时间因果 LTI 系统的零、极点如图 1 所示，且它在输入为 $x[n]=\cos(\pi n)$ 时的输出为 $y[n]=(-1)^n$。\{提示：在有限 z 平面上没有零点\} （共 10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-fig-01.svg" alt="图 1" /></div>

   图 1

   - (1) 写出它的系统函数 $H(z)$ 和收敛域。（5 分）

   - (2) 写出系统的差分方程表示。（3 分）

   - (3) 求其单位冲激响应。（2 分）

5. 对于如图 2 所示的一起始静止的电路，（10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2022-spring-final-fig-02.svg" alt="图 2" /></div>

   图 2

   - (1) 求系统的系统函数（6 分）

   - (2) 求在输入是 $x(t)=\sin(2t)u(t)$ 时的输出（4 分）
