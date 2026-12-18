---
title: "2018 年秋季学期理论力学期末试卷（A 卷）"
---

# 2018 年秋季学期理论力学期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/2018-fall-final-a-answers) / [试题+答案](/physics/theoretical-mechanics/2018-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-a-2.pdf)

</div>

## 一、（25 分）

质量为 $m$ 的粒子在平方反比吸引力作用下运动，势能为 $V=-\alpha/r$。

1. 试以极坐标 $(r,\theta)$ 为广义坐标写出粒子的哈密顿函数；
2. 试证明 $p_\theta$ 以及下面的两个力学量 $F$ 和 $G$ 均为运动常数：

   $$
   F=p_rp_\theta\cos\theta-\left(p_\theta^2/r-m\alpha\right)\sin\theta,\qquad
   G=p_rp_\theta\sin\theta+\left(p_\theta^2/r-m\alpha\right)\cos\theta;
   $$

3. 设在 $\theta=\pi/2$ 处，$r=r_0$、$p_\theta=\sqrt{m\alpha r_0}$ 且 $p_r=\epsilon\sqrt{m\alpha/r_0}$，试由 (2) 问中的运动常数求解粒子的轨道方程。这里，$r_0,\epsilon$ 为正常数。

## 二、（10 分）

请问常数 $\alpha,\beta$ 满足什么条件使得变换 $Q=\alpha p/q$，$P=\beta q^2$ 是关于一个自由度系统的正则变换，并写出相应的生成函数 $F_1(q,Q)$。

## 三、（25 分）

一个带 $e$ 电荷的粒子限制在平面运动，受到中心力 $V=kr^2/2$ 以及垂直于平面的均匀磁场 $\vec B$ 的作用，磁场的矢势为 $\vec A=\vec B\times\vec r/2$。

1. 请在极坐标下建立关于哈密顿特征函数的哈密顿-雅可比方程，通过分离变量写出哈密顿特征函数的积分表达式；
2. 若初始 $t=0$ 时 $p_\theta=0$，讨论该系统的运动。

## 四、（20 分）

一维谐振子的哈密顿量为：$H=\dfrac{p^2}{2m}+\dfrac12m\omega^2x^2$，引入如下的复变量：

$$
a=\sqrt{\frac{m\omega}{2} }\left(x+i\frac{p}{m\omega}\right),\qquad a^*=\sqrt{\frac{m\omega}{2} }\left(x-i\frac{p}{m\omega}\right).
$$

1. 用 $a,a^*$ 来表示哈密顿量：$H=H(a,a^*)$；
2. 计算下列泊松括号 $[a,a^*]$，$[a,H]$，$[a^*,H]$ 的值；
3. 用泊松括号计算得到 $a(t),a^*(t)$ 随时间的演化方程并求解。

## 五、（20 分）

一个圆锥密度均匀为 $\rho$，底部的圆半径为 $R$，高为 $h$。

1. 求相对于圆锥顶点的主转动惯量 $I_1,I_2,I_3$。
2. 以圆锥顶点为固定点，求该重对称陀螺的拉氏量及三个守恒量方程。
3. 重对称陀螺也能均匀进动（章动角 $\theta$ 和进动角速度 $\dot\phi$ 保持不变）。以圆锥顶点为固定点，求该重对称陀螺可以均匀进动的角速度 $\dot\phi$，并给出均匀进动的存在性条件。

## 附录：可能用到的公式

欧拉-拉格朗日方程：$\dfrac{\,\mathrm{d} }{\,\mathrm{d} t}\left(\dfrac{\partial L}{\partial\dot q_\alpha}\right)-\dfrac{\partial L}{\partial q_\alpha}=0$；
哈密顿正则方程：$\dot q_\alpha=\dfrac{\partial H}{\partial p_\alpha}$，$\dot p_\alpha=-\dfrac{\partial H}{\partial q_\alpha}$

泊松括号的定义：$[f(q_\alpha,p_\alpha;t),g(q_\alpha,p_\alpha;t)]\equiv\sum_\alpha\left(\dfrac{\partial f}{\partial q_\alpha}\dfrac{\partial g}{\partial p_\alpha}-\dfrac{\partial f}{\partial p_\alpha}\dfrac{\partial g}{\partial q_\alpha}\right)$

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

哈密顿-雅克比方程：$\dfrac{\partial}{\partial t}S(q_\alpha,t)+H\left(q_\alpha,\dfrac{\partial S}{\partial q_\alpha},t\right)=0$

$$
S=-Et+W(q_\alpha)+A,\qquad H\left(q_\alpha,\frac{\partial W}{\partial q_\alpha}\right)=E
$$

在笛卡尔坐标系 $(x,y,z)$，柱坐标系 $(r,\phi,z)$ 以及球坐标系 $(r,\theta,\phi)$ 中两点之间的距离分别为：

$$
\,\mathrm{d} s^2=\,\mathrm{d} x^2+\,\mathrm{d} y^2+\,\mathrm{d} z^2=\,\mathrm{d} r^2+r^2\,\mathrm{d}\phi^2+\,\mathrm{d} z^2=\,\mathrm{d} r^2+r^2\,\mathrm{d}\theta^2+r^2\sin^2\theta\,\mathrm{d}\phi^2
$$
