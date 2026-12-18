---
title: "2025 年秋季学期量子力学（A）期末试卷（石名俊班）（回忆版）"
---

# 2025 年秋季学期量子力学（A）期末试卷（石名俊班）（回忆版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2025-fall-final-smj.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2025-fall-final-smj.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2025-fall-final-smj/2025-fall-final-smj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2025-fall-final-smj.pdf)

</div>

本试卷为回忆版，题目表述与原卷不符；考试要求六题中选择五题作答，如都写则按照分数最高的五题计分。

1. 定义压缩算子

   $$
   S(\xi)=\exp\Bigl\{\frac{1}{2}\bigl(\xi^*\mathfrak{a}^2-\xi(\mathfrak{a}^\dagger)^2\bigr)\Bigr\}
   $$

   其中 $\mathfrak{a}$ 和 $\mathfrak{a}^\dagger$ 是谐振子的升降算子。若取 $\xi=r$ 为实数，证明 $S(r)$ 为标度变换，即 $S^\dagger(r)XS(r)$ 正比于 $X$，而 $S^\dagger(r)PS(r)$ 正比于 $P$，比例系数互为倒数，并求出比例系数。

2. 考虑在线性势中的粒子，哈密顿量为

   $$
   H=\frac{P^2}{2m}-\gamma X
   $$

   其中 $\gamma\in\mathbb{R}$ 为常数。

   1. 写出相互作用绘景下态矢量 $\bigl|\tilde{\psi}(t)\bigr\rangle$ 和时间演化算符 $\tilde{U}(t)$ 满足的微分方程。
   2. 该模型可以严格求解，下面给出解的形式，其中 $\alpha(t)$ 未确定：

      $$
      \tilde{U}(t)=\exp\left(-\frac{\mathrm{i}\alpha(t)}{\hbar}\right)\exp\left(\frac{i\gamma Pt^2}{2m\hbar}\right)\exp\left(\frac{i\gamma Xt}{\hbar}\right)
      $$

      试确定相因子 $\alpha(t)$，并给出 Schrödinger 绘景中的时间演化算符 $U(t)$。

3. 考虑氢原子模型，哈密顿量为

   $$
   H_0=\frac{P^2}{2\mu}-\frac{e^2}{R}
   $$

   加上 $z$ 方向匀强磁场，哈密顿量变为

   $$
   H=H_0+\omega\,(J_z+S_z)
   $$

   其中 $J_z$ 为总角动量的 $z$ 分量，$\bm{J}=\bm{L}+\bm{S}$。在 C.S.C.O.$\{H,L^2,S^2,J^2,J_z\}$ 中讨论该问题，假设初态为 $\bigl|n=1,l=1,s=1/2,j=3/2,m_j\bigr\rangle$，求演化后在 $t>0$ 时粒子处在能级 $\bigl|n',l',1/2,j',m_j'\bigr\rangle$ 的概率。

   **回忆者注：**本题中不应当把 $\omega$ 当做小量微扰做，应当严格求解。

4. 考虑二维谐振子，用谐振子的升降算符 $\mathfrak{a}_1,\mathfrak{a}_2$ 表示哈密顿量为：

   $$
   H_0=\hbar\omega\,(N_1+N_2+1)=\hbar\omega\,(\mathfrak{a}_1^\dagger\mathfrak{a}_1+\mathfrak{a}_2^\dagger\mathfrak{a}_2+1)
   $$

   在此基础上增加微扰项：

   $$
   H'=\lambda\,(\mathfrak{a}_1\mathfrak{a}_2^\dagger+\mathfrak{a}_1^\dagger\mathfrak{a}_2)
   $$

   求：

   1. 哈密顿量 $H=H_0+H'$ 可严格求解，求出第二激发态的能量本征值；
   2. 利用微扰论求出第二激发态的能量本征值，并与严格解比较。

5. 我们知道，时间反演算符对角动量的变换关系是

   $$
   \begin{gathered}
   \varTheta\bm{J}\varTheta^{-1}=-\bm{J}\\
   \bm{J}\varTheta\,|z+\rangle=-\varTheta\bm{J}\,|z+\rangle=-\frac{\hbar}{2}\varTheta\,|z+\rangle
   \end{gathered}
   $$

   因此 $\varTheta\,|z+\rangle\propto|z-\rangle$，时间反演算符将自旋 $1/2$ 粒子的自旋上态和自旋下态互相变换：

   $$
   \varTheta\,|z+\rangle=e^{i\alpha_+}\,|z-\rangle\,,\quad \varTheta\,|z-\rangle=e^{i\alpha_-}\,|z+\rangle
   $$

   其中 $\alpha_+$ 和 $\alpha_-$ 为实常数。做最简单的假定，若 $\alpha_+=\alpha_-=0$，则

   $$
   \varTheta\,|z+\rangle=|z-\rangle\,,\quad \varTheta\,|z-\rangle=|z+\rangle
   $$

   将时间反演算符作用在 $|x+\rangle$ 态上，得到

   $$
   \varTheta\,|x+\rangle=\frac{1}{\sqrt{2} }\bigl(\varTheta\,|z+\rangle+\varTheta\,|z-\rangle\bigr)=\frac{1}{\sqrt{2} }\bigl(|z-\rangle+|z+\rangle\bigr)=|x+\rangle
   $$

   同理可得 $\varTheta\,|x-\rangle=-\,|x-\rangle$，但这并不符合我们的预期。试求 $e^{i\alpha_+}$ 和 $e^{i\alpha_-}$ 的关系，使得对于任意方向的自旋态 $|n\pm\rangle$，时间反演算符的作用满足 $\varTheta\,|n\pm\rangle\propto|n\mp\rangle$。

6. 考虑匀强外磁场中的原子，定义赝动量

   $$
   \bm{K}=\bm{P}-q\bm{A}+q\bm{B}\times\bm{R}
   $$

   其中磁场沿 $z$ 方向

   $$
   \bm{B}=B\,\bm{e}_z,\quad \bm{A}=\frac{1}{2}\bm{B}\times\bm{R}
   $$

   1. 求赝动量各分量的对易关系；
   2. 定义平移算符

      $$
      U(\bm{a})=\exp\Bigl(-\frac{i\bm{a}\cdot\bm{K} }{\hbar}\Bigr)
      $$

      则 $U(\bm{a})$ 和 $U(\bm{b})$ 之间并不一定对易，具体地有

      $$
      U(\bm{a})U(\bm{b})=U(\bm{b})U(\bm{a})\exp\Bigl(-\frac{i(\bm{a}\times\bm{b})_z}{l^2}\Bigr)
      $$

      其中 $l=\sqrt{\frac{\hbar}{|q|B} }$，试证明之。

   **回忆者注：**考试过程中补充条件 $q<0$。
