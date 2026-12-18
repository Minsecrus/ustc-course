---
title: "2019 年秋季学期理论力学期中试卷"
---

# 2019 年秋季学期理论力学期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/2019-fall-midterm-answers) / [试题+答案](/physics/theoretical-mechanics/2019-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-3.pdf)

</div>

### 一、（20%）

弹性圈的自然长度为 $l_0$，劲度系数为 $k$，质量为 $m$，水平地套在垂直放置的光滑锥面上，锥顶朝上，锥顶角为 $2\alpha$。利用虚功原理，求在平衡时圆锥顶点与弹性圈所在平面的距离。

<div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-midterm-fig-01.svg" alt="图 1" /></div>

### 二、（20 分）

两个质点构成的系统拉氏量为

$$
L = \frac{1}{2}m_1\dot{\vec{r} }_1^{\,2} + \frac{1}{2}m_2\dot{\vec{r} }_2^{\,2} - V(\vec{r}_1 - \vec{r}_2)
$$

- (1) 证明伽利略推动

  $$
  \vec{r}_i \to \vec{r}_i + \vec{v}_0 t
  $$

  是准对称变换，其中 $\vec{v}_0$ 是常数。
- (2) 求此变换对应的诺特守恒量。

### 三、（20 分）

自聚焦光线具有轴对称的折射率

$$
n = n_0\sqrt{1 - \alpha^2 r}
$$

柱坐标 $(r, \theta, z)$ 中，$z$ 为光纤轴向坐标，$r$ 为点到光纤中轴的距离。

设在光纤中传播的光线轨迹为 $r = r(z),\,\theta = \theta(z)$。利用费马原理写出相应的拉氏量和拉氏方程。

### 四、（20 分）

在库伦势 $V = \dfrac{\alpha}{r}$ 中运动的带电粒子，作平面运动，$(r, \theta)$ 为平面的极坐标。令广义坐标 $u = \dfrac{1}{r}$，利用莫培督原理，求粒子的轨迹 $u = u(\theta)$ 满足的方程。

### 五、（20%）

考虑弦的横向振动 $\psi = \psi(t, x)$（$x \in [-a, a]$），在小曲率近似下，Lagrange 密度为

$$
\mathcal{L} = \frac{1}{2}\rho(\partial_t \psi)^2 - \frac{1}{2}Y(\partial_x \psi)^2
$$

设弦的两端固定，则任意时刻弦的形状可写成 $(x^2 - a^2)f(x)$，低频近似下可展开为

$$
\psi(t, x) = q_1(t)(x^2 - a^2) + q_2(t)(x^2 - a^2)x
$$

其中 $q_1(t),\,q_2(t)$ 为展开系数，可作为描述弦振动的广义坐标。

- (1) 求拉氏量 $L(t, q, \dot{q})$。
- (2) 写出 $q_1(t),\,q_2(t)$ 满足的运动方程。
