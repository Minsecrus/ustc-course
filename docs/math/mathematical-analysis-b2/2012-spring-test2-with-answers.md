---
title: "2012 年春季学期数学分析 B2 第二次测试试卷及参考解答"
---

# 2012 年春季学期数学分析 B2 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test2) / [答案](/math/mathematical-analysis-b2/2012-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test2/2012-spring-test2.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （15 分）计算二重积分

   $$
   \int_1^2\,\mathrm{d} x\int_{\sqrt{x} }^x\sin\left(\frac{\pi x}{2y}\right)\,\mathrm{d} y
   +\int_2^4\,\mathrm{d} x\int_{\sqrt{x} }^2\sin\left(\frac{\pi x}{2y}\right)\,\mathrm{d} y.
   $$

   **【解答】** 两区域之并改写为 $1\le y\le2,\ y\le x\le y^2$。因此

   $$
   \begin{aligned}
   I&=\int_1^2\int_y^{y^2}\sin\frac{\pi x}{2y}\,\mathrm{d} x\,\mathrm{d} y
   =-\frac2\pi\int_1^2y\cos\frac{\pi y}{2}\,\mathrm{d} y\\
   &=-\frac2\pi\left[
   \frac{2y}{\pi}\sin\frac{\pi y}{2}
   +\frac4{\pi^2}\cos\frac{\pi y}{2}\right]_1^2
   =\boxed{\frac4{\pi^2}+\frac8{\pi^3} }.
   \end{aligned}
   $$

2. （15 分）计算二重积分 $\displaystyle\iint_D(x+y)\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 是由曲线 $x^2-2xy+y^2+x+y=0$ 和曲线 $x+y+4=0$ 围成的有界区域。

   **【解答】** 令 $u=x-y,\ v=x+y$，则 $x=(u+v)/2,\ y=(v-u)/2$，
   $|\partial(x,y)/\partial(u,v)|=1/2$。区域变为
   $-2\le u\le2,\ -4\le v\le-u^2$，故

   $$
   \iint_D(x+y)\,\mathrm{d} x\,\mathrm{d} y
   =\frac12\int_{-2}^2\int_{-4}^{-u^2}v\,\mathrm{d} v\,\mathrm{d} u
   =\frac14\int_{-2}^2(u^4-16)\,\mathrm{d} u
   =\boxed{-\frac{64}{5} }.
   $$

3. （15 分）计算三重积分 $\displaystyle\iiint_V xyz\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $V$ 是由 $z=xy$，$z=0$，$x=-1$，$x=1$，$y=2$，$y=3$ 围成的区域。

   **【解答】** 对固定的 $x,y$，先沿 $z$ 积分。若 $x\ge0$，上下限为 $0,xy$，所得 $x^3y^3/2$；若 $x<0$，上下限为 $xy,0$，所得 $-x^3y^3/2$。故原积分为

   $$
   \frac12\int_{-1}^1|x|^3\,\mathrm{d} x\int_2^3y^3\,\mathrm{d} y=\frac{65}{16}.
   $$

4. （15 分）设曲线 $L$ 为圆周 $x^2+y^2=2x$，计算曲线积分 $\displaystyle\int_L\sqrt{x^2+y^2}\,\mathrm{d} l$。

   **【解答】** 取 $x=1+\cos t,\ y=\sin t$，$0\le t\le2\pi$，则 $\,\mathrm{d} l=\,\mathrm{d} t$ 且 $\sqrt{x^2+y^2}=2|\cos(t/2)|$。因此积分等于 $\displaystyle4\int_0^\pi|\cos u|\,\mathrm{d} u=8$。

5. （15 分）计算曲面积分 $\displaystyle\iint_S z\,\mathrm{d} S$，其中 $S$ 是由 $\displaystyle z=\sqrt{\frac{x^2+y^2}{3} }$ 和 $z=\sqrt{4-x^2-y^2}$ 所围成的立体表面。

   **【解答】** 令 $r=\sqrt{x^2+y^2}$，交圈为 $r=\sqrt3,\ z=1$。锥片投影为 $r\le\sqrt3$，除顶点外 $\,\mathrm{d} S=(2/\sqrt3)r\,\mathrm{d} r\,\mathrm{d}\theta$，故贡献 $\displaystyle2\pi\cdot\frac23\int_0^{\sqrt3}r^2\,\mathrm{d} r=\frac{4\pi}{\sqrt3}$。顶点的零面积不影响积分。球冠投影为同一圆盘，图形面积因子是 $2/z$，故贡献为圆盘面积 $3\pi$ 的两倍。交圈为零面积，合计

   $$
   6\pi+\frac{4\pi}{\sqrt3}.
   $$

6. （15 分）证明：

   $$
   \int_0^1\,\mathrm{d} x_1\int_{x_1}^1\,\mathrm{d} x_2\cdots\int_{x_{n-1} }^1 x_1x_2\cdots x_n\,\mathrm{d} x_n=\frac{1}{2^n n!}.
   $$

   **【解答】** 题中区域为 $T=\{0\le x_1\le\cdots\le x_n\le1\}$。按坐标的全部排列，$[0,1]^n$ 分成 $n!$ 个同类区域；重叠边界包含于有限个超平面 $x_i=x_j$，不影响积分。被积函数 $\prod x_i$ 对坐标置换不变，故各区域积分相等。因此

   $$
   \int_Tx_1\cdots x_n\,\mathrm{d} x_1\cdots\,\mathrm{d} x_n
   =\frac1{n!}\prod_{j=1}^n\int_0^1x_j\,\mathrm{d} x_j
   =\boxed{\frac1{2^nn!} }.
   $$

7. （10 分）设一球面的方程为 $x^2+y^2+(z+1)^2=1$，从原点向球面上任一点 $Q$ 处的切平面作垂线，垂足为点 $P$，当点 $Q$ 在球面上变动时，点 $P$ 的轨迹形成一封闭曲面 $S$，求此封闭曲面 $S$ 所围成的立体的体积。

   **【解答】** 球心 $C=(0,0,-1)$，写 $Q=C+q$，$|q|=1$。切平面为
   $q\cdot X=q\cdot Q=1-q_z$。因 $q$ 是单位法向，从原点的垂足为
   $P=(1-q_z)q$。取球坐标极角 $\theta$，$q_z=\cos\theta$，故轨迹为
   $\rho=1-\cos\theta\ge0$；所围区域沿每条射线为 $0\le\rho\le1-\cos\theta$。于是

   $$
   V=\int_0^{2\pi}\int_0^\pi\int_0^{1-\cos\theta}\rho^2\sin\theta\,\mathrm{d}\rho\,\mathrm{d}\theta\,\mathrm{d}\varphi
   =\frac{2\pi}{3}\int_0^2u^3\,\mathrm{d} u
   =\boxed{\frac{8\pi}{3} }.
   $$
