---
title: "2016 年秋季学期理论力学期末试卷"
---

# 2016 年秋季学期理论力学期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/2016-fall-final-answers) / [试题+答案](/physics/theoretical-mechanics/2016-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2016-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2016-fall-final.pdf)

</div>

1. （20 分）在有心力场中由于对称性，质点的轨道位于一个平面内，不妨假设该平面为 $xy$ 平面。试求质点在有心力场 $V=\frac{1}{2}kr^2=\frac{1}{2}k(x^2+y^2)$ 中的运动轨道，其中 $k$ 为常数。

2. （20 分）已知一维系统的拉格朗日函数为（其中 $m,g,\gamma$ 均是大于 0 的常数）：

   $$
   L(q,\dot{q},t)=e^{\gamma t}\left(\frac{1}{2}m\dot{q}^2-mgq\right)
   $$

   这个拉格朗日函数可用于描述一个质量为 $m$ 的质点，在势场 $V(q)=mgq$ 中做一维运动、且受到正比于其速度的阻力 $-m\gamma\dot{q}$ 的情况。

   - (1) 求系统的哈密顿函数；
   - (2) 证明变换 $Q=q,\ P=p+\frac{mg}{\gamma}e^{\gamma t}$ 为正则变换，并得到母函数 $F(q,P,t)$；
   - (3) 求正则变换之后的哈密顿函数 $K(Q,P,t)$，并由 $K$ 给出正则方程，进一步求解 $q(t)$，其中初始条件为：$q(t=0)=q_0,\ \dot{q}(t=0)=0$。

3. （20 分）$xy$-平面中质量为 $m$ 的带电谐振子在磁场中运动时拉氏量可以写成

   $$
   L\bigl(t,\vec{r},\dot{\vec{r} }\bigr)=\frac{1}{2}m\dot{\vec{r} }^{\,T}A(t)\dot{\vec{r} }-\frac{1}{2}m\omega_0^2\vec{r}^{\,T}A(t)\vec{r}=\sum_{i,j=1}^{2}\frac{1}{2}m\bigl(A_{ij}\dot{r}_i\dot{r}_j-\omega_0^2A_{ij}r_ir_j\bigr)
   $$

   其中 $\vec{r}=(x,y)^T\equiv(r_1,r_2)^T$ 是振子的直角坐标，转动矩阵 $A$（$A^{-1}=A^T=A,\ A^2=1$）为实对称矩阵，定义为：

   $$
   A(t)=\begin{pmatrix}\sin\omega_Lt & \cos\omega_Lt\\ \cos\omega_Lt & -\sin\omega_Lt\end{pmatrix}
   $$

   - (1) 写出广义动量 $\vec{p}$ 的表达式；
   - (2) 作勒让德变换，写出系统的哈密顿量 $H(t,\vec{r},\vec{p})$；
   - (3) 利用泊松括号，检验物理量

     $$
     J_z=\vec{r}^{\,T}AJ\vec{p}+\frac{1}{2}m\omega_L\vec{r}^{\,2}=\sum_{i,j=1}^{2}(AJ)_{ij}r_ip_j+\frac{1}{2}m\omega_L\sum_{i=1}^{2}r_i^2
     $$

     是不是守恒量，其中反对称矩阵 $J$（$J_{ij}=-J_{ji}$）定义为 $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$，并且：$AJA=-J$。

4. （25 分）质量为 $m$ 的质点在地球表面附近运动的哈密度函数为：

   $$
   H=\frac{1}{2m}\bigl(p_x^2+p_y^2\bigr)+mgy
   $$

   其中 $x$ 为水平坐标，$y$ 为垂直坐标。

   - (1) 求哈密顿主函数 $W(x,y)$；
   - (2) 通过哈密顿-雅克比（Hamilton-Jacobi）方法求解 $x(t),y(t)$，其中初始条件为：

     $$
     x(t=0)=0,\ y(t=0)=h,\ \dot{x}(t=0)=v_0,\ \dot{y}(t=0)=0\text{。}
     $$

5. （15 分）质量为 $m$，半长轴 $a$、半短轴为 $b$ 的椭圆形匀质盘绕通过其中心且在盘平面内的固定轴 $e_{AO}$ 作匀速转动，角速度为 $\omega_0$。转轴与椭圆半长轴的夹角为 $\alpha$，转轴质量可以忽略。

   - (1) 求主转动惯量；
   - (2) 写出角速度在主轴系中的分量；
   - (3) 求该椭圆盘所受到力矩。

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2016-fall-final-fig-01.svg" alt="图 1" /></div>
