---
title: "2005 年硕士研究生入学考试信号与系统试卷"
---

# 2005 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2005-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2005-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2005-grad-entrance.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2005-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2005-grad-entrance/2005-grad-entrance.tex) · [🗂️ 原合集（第 41-53 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

说明：1. 本试卷共七大题，总共 150 分。2. 请看清每题的要求，特别注意黑体字。若结果是实函数，必须写出实函数表达式；若要求概画出图形的，必须作必要的标注。

1. 已知当输入信号为 $x(t)$ 时，某连续时间因 LTI 系统的输出信号为 $y(t)$，$x(t)$ 和 $y(t)$ 的波形如图 1.1 所示。试用**时域方法**求：（共 26 分）

   1. 该系统的单位**阶跃**响应 $s(t)$，并概画出 $s(t)$ 的波形；（12 分）
   2. 在系统输入为图 1.2 所示的 $x_1(t)$ 时的输出信号 $y_1(t)$，并概画出 $y_1(t)$ 的波形。（14 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-01.svg" alt="图 1" /></div>

2. 由差分方程 $y[n]-0.5y[n-1]=\sum\limits_{k=0}^{4}\bigl(x[n-k]-2x[n-k-1]\bigr)$ 和非零起始条件 $y[-1]=1$ 表示的离散时间**因果**系统，当系统输入 $x[n]=\delta[n]$ 时，**试用递推算法求**：（共 16 分）

   1. 该系统的零状态响应 $y_{\mathrm{zs} }[n]$（至少计算出前 6 个序列值）；（10 分）
   2. 该系统的零输入响应 $y_{\mathrm{zi} }[n]$（至少计算出前 4 个序列值）；（6 分）

3. 已知连续时间信号 $x(t)=\dfrac{\sin[2\pi(10^3t-1)]}{2\pi(t-10^{-3})}\cos(2\pi\times10^6t)$ 毫安，若它是能量信号，试求其能谱密度函数和它在单位电阻上消耗的能量；若它是功率信号，则求其功率谱密度函数和它在单位电阻上消耗的平均功率。（共 14 分）

4. 已知 $\tilde{x}[n]$ 是周期为 4 的周期序列，且已知 8 点序列 $x[n]=\tilde{x}[n]$，$0\le n\le7$，的 8 点 DFT 系数为：$X(0)=X(2)=X(4)=X(6)=1$，$X(k)=0$，其它 $k$。试求：（共 24 分）

   1. 周期序列 $\tilde{x}[n]$，并概画出它的序列图形；（12 分）
   2. 该周期序列 $\tilde{x}[n]$ 通过单位冲激响应为 $h[n]=(-1)^2\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}$（原文如此）的数字滤波器后的输出 $y[n]$，并概画出它的序列图形。（12 分）

5. 已知 $x(t)$ 是最高频率为 4 kHz 的连续时间带限信号，（共 24 分）

   1. 若对 $x(t)$ 进行**平顶抽样**获得的已抽样信号 $x_{\mathrm{P} }(t)$ 如图 5 所示，试求由 $x_{\mathrm{P} }(t)$ 恢复出 $x(t)$ 的重构滤波器的频率响应 $H_{\mathrm{L} }(\omega)$，并概画出其幅频响应和相频响应；（16 分）

      <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-02.svg" alt="图 2" /></div>

   2. 你在 1 小题求得的重构滤波器为什么不可实现？为实现**无失真**恢复原信号，需对抽样频率和重构滤波器频率响应 $H_{\mathrm{L} }(\omega)$ 作怎样的修改？（8 分）

6. 如图 6 的信号流图所示的数字滤波器，试求：（共 22 分）

   1. 它的系统函数 $H(z)$ 及其收敛域，并画出它用一个一阶全通滤波器和一个 4 阶 FIR 滤波器的**级联**实现的方框图或信号流图；（12 分）
   2. 概画出该数字滤波器的幅频响应 $\bigl|\tilde{H}(\varOmega)\bigr|$（或 $\bigl|H(\mathrm{e}^{\mathrm{j}\varOmega})\bigr|$）。（10 分）

   <div class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-03.svg" alt="图 3" /></div>

7. 某连续时间实的**因果** LTI 系统的零、极点见图 7，并已知 $\displaystyle\int_{0_-}^{\infty}h(t)\,\mathrm{d}t=1.5$，其中 $h(t)$ 为该系统的单位冲激响应。试求：（共 24 分）

   1. 它是什么类型的系统（全通或最小相移系统），并求 $h(t)$（应为**实函数**）；（14 分）
   2. 写出它的线性实系数微分方程表示；（2 分）
   3. 它的**逆系统**的单位冲激响应 $h_{\mathrm{I} }(t)$，该逆系统是可以实现（即既因果又稳定）的吗？（8 分）
