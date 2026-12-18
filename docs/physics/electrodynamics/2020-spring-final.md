---
title: "2020 年春季学期电动力学期末试卷"
---

# 2020 年春季学期电动力学期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2020-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2020-spring-final-2.docx)

</div>

1. （15 分）有一内外半径 $r_1$ 和 $r_2$ 的空心介质球，介质电容率为 $\varepsilon$，使介质内均匀带静止自由电荷 $\rho_f$，求（1）空间各点的电场；（2）极化体电荷和极化面电荷分布。

2. （10 分）一半径为 $a$ 的带电圆环，总电荷量为 $q$，以环心 $O$ 为原点，环的几何轴为 $z$ 轴（如下图所示），环上单位长度的电荷量为 $\lambda = \dfrac{q}{2\pi a}(1 + \cos\varphi)$，试求：这环上电荷的电偶极矩 $\vec{p}$ 和电四极矩 $\bm{Q}$。

   <div class="tikz-fig"><img src="/assets/physics/electrodynamics/2020-spring-final-fig-01.svg" alt="图 1" /></div>

3. （15 分）半径为 $R_0$、处于理想迈斯纳态的超导球处于均匀磁场 $H_0$ 中，求外部真空中的磁场分布，以及球面的超导电流密度。

4. （15 分）一电偶极子位于球坐标系的原点 $O$，它的电偶极矩为 $\bm{p} = p_0 \cos\omega t\,\bm{e}_x$，试求它在 $r \gg \lambda = 2\pi c/\omega$ 处的 $P(r, \theta, \varphi)$ 点产生的辐射场的（1）矢势；（2）磁场强度和电场强度；（3）能流密度和辐射总功率。

5. （10 分）已知海水的 $\mu_r = 1$，$\sigma = 1\ \mathrm{S\cdot m^{-1} }$，$\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H\cdot m^{-1} }$，$\varepsilon_0 \approx 8.854 \times 10^{-12}\ \mathrm{F\cdot m^{-1} }$，海水的 $\varepsilon_r$ 的数量级在 $10^1$，试计算频率 $\nu$ 分别为 $50\ \mathrm{Hz}$，$10^6\ \mathrm{Hz}$ 和 $10^9\ \mathrm{Hz}$ 的三种电磁波在海水中的透入深度。

6. （25 分）一无限长直导线在惯性系 $\Sigma'$ 中静止，这导线上带有均匀电荷，单位长度的电荷量为 $\lambda_0$。已知 $\Sigma'$ 系以匀速 $\bm{v}$ 相对于 $\Sigma$ 系（实验室系）运动，$\bm{v}$ 与带电直线平行。（1）试写出 $\Sigma$ 中的电场强度和磁感应强度；（2）在 $\Sigma'$ 系和在 $\Sigma$ 系中，与导线有关的电荷量密度和电流密度各是多少？（3）在 $\Sigma$ 系中，试由电荷量密度和电流密度直接计算电场强度和磁感应强度，并与前面得出的结果比较。

**以下七、八两题任选一题，按照得分高的题目给分：**

1. （10 分）无限长矩形波导管，在 $z = 0$ 处被一块垂直插入的理想导体平板完全封闭，求在 $z = -\infty$ 到 $z = 0$ 这段管内可能存在的波模。

2. （10 分）写出圆柱谐振腔（半径为 $a$，高度为 $h$）中的 $\mathrm{TM}_{010}$ 模电磁场的表达式。并画出场分量与半径 $r$ 的关系曲线。试用公式说明，对于储存环上的 $\mathrm{RF}$ 腔，为什么采用 $\mathrm{TM}_{010}$ 模适用于加速带电粒子。

附：

$$
\begin{aligned}
\left(k^2 + \frac{\partial^2}{\partial z^2}\right)\vec{E}_T
    &= \frac{\partial}{\partial z}\nabla_T E_z + j\omega\mu\,\vec{\alpha}_z \times \nabla_T H_z \\[10pt]
  \left(k^2 + \frac{\partial^2}{\partial z^2}\right)\vec{H}_T
    &= \frac{\partial}{\partial z}\nabla_T H_z - j\omega\varepsilon\,\vec{\alpha}_z \times \nabla_T E_z
\end{aligned}
$$

<div class="tikz-fig"><img src="/assets/physics/electrodynamics/2020-spring-final-fig-02.svg" alt="图 2" /></div>

1.25

| $m/n$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| $0$ | $2.405$ | $5.520$ | $8.65$ | $11.79$ |
| $1$ | $3.832$ | $7.016$ | $10.17$ | $13.32$ |
| $2$ | $5.136$ | $8.417$ | $11.62$ | $14.80$ |
| $3$ | $6.379$ | $9.761$ | $13.02$ | $16.22$ |

附录：直角坐标基矢与球坐标基矢变换关系：

$$
\begin{bmatrix}
  e_x \\
  e_y \\
  e_z
\end{bmatrix}
=
\begin{bmatrix}
  \sin\theta\cos\phi & \cos\theta\cos\phi & -\sin\phi \\
  \sin\theta\sin\phi & \cos\theta\sin\phi & \cos\phi \\
  \cos\theta & -\sin\theta & 0
\end{bmatrix}
\begin{bmatrix}
  e_r \\
  e_\theta \\
  e_\phi
\end{bmatrix}
$$
