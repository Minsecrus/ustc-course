---
title: "2025 年秋季学期理论力学期末试卷（袁业飞班）"
---

# 2025 年秋季学期理论力学期末试卷（袁业飞班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/2025-fall-final-yyf-answers) / [试题+答案](/physics/theoretical-mechanics/2025-fall-final-yyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-yyf.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2025-fall-final-yyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2025-fall-final-yyf/2025-fall-final-yyf.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2025-fall-final-yyf.pdf)

</div>

1. 拉格朗日力学（25 分）。讨论二维的弹簧振子的运动，即质量为 $m$ 的粒子在如下的势场中运动：$V(x,y)=\frac12k\left(x^2+y^2\right)$，其中 $k$ 为常数。已选力心为坐标原点，并选笛卡尔坐标 $x,y$ 为广义坐标。

   - (a) 写出系统的拉格朗日量，并根据欧拉-拉格朗日方程推导出粒子的动力学方程；
   - (b) 证明在一般情况下，粒子的运动轨道为椭圆；
   - (c) 在什么情况下轨道退化为直线？

2. 哈密顿力学（25 分）。考察一个质量为 $m$、电荷量为 $q$ 的粒子，在三维空间中运动。空间中存在均匀磁场 $\vec B=B\hat z$ 和均匀电场 $\vec E=E\hat x$（交叉场）。

   - (a) 选取规范 $\vec A=(0,Bx,0)$ 和标量势 $\phi=-Ex$，写出系统的拉格朗日量 $L$ 和哈密顿量 $H(x,y,z,p_x,p_y,p_z)$。（6 分）
   - (b) 利用哈密顿正则方程求解 $p_y(t)$ 和 $p_z(t)$，并说明这两个动量分量是否守恒。若守恒，指出对应的循环坐标。（6 分）
   - (c) 引入新的坐标变量 $x'=x-\frac{mcE}{qB^2}$（坐标平移），写出变换后的哈密顿量，并说明该系统在 $x-y$ 平面内的运动可以等效为一个在移动中心做圆周运动（回旋运动）的粒子。（8 分）

3. 考虑一个质量为 $m$ 的粒子在磁单极子产生的磁场中运动。磁场由矢量势 $\vec A$ 描述，磁场强度为 $\vec B=\frac{g}{r^2}\hat r$（$g$ 为磁荷强度）。根据最小耦合原理，粒子的哈密顿量为 $H=\frac{1}{2m}(\vec p-\frac ec\vec A)^2$。已知在该系统中，机械角动量 $\vec L_{\mathrm{mech} }=\vec r\times m\vec v$ 不守恒。定义广义角动量（Poincaré 矢量）为：

   $$
   \vec J=\vec r\times\left(\vec p-\frac ec\vec A\right)-\frac{eg}{c}\hat r
   $$

   - (a) 计算基本泊松括号 $[x_i,p_j]$ 和 $[p_i,p_j]$；
   - (b) 通过泊松括号证明 $\vec J$ 是守恒量；
   - (c) 计算得到 $\vec J$ 的分量之间的对易关系。

4. 谐振子的哈密顿量为：$H=\frac12\left(p^2\omega^2q^2\right)$，如果我们选第一类生成函数（或称母函数）为：$F_1(q,Q)=\frac12\omega q^2\cot(2\pi Q)$。

   - (a) 写出与母函数 $F_1$ 对应的正则变换；
   - (b) 写出新的哈密顿量 $K(Q,P)$；
   - (c) 根据新的哈密顿量以及相应的正则方程，写出谐振子的解：$q(t),p(t)$。

5. 质量为 $m$ 的拉格朗日陀螺，即重力场中绕定点转动的对称陀螺的三个主转动惯量为：$I_1=I_2\neq I_3$，其中质心到固定点的距离为 $l$。

   - (a) 选取三个欧拉角（$\phi,\theta,\psi$）作为广义坐标，写出刚体的哈密顿函数 $H(\phi,\theta,\psi,p_\phi,p_\theta,p_\psi)$；
   - (b) 通过哈密顿-雅可比方程求积分形式的哈密度主函数 $S(\phi,\theta,\psi,t;C_1,C_2,C_3)$，其中 $C_1,C_2,C_3$ 为运动积分；
   - (c) 根据 $S(\phi,\theta,\psi,t;C_1,C_2,C_3)$ 推导拉格朗日陀螺的运动方程（积分形式，不用具体积分）。
