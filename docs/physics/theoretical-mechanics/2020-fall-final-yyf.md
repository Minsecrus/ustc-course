---
title: "2020 年秋季学期理论力学期末试卷（袁业飞班）"
---

# 2020 年秋季学期理论力学期末试卷（袁业飞班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-yyf.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-yyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2020-fall-final-yyf/2020-fall-final-yyf.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2020-fall-final-yyf.pdf)

</div>

1. 质量、电量分别为 $m,q$ 的电荷在给定的电磁场中运动时的广义势能为：$V=q\phi(\vec r,t)-q\,\vec v\cdot\vec A(\vec r,t)$，其中 $\phi(\vec r,t)$，$\vec A(\vec r,t)$ 分别为标量势和矢量势，对应的电磁场分别为：$\vec E=-\vec\nabla\phi-\partial_t\vec A$；$\vec B=\vec\nabla\times\vec A$.

   1. 试求系统的哈密定量 $H\big(\vec r,\vec p;\vec A(\vec r,t),\phi(\vec r,t)\big)$，其中 $\vec A(\vec r,t)$，$\phi(\vec r,t)$ 为外场；
   2. 试根据正则方程求带电粒子在电磁场中的运动方程。

2. 电磁势 $\phi(\vec r,t)$，$\vec A(\vec r,t)$ 在如下的变换（规范变换）下保持电场和磁场（$\vec E,\vec B$）不变：$\vec A'=\vec A+\vec\nabla\psi$，$\phi'=\phi-\partial_t\psi$，其中 $\psi(\vec r,t)$ 为任一函数。在规范变换下，带电粒子的哈密顿量将发生变化（因为它是以电磁势作为外场，而不是直接以电磁场作为外场）。试说明规范变换等价于如下形式的正则变换：$\vec r\,'=\vec r$，$\vec p\,'=\vec p+q\vec\nabla\psi$。

   1. 证明以上相空间坐标变换的确是正则变换；
   2. 写出该正则变化的母函数（生成函数）；
   3. 写出新的哈密顿函数 $\widetilde H\big(\vec r\,',\vec p\,';\vec A(\vec r,t),\phi(\vec r,t)\big)$。

3. 讨论行星的运动。一质量为 $m$ 的质点在引力势 $V(r)=-\dfrac{k}{r}\ (k>0)$ 中做束缚态平面轨道运动 $(E<0)$，根据对称性，采用极坐标 $(r,\theta)$。

   1. 作用量 $I_r,I_\theta$ 分别定义为：$I_r\equiv\oint p_r(r)\,\mathrm{d} r$；$I_\theta\equiv\oint p_\theta(\theta)\,\mathrm{d}\theta$，环路积分沿着轨道积分。试根据位力（Virial）定理证明：$I_r+I_\theta=\oint k/r\,\mathrm{d} t$；
   2. 试根据求解哈密顿-雅克比方程，求解哈密度主函数 $W(r,\theta)=W_r(r)+W_\theta(\theta)$；
   3. 根据哈密顿主函数 $W_r(r),W_\theta(\theta)$，计算相应的作用量 $I_r,I_\theta$（你可能用到的公式：

   $$
   \int_{x_{\min} }^{x_{\max} }\frac{\sqrt{-a+2bx-x^2} }{x}\,\mathrm{d} x=\pi\big(b-\sqrt a\big),
   $$

   其中积分上下限为被积函数的两个根）。

**附录：可能用到的公式**

欧拉-拉格朗日方程：$\dfrac{\,\mathrm{d} }{\,\mathrm{d} t}\Big(\dfrac{\partial L}{\partial\dot q_\alpha}\Big)-\dfrac{\partial L}{\partial q_\alpha}=0$；哈密顿正则方程：$\dot q_\alpha=\dfrac{\partial H}{\partial p_\alpha}$，$\dot p_\alpha=-\dfrac{\partial H}{\partial q_\alpha}$

泊松括号的定义：$[f(q_\alpha,p_\alpha;t),g(q_\alpha,p_\alpha;t)]\equiv\sum_\alpha\Big(\dfrac{\partial f}{\partial q_\alpha}\dfrac{\partial g}{\partial p_\alpha}-\dfrac{\partial f}{\partial p_\alpha}\dfrac{\partial g}{\partial q_\alpha}\Big)$

总角度速度 $\vec\omega$ 在本体坐标系（随动惯性系）中的分量：

$$
\omega_x=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi;\quad
\omega_y=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi;\quad
\omega_z=\dot\varphi\cos\theta+\dot\psi
$$

刚体运动的欧拉方程：

$$
I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1,\quad
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1=N_2,\quad
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2=N_3
$$

正则变换（第一类母函数）：

$$
\,\mathrm{d} F_1(q,Q,t)=p\,\mathrm{d} q-P\,\mathrm{d} Q+\frac{\partial F_1}{\partial t}\,\mathrm{d} t
$$

哈密顿-雅克比方程：$\dfrac{\partial}{\partial t}S(q_\alpha,t)+H\Big(q_\alpha,\dfrac{\partial S}{\partial q_\alpha},t\Big)=0$

$$
S=-Et+W(q_\alpha)+A,\quad H\Big(q_\alpha,\frac{\partial W}{\partial q_\alpha}\Big)=E
$$

在笛卡尔坐标系 $(x,y,z)$，柱坐标系 $(r,\phi,z)$ 以及球坐标系 $(r,\theta,\phi)$ 中两点之间的距离分别为：

$$
\,\mathrm{d} s^2=\,\mathrm{d} x^2+\,\mathrm{d} y^2+\,\mathrm{d} x^2=\,\mathrm{d} r^2+r^2\,\mathrm{d}\phi^2+\,\mathrm{d} z^2=\,\mathrm{d} r^2+r^2\,\mathrm{d}\theta^2+r^2\sin^2\theta\,\mathrm{d}\phi^2
$$
