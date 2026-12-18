---
title: "2020 年秋季学期理论力学期末试卷（潘海俊班）"
---

# 2020 年秋季学期理论力学期末试卷（潘海俊班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-phj.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-phj.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2020-fall-final-phj/2020-fall-final-phj.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2020-fall-final-phj.pdf)

</div>

说明：试卷前三题为公共题，后三题为自主命题

1. 已知 n 个质点组成的 Hamilton 体系的 Hamilton 函数为

   $$
   H=\sum_i\frac{p_i^2}{2m_i}+V(\mathbf r_1,\mathbf r_2,\dots t)
   $$

   力学量 $\mathbf G$ 满足

   $$
   \mathbf G=\mathbf Pt-M\mathbf r_c
   $$

   尝试使用 Poisson Bracket 找出势能 V 所需要满足的条件，使得 $\mathbf G$ 为守恒量

2. 带电粒子在电磁场中的 Hamilton 函数为

   $$
   H=\frac{(\mathbf p-q\mathbf A)^2}{2m}+q\phi\qquad\mathbf A=\mathbf A(\mathbf r,t)\qquad\phi=\phi(\mathbf r,t)
   $$

   而规范变换引入了一组新的势场，使得原来的电磁场在新的势场下描述不变，引入 $\psi=\psi(\mathbf r,t)$

   $$
   \mathbf A'=\mathbf A+\nabla\psi\qquad\phi'=\phi-\partial_t\psi
   $$

   解决下列问题：

   (1) 通过 Legendre 变换求出 Lagrange 函数 $L(\mathbf r,\dot{\mathbf r})$

   (2) 证明变换

   $$
   \mathbf r'=\mathbf r\qquad\mathbf p'=\mathbf p+\nabla\psi
   $$

   为正则变换，并求出生成函数 $F_2(\mathbf r,\mathbf p',t)$，说明该正则变换为什么不存在第一类生成函数 $F_1(\mathbf r,\mathbf r',t)$

   (3) 求新 Hamilton 函数 $K(\mathbf r',\mathbf p')$，说明其和原来的 Hamilton 函数等价

3. 如图，质量为 m 半径为 a 的圆环绕圆环最上面 O 点旋转，O 点铰链链接固定，C 为圆环中心 OC 与竖直轴的夹角为 60°。且圆环面始终垂直于 OC 和竖直轴形成的平面。求：

   - (1) 圆环绕 O 点旋转的角速度 $\Omega$
   - (2) 圆环旋转的角动量
   - (3) O 点作用于圆环的力

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2020-fall-final-phj-fig-01.svg" alt="图 1" /></div>

[4pt]
   图 1：Problem 3 图

4. 某粒子在有心力作用下运动时的轨道方程为 $r=r_0\exp(a\theta)$，当 $\theta=0$ 时，粒子的速度为 $v_0$ 求：

   - (1) 粒子收到的力和势能表达式
   - (2) 该粒子运动时的能量
   - (3) 无穷远处所吸收的粒子的截面 $\sigma$

5. 已知 Hamilton 量描述的体系为

   $$
   H=\frac{1}{2m}(p^2+m^2\omega^2q^2)\cos(\Omega t)
   $$

   用 Hamilton-Jacobi 方法求解 $p(t),q(t)$，其中 $p(0)=p_0$，$q(0)=0$

6. (1)(I) 已知势能函数 $U(x)=U_0\dfrac{x^2}{a^2}e^{-x/a}$，求势能函数的极值点，

   (II) 在速度相空间 $(x,\dot x)$ 中画出 $E=U_0$，$E=U_0/3$，$E=4e^{-2}U_0$ 的相轨迹，并且标注箭头

   (2) 粒子在竖直向下的重力场中做一维运动

   证明初始时刻四个相空间的点 $(0,0)$，$(x,0)$，$(0,p)$，$(x,p)$ 在经演化后面积不变
