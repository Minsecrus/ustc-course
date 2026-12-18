---
title: "2016 年春季学期电动力学期末试卷"
---

# 2016 年春季学期电动力学期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/electrodynamics/2016-spring-final-answers) / [试题+答案](/physics/electrodynamics/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2016-spring-final.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2016-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2016-spring-final.pdf)

</div>

## 第一题（25 分）

介电常数为 $\varepsilon$ 的无限大均匀介质中有匀强电场 $\vec{E}_0$，现在挖去一个半径为 $a$ 的球体。求空间各处静电势的分布。

## 第二题（25 分）

设真空中有两块相互平行的无限大平板导体，其相邻的两面上存在面电荷和面电流，面电荷密度分别为 $\sigma$ 和 $-\sigma$，面电流密度分别为 $\vec{\alpha}$ 和 $-\vec{\alpha}$，若能找到一个参考系，其中只有电场而没有磁场。

- (1) 试给出 $\sigma$、$\vec{\alpha}$ 应满足的条件；
- (2) 给出该参考系的速度；
- (3) 求出该参考系中的电场。

## 第三题（18 分）

相距为 $2a$ 的两个点电荷 $+e$ 和 $-e$ 绕着二者连线中心在 $xy$ 平面内作匀速圆周运动，角速度为 $\omega$（设 $d\ll c/\omega$）（原文如此）。

- (1) 辐射主要来自哪个多极矩？
- (2) 试求辐射功率的角分布；
- (3) 试计算总的辐射功率；
- (4) 如果在 $z=-b$ 处放一无限大的理想导体平板（设 $b\ll c/\omega$），试问辐射主要来自哪个多极矩？请简述理由。

<div class="tikz-fig"><img src="/assets/physics/electrodynamics/2016-spring-final-fig-01.svg" alt="图 1" /></div>

## 第四题（20 分）

边长为 $a=8\ \mathrm{cm}$ 和 $b=6\ \mathrm{cm}$ 的矩形波导管（如图）被用来**以横磁（TM）模式传输电磁波，TM 模意指磁场与传播方向（此处为 $z$ 方向）垂直**。假设管壁均为理想导体。

**提示：如果前两问未解出，你仍可以利用所带 A4 纸上的公式直接求解下面的问题。**

<div class="tikz-fig"><img src="/assets/physics/electrodynamics/2016-spring-final-fig-02.svg" alt="图 2" /></div>

- (1) 请由 Maxwell 方程证明：电磁波以 TM 模在波导管中传输时电磁场的 $x$、$y$ 分量可以由 $E_z$ 的一阶导数表示出来，写出这些关系式；
- (2) 由边界条件以及 $E_z$ 的波动方程导出 $E_z$ 的表达式；
- (3) 试证明频率为 $f=4\times10^9\ \mathrm{Hz}$ 的电磁波在波导管中能以 TM 模传输；
- (4) 求频率为 $f=4\times10^9\ \mathrm{Hz}$ 的电磁波以 TM 模传输时的色散关系（即 $\omega$ 与波数 $k$ 的关系），由此给出其相速度 $v_p$ 以及群速度 $v_g$（表示为光速 $c$ 的倍数）；二者乘积 $v_pv_g$ 等于多少？
- (5) 如果电磁波以 TM 模形式传输，试问其最低截止频率 $f_c$ 等于多少？对于频率恰好等于最低截止频率一半的电磁波，其衰减长度约为多少厘米？（衰减长度定义为功率减小为最初数值的 $1/e$ 的长度）。

## 第五题  简答题（12 分）

- (1) 假如你发明了一个函数 $\varphi_0(\vec{r},t)$，并以你的姓氏定义一种规范：$\varphi(\vec{r},t)=\varphi_0(\vec{r},t)$（对于任意的 $\vec{r}$ 和 $t$）。试问：对于**任意**电磁势 $(\varphi,\vec{A})$，是否可以通过规范变换

  $$
  \varphi'=\varphi-\partial_t\psi,\quad \vec{A}'=\vec{A}+\nabla\psi
  $$

  使 $(\varphi',\vec{A}')$ 满足你所定义的规范？如果可以，给出一种找到相应规范函数 $\psi$ 的方法，如果不可以，请给出你的理由；

- (2) 假如你发明了一个函数 $\vec{A}_0(\vec{r},t)$，并以你的姓氏定义一种规范：$\vec{A}(\vec{r},t)=\vec{A}_0(\vec{r},t)$（对于任意的 $\vec{r}$ 和 $t$）。试问：对于**任意**电磁势 $(\varphi,\vec{A})$，是否可以通过规范变换

  $$
  \varphi'=\varphi-\partial_t\psi,\quad \vec{A}'=\vec{A}+\nabla\psi
  $$

  使 $(\varphi',\vec{A}')$ 满足你所定义的规范？如果可以，给出一种找到相应规范函数 $\psi$ 的方法，如果不可以，请给出你的理由；

- (3) 设两个事件 $A$ 和 $B$ 在 $K$ 系中的时空坐标分别为（仅考察一维情形）

  $$
  (ct_A,x_A)=(2,4),\qquad (ct_B,x_B)=\bigl(4\sqrt{3},6\bigr)
  $$

  各量均以“米”为单位。是否可以找到一个参考系使得这两个事件同时或者同地发生？如果不可以，请说明理由，如果可以，找出一个这样的参考系；

- (4) 考察总电量为 $Q$ 的均匀带电球面，其半径 $R(t)$ 随时间周期性变化

  $$
  R(t)=R_0(2+\sin\omega t)
  $$

  球面上的电荷显然作加速运动，但该系统不会发出辐射。为什么？电磁场能量的最大与最小值之比等于多少？
