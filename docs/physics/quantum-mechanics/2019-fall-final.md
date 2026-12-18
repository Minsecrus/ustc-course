---
title: "2019 年秋季学期量子力学（A）期末试卷"
---

# 2019 年秋季学期量子力学（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2019-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2019-fall-final.pdf)

</div>

## 一、简答题（20 分，每题 4 分）

1. 某一维量子力学体系遵从的薛定谔方程在位置表象中可写为：

   $$
   i\hbar\frac{\partial}{\partial t}\psi(x,t)=\left[-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x^2}+Kx\right]\psi(x,t)
   $$

   式中 $K$ 为一非零常数，$-\infty<x<+\infty$. 倘若改取动量表象，请写出相应的薛定谔方程.

2. 设线性算符 $\hat a$ 与其厄米共轭 $\hat a^\dagger$ 满足代数关系 $\hat a\hat a^\dagger+\hat a^\dagger\hat a=1$，$(\hat a)^2=(\hat a^\dagger)^2=0$. 请问 $\hat a$ 是否有资格作为某量子力学体系的力学量算符？

3. 考虑在中心力场 $V(r)$ 中运动的、自旋为 $\dfrac12$ 的微观粒子，$V(r)\neq\alpha/r$. 倘若在其 Hamilton 算符中计及自旋、轨道耦合项，请写出所有可能的守恒量算符？

4. 某量子力学体系的哈密顿算符的本征值方程是：

   $$
   \hat H|n\rangle=-\frac1n E_0|n\rangle,\qquad n=1,\ 2,\ 3,\ \cdots
   $$

   式中 $E_0$ 为一具有能量量纲的正常数. 现设 $t=0$ 时刻体系处在叠加态：

   $$
   |\psi(0)\rangle=\frac{1}{2\sqrt2}|1\rangle+\frac12|2\rangle-\frac{5}{2\sqrt{10} }|3\rangle
   $$

   若在此态下测量体系的能量，请问其期望值是多少？

5. 假设二电子构成的全同费米子体系处于自旋单态：

   $$
   |\Psi\rangle=\frac{1}{\sqrt2}\bigl(|\uparrow,\downarrow\rangle-|\downarrow,\uparrow\rangle\bigr)
   $$

   在此态下若测得一电子自旋角动量 $s_{1z}$ 的取值为 $\hbar/2$，请问另一电子自旋角动量 $s_{2z}$ 可能的测量值有哪些？

## 二、单项选择题（20 分，每题 5 分）

1. 设质量为 $\mu$ 的非相对论性微观粒子粒子处在定态波函数

   $$
   \psi_E(\vec r,\ t)=A\sin(\vec p\cdot\vec r/\hbar)\exp(-iEt/\hbar)
   $$

   描写的量子态下，请问如下说法中哪一个正确？

   - (A) 粒子具有确定的能量 $E$ 和动量 $\vec p$.
   - (B) $E=\dfrac{\vec p^{\,2} }{2\mu}$.
   - (C) 粒子的能量、动量均无确定的测量值，且 $E\neq\dfrac{\vec p^{\,2} }{2\mu}$.
   - (D) 虽然粒子具有确定的能量 $E$，但其动量有 $\vec p$ 与 $-\vec p$ 两个可能的测量值.

2. 质量为 $\mu$、电量为 $q$ 的带电粒子处在矢势为 $\vec A$ 的外磁场中，$\vec B=\nabla\times\vec A$，其速度算符定义为：

   $$
   \hat{\vec v}=\frac1\mu\left(\hat{\vec P}-\frac qc\vec A\right)
   $$

   式中 $\hat{\vec P}$ 是体系的正则动量算符. 请问如下候选答案中，哪一个是粒子速度的笛卡尔直角分量算符服从的对易关系？

   - (A) $[\hat v_i,\ \hat v_j]=0$
   - (B) $[\hat v_i,\ \hat v_j]=i\hbar\epsilon_{ijk}A_k$
   - (C) $[\hat v_i,\ \hat v_j]=\dfrac{i\hbar q}{\mu^2c}\epsilon_{ijk}B_k$
   - (D) $[\hat v_i,\ \hat v_j]=i\hbar\delta_{ij}$

3. 考虑自旋为 $\dfrac12$ 的费米子. 假设对其自旋角动量 $\vec S=\hbar\vec\sigma/2$ 沿单位基矢

   $$
   \vec n=\frac{1}{\sqrt2}(\vec e_x+\vec e_z)
   $$

   方向的分量 $\vec S\cdot\vec n$ 完成了一次测量，得到了测量值 $\hbar/2$. 倘若紧接着对 $S_y$ 进行一次测量，请问获得测量值为 $\hbar/2$ 的概率是多少？

   - (A) $\dfrac12$
   - (B) $-\dfrac12$
   - (C) $0$
   - (D) $\dfrac14$

4. 考虑由二电子构成的全同费米子体系. 若体系的自旋态波函数在泡利表象中表为：

   $$
   \chi(1,2)=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\\0\end{pmatrix}\otimes\begin{pmatrix}0\\1\end{pmatrix}-\begin{pmatrix}0\\1\end{pmatrix}\otimes\begin{pmatrix}1\\0\end{pmatrix}\right]
   $$

   请问下列候选者中哪一个有资格担当体系的空间波函数？

   - (A) $\Psi(\vec r_1,\vec r_2)=\psi(\vec r_1)\varphi(\vec r_2)$
   - (B) $\Psi(\vec r_1,\vec r_2)=\varphi(\vec r_1)\psi(\vec r_2)$
   - (C) $\Psi(\vec r_1,\vec r_2)=\psi(\vec r_1)\psi(\vec r_2)$
   - (D) $\Psi(\vec r_1,\vec r_2)=\dfrac{1}{\sqrt2}\bigl[\psi(\vec r_1)\varphi(\vec r_2)-\varphi(\vec r_1)\psi(\vec r_2)\bigr]$

## 三、计算题（四道题目中任选三题，共 60 分，每题 20 分. 若四题全做，则仅考虑前三题的分数，第四题的分数不再重复计入）

1. 一个质量为 $\mu$ 的粒子处在线性中心力场 $V(r)=Kr$ 中，设其量子态由定态波函数

   $$
   \psi_E(\vec r)=\frac{u(r)}{r}\mathscr{Y}_{lm}(\theta,\phi)
   $$

   描写.  1 引入无量纲的径向坐标 $\rho=r/r_0$，$r_0:=\sqrt[3]{\dfrac{\hbar^2}{2\mu K} }$，请证明径向薛定谔方程可表为：

   $$
   \left[-\frac{d^2}{d\rho^2}+\frac{l(l+1)}{\rho^2}+\rho\right]u(\rho)=\varepsilon u(\rho)
   $$

   并把无量纲能量本征值 $\varepsilon$ 用 $E$ 表出（5 分）.  2 请分析 $\rho\sim0$ 情形下径向波函数 $u(\rho)$ 的渐近行为（5 分）.  3 请以 $\exp(-\alpha\rho)$ 作为 $u(\rho)$ 在 $\rho\to\infty$ 情形下的压制因子构造合理的束缚态试探波函数（约定变分参数 $\alpha>0$），使用变分法求 $\varepsilon$ 的近似值（10 分）.

2. 设一维无限深势阱的势能为

   $$
   V(x)=\begin{cases}0, & 0\le x\le a\\ \infty, & x<0\ \text{or}\ x>a\end{cases}
   $$

   处在该势阱中的粒子的能量本征值记作 $E_j$，相应的本征态记作 $|\varphi_j\rangle$，$j=1,\ 2,\ \cdots$. 势阱中存在匀强磁场 $\boldsymbol{B}=B\vec e_z$，式中 $\vec e_z$ 表示 $z$ 轴方向单位矢量. 设想有一个自旋为 $\dfrac12$ 的电中性旋量粒子处在这样的环境中，其总磁矩可以表为 $\boldsymbol{\mu}=\gamma\boldsymbol{S}$，这里 $\gamma$ 是常数，$\boldsymbol{S}$ 为粒子的自旋角动量. 设 $t=0$ 时刻粒子的初始量子态为：

   $$
   |\psi(0)\rangle=\frac{1}{\sqrt2}\bigl[|\varphi_1\rangle\otimes|x+\rangle+|\varphi_2\rangle\otimes|x-\rangle\bigr]
   $$

   式中 $|x+\rangle$ 与 $|x-\rangle$ 分别是自旋角动量分量算符 $S_x$ 属于本征值 $\dfrac\hbar2$ 与 $-\dfrac\hbar2$ 的本征态矢量.  1 请写出 $t\ (t>0)$ 时刻粒子的态矢量 $|\psi(t)\rangle$（10 分）.  2 若在 $t$ 时刻测量粒子的自旋角动量 $S_x$，得到结果 $\dfrac\hbar2$ 的概率是多少？

3. 假设自由空间中有两个质量为 $m$、自旋为 $\dfrac12$ 的全同粒子，它们之间的相互作用可由按如下自旋相关势描述

   $$
   V(r,\ \vec\sigma_1,\ \vec\sigma_2)=-kr^2\vec\sigma_1\cdot\vec\sigma_2
   $$

   其中 $r$ 为两粒子之间的距离，$k>0$ 为常量，而 $\vec\sigma_1$ 和 $\vec\sigma_2$ 分别是描写两个粒子自旋角动量的泡利算符.  1 请写出该两粒子体系的一组力学量算符完备集（5 分）.  2 请给出该体系各束缚定态的能级和相应的简并度（10 分）.  3 请写出该体系基态，并请注明相应的量子数（5 分）.

4. 设质量为 $\mu$、能量为 $E$ 的粒子在球方势阱的势场

   $$
   V(r)=\begin{cases}-V_0, & 0\le r\le a\\ 0, & a<r<\infty\end{cases}
   $$

   中发生了弹性碰撞. 请使用一级玻恩近似， 1 计算微分散射截面并将其用球贝塞尔函数表出（10 分）.  2 计算总截面（10 分）.

   **Hint：**球贝塞尔函数的显示表达式为，

   $$
   j_n(\xi)=(-1)^n\xi^n\left(\frac1\xi\frac{d}{d\xi}\right)^n\left(\frac{\sin\xi}{\xi}\right),\qquad n=0,\ 1,\ 2,\ 3,\ \cdots
   $$

   其中 $j_0(\xi)$，$j_1(\xi)$ 满足的几个定积分公式是：

   $$
   \begin{aligned}
   \int_0^\alpha\xi^2\left[j_0(\xi)\right]^2d\xi&=\frac12\left[\alpha-\frac12\sin(2\alpha)\right],\\
   \int_0^\alpha\frac1\xi\left[j_1(\xi)\right]^2d\xi&=\frac{1}{8\alpha^4}\left[2\alpha^4-2\alpha^2+2\alpha\sin(2\alpha)+\cos(2\alpha)-1\right],\\
   \int_0^\alpha\xi^2\left[j_1(\xi)\right]^2d\xi&=\frac{1}{4\alpha}\left[\alpha\sin(2\alpha)+2\cos(2\alpha)+2\alpha^2-2\right].
   \end{aligned}
   $$
