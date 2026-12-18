---
title: "2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 18 日）"
---

# 2015 年秋季学期量子力学（A）期中试卷（石名俊班）（11 月 18 日）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-2.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2015-fall-midterm-2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2015-fall-midterm-2/2015-fall-midterm-2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2015-fall-midterm-2.pdf)

</div>

注意: 本次考试为开卷考试. 试卷共六题, 任选其中五题, 每题均为 20 分.

1. 设 $A$ 和 $B$ 是 Hilbert 空间 $\Hs$ 上的两个算子或矩阵. 证明: 如果对于所有 $\ket{\psi}\in\Hs$, 始终有 $\langle\psi|A|\psi\rangle=\langle\psi|B|\psi\rangle$, 那么 $A=B$.

2. 两个自旋为 $1/2$ 的粒子 A 和 B 组成两体量子系统. 空间 $\mathbb{C}^2\otimes\mathbb{C}^2$ 的基向量选择为

   $$
   \ket{00},\quad \ket{01},\quad \ket{10},\quad \ket{1}\ \text{（原文如此）}
   $$

   这里略去了直积符号, 例如, $\ket{00}=\ket{0}\otimes\ket{0}$. 而 $\ket{0}$ 和 $\ket{1}$ 分别对应于 $\sigma_z$ 的本征值 $+1$ 和 $-1$. 两体系统的初态是

   $$
   \ket{\Psi(0)}=\frac{1}{2}\ket{00}+\frac{1}{2}\ket{10}+\frac{1}{\sqrt{2} }\ket{11}
   $$

   - 在 $t=0$ 时刻, 测量 A 的力学量 $\sigma_z^A$, 得到结果 $+1$ 的几率是多少? 在得到这个结果的前提下, 测量 B 的力学量 $\sigma_x^B$, 会得到什么结果? 几率分别是多少?
   - 对处于 $\ket{\Psi(0)}$ 的两体系统, 分别测量 A 和 B 的力学量 $\sigma_z^A$ 和 $\sigma_z^B$, 得到相反结果的几率是多少?
   - 现在, 不考虑上述测量过程, 而是让两体系统在如下哈密顿量的支配下随时间演化,

     $$
     H=\frac{\hbar\omega_1}{2}\sigma_z^A+\frac{\hbar\omega_2}{2}\sigma_z^B
     $$

     写出 $t$ 时刻两体系统的量子态 $\ket{\Psi(t)}$. 计算在 $t$ 时刻的期望值 $\langle\bm{\sigma}^A\rangle$ 和 $\langle\bm{\sigma}^B\rangle$.

3. 我们知道, 条件几率是这样的: 在事件 $A$ 出现的前提下, 事件 B 出现的几率是

   $$
   p(B|A)=\frac{p(A,B)}{p(A)}
   $$

   其中 $p(A)$ 是事件 $A$ 出现的几率, $p(A,B)$ 是两个事件都出现的联合几率. 而我们可以在条件项里再多加一个事件 $C$, 于是前提条件变为 “事件 $A$ 和事件 $C$ 都出现”, 在这种情况下, 出现事件 $B$ 的几率是

   $$
   p(B|A,C)=\frac{p(A,B|C)}{p(A|C)}
   $$

   现在考虑对自旋 $1/2$ 粒子的测量过程. 首先制备一个 $\mathbb{C}^2$ 上的量子态

   $$
   \ket{\psi}=\alpha\ket{0}+\beta\ket{1}
   $$

   这里设 $\alpha$ 和 $\beta$ 为实数, 且 $\alpha^2+\beta^2=1$.

   然后依次对 $\ket{\psi}$ 进行三次不同的测量: 在 $t_1$ 时刻测量 $\sigma_z$, 在 $t_2$ 时刻测量 $\sigma_n=\sigma_x\sin\theta+\sigma_z\cos\theta$, 在 $t_3$ 时刻测量 $\sigma_x$. $t_1<t_2<t_3$.

   有如下三个事件:

   - $C$: 在第一次测量中, 观测 $\sigma_z$ 得到结果 $+1$.
   - $B$: 在第二次测量中, 观测 $\sigma_n$ 得到结果 $+1$.
   - $A$: 在第三次测量中, 观测 $\sigma_x$ 得到结果 $+1$.

   - 考虑这样的条件: “第一次和第三次测量的结果都是 $+1$”, 在此条件下, 计算第二次测量的结果是 $+1$ 的几率, 即

     $$
     p(B|C,A)
     $$

   - 是否存在这样的量子态 $\ket{??}\in\mathbb{C}^2$, 对某个力学量进行观测, 可以得到上述几率?

4. **(No-cloning theorem)** 为了进行量子态的克隆, 需要两个量子系统. 第一个, 记作 A 系统, 承载着我们希望克隆的量子态 $\ket{\psi}$, 它的形式是未知的. 第二个, 记作 B 系统. 我们可以将它的初态制备成某个 $\ket{\varphi}$. 假设描述 A 系统的 Hilbert 空间 $\Hs^A$ 和描述 B 系统的 Hilbert 空间 $\Hs^B$ 的维数相同, 它们是同构的.

   量子克隆过程应该满足这样的要求: 对于 A 系统任意的 $\ket{\psi}$ 和 B 系统的初态 $\ket{\varphi}$, 有

   $$
   \ket{\psi}\otimes\ket{\varphi}\xrightarrow{\qquad U\qquad}\ket{\psi}\otimes\ket{\psi}
   $$

   其中 $U$ 是 $\Hs^A\otimes\Hs^B$ 上的酉变换.

   - 证明不可能存在上述过程.

5. 设 $\rho_1$ 和 $\rho_2$ 分别是两个 Hilbert 空间 $\Hs^A=\mathbb{C}^n$ 和 $\Hs^B=\mathbb{C}^n$ 中的量子态的密度矩阵. 我们来构造一个直和空间 $\Hs=\Hs^A\oplus\Hs^B$ 上的密度矩阵

   $$
   \rho=\begin{pmatrix} \frac{1}{2}\rho_1 & X\\[2pt] X^\dagger & \frac{1}{2}\rho_2 \end{pmatrix}
   $$

   其中 $X$ 是 $n\times n$ 的矩阵, 添加因子 $\frac{1}{2}$ 是为了满足条件 $\operatorname{Tr}(\rho)=1$. 但是, 密度矩阵应该是半正定的, 即 $\rho\geqslant 0$. 为了满足这个条件, $X$ 不能是任意的.

   现在我们考虑一个简单的情形, 设 $\rho_2$ 是最大混合态, 即 $\rho_2=\frac{\Id}{n}$.

   - 证明如下形式的 $\rho$ 是半正定的.

     $$
     \rho=\begin{pmatrix} \frac{1}{2}\rho_1 & \frac{1}{2\sqrt{n} }\sqrt{\rho_1}\,U\\[4pt] \frac{1}{2\sqrt{n} }U^\dagger\sqrt{\rho_1} & \frac{1}{2n}\Id \end{pmatrix}
     $$

   其中的 $U$ 是 $\mathbb{C}^n$ 上的酉变换. 而 $\sqrt{\rho_1}$ 可以这么理解: 因为 $\rho_1\geqslant 0$, 它的本征值是非负的, 记作 $\lambda_j$. $\rho_1$ 的对角形式记作 $\Lambda=V\rho_1V^\dagger=\operatorname{diag}(\lambda_1,\lambda_2,\cdots,\lambda_n)$, 其中 $V$ 是使得 $\rho_1$ 对角化的 $\mathbb{C}^n$ 上的酉变换, 容易写出 $\sqrt{\Lambda}=\operatorname{diag}(\sqrt{\lambda_1},\sqrt{\lambda_2},\cdots,\sqrt{\lambda_n})$, 于是 $\sqrt{\rho_1}$ 可以表示为 $\sqrt{\rho_1}=V^\dagger\sqrt{\Lambda}V$.

6. **(MZ 干涉仪)** 考虑双值量子系统经过 MZ 干涉仪的过程. 其中的分束器都是 $50:50$ 类型的, 也就是我们说的 Hadamard 变换.

   <div class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-01.svg" alt="图 1" /></div>

   <div class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/physics/quantum-mechanics/2015-fall-midterm-2-fig-03.svg" alt="图 3" /></div>

   - 计算在上图描述的三个不同的过程中, 探测器 $\mathrm{D}_0$ 和 $\mathrm{D}_1$ 观测到粒子的几率.

     - 左图, 类似于我们课堂上讨论过的情形, 并且在干涉仪内部的两条路径没有任何对系统的变换.
     - 中图, 移去了第二个分束器 BS2.
     - 右图, 保留了第二个分束器, 但是, 在上方路径上设置了挡板, 使粒子不能穿过.
