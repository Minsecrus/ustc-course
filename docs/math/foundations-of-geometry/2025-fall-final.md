---
title: "2025 年秋季学期几何学基础期末试卷"
---

# 2025 年秋季学期几何学基础期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/foundations-of-geometry/2025-fall-final-answers) / [试题+答案](/math/foundations-of-geometry/2025-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/pdf/2025-fall-final.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/foundations-of-geometry/pdf/2025-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/foundations-of-geometry/raw/2025-fall-final.pdf)

</div>

## 一、（每问 4 分，满分 20 分）

已知空间向量 $u=(u_1,u_2,u_3)$，$v=(v_1,v_2,v_3)$ 满足

$$
|u|=10,\quad u\cdot v=98,\quad u\times v=(26,1,15)
$$

- (1) 求平面 $u_1x_1+u_2x_2+u_3x_3=0$ 与 $v_1x_1+v_2x_2+v_3x_3=0$ 的交线方程。

- (2) 求直线 $\{tu\mid t\in\mathbb{R}\}$ 和直线 $\{tv\mid t\in\mathbb{R}\}$ 张成的平面的方程。

- (3) 求 $\mathbb{RP}^2$ 中射影直线 $\{(x_1:x_2:x_3)\mid u_1x_1+u_2x_2+u_3x_3=0\}$ 与 $\{(x_1:x_2:x_3)\mid v_1x_1+v_2x_2+v_3x_3=0\}$ 的交点坐标。

- (4) 求 $\mathbb{RP}^2$ 中过点 $(u_1:u_2:u_3)$ 和点 $(v_1:v_2:v_3)$ 的射影直线方程。

- (5) 求向量 $u$ 与 $v$ 的夹角。

## 二、（满分 10 分）

判断函数 $xy=\frac{x}{\sqrt{3} }+\frac{1}{x}$ 的图像 $\mathcal{C}$ 是否是二次曲线？如果不是，请给出完整的证明。如果是，请完成下面问题。

- (1) 考虑平面二次曲线 $\mathcal{C}$：找到等距变换，使变换后曲线 $\mathcal{C}$ 的方程为标准形式之一（需要写出该标准形式）。
- (2) 考虑射影二次曲线 $\mathcal{C}$：写出曲线 $\mathcal{C}$ 方程的齐次化方程，并求曲线 $\mathcal{C}$ 的所有无穷远点的齐次坐标。

## 三、（满分 20 分）

对于任意非零向量 $(a,b,c)$，求 $\mathbb{R}^3$ 中直线 $l=\{(1,1,1)+t(a,b,c)\mid t\in\mathbb{R}\}$ 绕 $z$ 轴旋转所得到的曲面方程，并分类判断曲面类型。

## 四、（满分 15 分）

- (1) 求实数 $\lambda,\mu,\nu$ 使得 $(11,12,21)=\lambda(1,2,0)+\mu(2,0,4)+\nu(0,6,5)$。

- (2) 考虑 $\mathbb{RP}^2$ 中的点 $A_1=(1:0:0)$，$A_2=(0:1:0)$，$A_3=(0:0:1)$，$A_4=(1:2:1)$ 以及 $U=(1:2:0)$，$S=(2:0:4)$，$T=(0:6:5)$，$C=(11:12:21)$。求射影变换 $\Phi:\mathbb{RP}^2\to\mathbb{RP}^2$，使得

  $$
  \Phi(A_1)=U,\quad\Phi(A_2)=S,\quad\Phi(A_3)=T,\quad\Phi(A_4)=C
  $$

## 五、（满分 15 分）

- (1) 给出 $\mathbb{R}^3$ 上仿射变换的定义。
- (2) 设 $\mathcal{S}$ 为 $\mathbb{R}^3$ 中某双叶双曲面，证明：$G(\mathcal{S})=\{\text{仿射变换}\,T:\mathbb{R}^3\to\mathbb{R}^3\mid T(\mathcal{S})=\mathcal{S}\}$ 在映射复合下构成一个群。
- (3) 设 $p,q$ 为 $\mathcal{S}$ 上任意两点，证明：存在 $\pm T\in G(\mathcal{S})$，使得 $T(p)=q$。

## 六、（满分 20 分）

- (1) 设 $T:\mathbb{R}^2\to\mathbb{R}^2$ 为保定向等距变换（即平面刚体变换）。求证：$T$ 要么是（沿平面某向量的）平移，要么是（以平面某点为中心的）旋转。

- (2) 设 $T:\mathbb{R}^3\to\mathbb{R}^3$ 为保定向等距变换（即空间刚体变换）。求证：存在直线 $l$，使得 $T=\tau_a\circ R_{l,\theta}$，其中 $R_{l,\theta}$ 表示以直线 $l$ 为轴、（从正向看过去）逆时针旋转角度 $\theta$ 的变换，$a$ 是 $\mathbb{R}^3$ 中一个平行于 $l$ 方向的向量，$\tau_a$ 为沿着向量 $a$ 的平移。

  （于是每个空间刚体变换 $T$ 都是绕某个不动轴（即满足 $T(L)=L$ 的直线 $L$）的“螺旋运动”）

- (3) 考虑空间刚体变换 $T=\tau_b\circ R_{\omega,\alpha}$，其中 $\alpha\in(0,2\pi)$，$R_{\omega,\alpha}$ 是“绕过原点且方向为单位向量 $\omega$ 的直线，逆时针转角度 $\alpha$”的旋转，$\tau_b$ 为沿向量 $b$（不必是 $\omega$ 方向）的平移。由第 (2) 问知 $T$ 实际上是一个绕某个不动轴 $L$ 的螺旋运动。求证：$L$ 的方程为

  $$
  L=\left\{\frac12\left(b+\frac{\omega\times b}{\tan(\alpha/2)}\right)+t\omega\;\middle|\;t\in\mathbb{R}\right\}
  $$
