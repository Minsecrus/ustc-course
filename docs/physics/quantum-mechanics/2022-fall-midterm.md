---
title: "2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）"
---

# 2022 年秋季学期量子力学（A）期中试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2022-fall-midterm-answers) / [试题+答案](/physics/quantum-mechanics/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2022-fall-midterm-3.pdf)

</div>

**说明与提示：**

1. 共 4 题，每题 25 分，总分 100.
2. Levi-Civita 全反对称张量满足的恒等式是：$\epsilon_{ijk}\epsilon_{imn}=\delta_{jm}\delta_{kn}-\delta_{jn}\delta_{km}$.
3. 海维赛德阶梯函数 $\theta(s)$ 的定义是：

   $$
   \theta(s)=\begin{cases}1, & s>0\\ 0, & s<0\end{cases}
   $$

   它具有重要性质：$\dfrac{d\theta(s)}{ds}=\delta(s)$.

1. 某一维量子力学粒子在 $t=0$ 时刻的状态由波函数

   $$
   \Psi(x,\,0)=Ax^2(a-x)^2\theta(x)\theta(a-x)
   $$

   此处 $\theta(s)$ 为海维赛德阶梯函数.

   1（5 分）计算归一化常数 $A$.

   2（10 分）分别求出此量子态下粒子位置坐标与动量的平均值.

   3（10 分）计算位置坐标与动量的不确定度，检验海森堡测不准关系.

2. 质量为 $m$ 的一维量子力学粒子在 $\delta$-势阱中运动：

   $$
   V(x)=-\frac{\hbar^2g^2}{2m}\delta(x),\qquad g>0
   $$

   1（10 分）证明此体系可以处于束缚定态，相应的能量本征值与波函数分别是：

   $$
   E_0=-\frac{\hbar^2g^4}{8m},\qquad \psi_0(x)=\frac{g}{\sqrt{2} }\exp\bigl[-g^2|x|/2\bigr]
   $$

   2（5 分）倘若粒子的能量本征值 $E>0$，体系也可以处于如下散射定态：

   $$
   \psi(x)=\frac{1}{\sqrt{2\pi} }\theta(-x)\left[e^{ikx}-\frac{g^2}{g^2+2ik}e^{-ikx}\right]+\frac{1}{\sqrt{2\pi} }\theta(x)\frac{2ik}{g^2+2ik}e^{ikx}
   $$

   3（5 分）假设初始时刻粒子处于束缚定态，$\psi(x,t)\big|_{t=0}=\psi_0(x)$. 倘若此时势阱强度参数发生突变 $g\to g'=ng$，但波函数保持不变（约定 $n>1$）. 此时测量粒子能量获得测量值大于零的概率是多少？

   4（5 分）同3题设，计算势阱强度突变前后体系能量系综平均值的差值.

3. 一维量子力学简谐振子由哈密顿算符：

   $$
   \hat{H}=\frac{\hat{p}^2}{2m}+\frac{1}{2}m\omega^2\hat{x}^2
   $$

   描写.

   1（15 分）计算对易子 $\bigl[\hat{H},\,\hat{p}\hat{x}\bigr]$. 利用计算结果证明在任一束缚定态 $\ket{n}$ 下简谐振子动能项与势能项的系综平均值相等.

   2（10 分）倘若简谐振子处在量子态 $\ket{\psi}=\sqrt{\dfrac{1}{3} }\ket{0}+\sqrt{\dfrac{2}{3} }\ket{2}$，请分别计算简谐振子动能与势能的系综平均值.

4. 考虑两个彼此独立的简谐振子哈密顿算符 $\hat{H}_\pm$，

   $$
   \hat{H}_\pm=\hbar\left(\hat{N}_\pm+\frac{1}{2}\right),\qquad\hat{N}_\pm=\hat{a}\ad_\pm\hat{a}_\pm,\qquad[\hat{a}_\pm,\,\hat{a}\ad_\pm]=1
   $$

   1（15 分）利用 $\hat{a}_\pm$ 与 $\hat{a}\ad_\pm$ 构造如下线性厄米算符：

   $$
   \begin{gathered}
   \hat{J}_1=\frac{\hbar}{2}\bigl(\hat{a}\ad_+\hat{a}_-+\hat{a}\ad_-\hat{a}_+\bigr),\quad\hat{J}_2=\frac{\hbar}{2i}\bigl(\hat{a}\ad_+\hat{a}_--\hat{a}\ad_-\hat{a}_+\bigr),\\
   \hat{J}_3=\frac{\hbar}{2}\bigl(\hat{a}\ad_+\hat{a}_+-\hat{a}\ad_-\hat{a}_-\bigr)
   \end{gathered}
   $$

   请证明它们可以诠释为某量子力学体系的角动量算符，且角动量平方算符可表为：

   $$
   \hat{J}^2=\frac{\hbar^2}{4}\hat{N}\bigl(\hat{N}+2\bigr)
   $$

   式中 $\hat{N}=\hat{N}_++\hat{N}_-$.

   2（10 分）占有数算符 $\hat{N}_\pm$ 的归一化共同本征态是：

   $$
   \ket{n_+,n_-}=\frac{(\hat{a}\ad_+)^{n_+}(\hat{a}\ad_-)^{n_-} }{\sqrt{n_+!\;n_-!} }\ket{0}
   $$

   式中 $\ket{0}$ 是具有性质 $\hat{a}_\pm\ket{0}=0$ 的真空态，$n_\pm$ 是两个非负整数. 请证明 $\ket{n_+,n_-}$ 也可以诠释为 $\bigl(\hat{\bm J}^2,\,\hat{J}_3\bigr)$ 的共同本征态，求出相应的本征值并确定相应的角量子数和磁量子数.
