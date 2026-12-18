---
title: "2023 年春季学期数学分析 B2 期中试卷"
---

# 2023 年春季学期数学分析 B2 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2023-spring-midterm-answers) / [试题+答案](/math/mathematical-analysis-b2/2023-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-midterm.pdf)

</div>

1. （15分）讨论函数

   $$
   z=f(x,y)=\begin{cases}\dfrac{x^3-y^3}{x^2+y^2},&x^2+y^2\ne0,\\[1ex]0,&x^2+y^2=0\end{cases}
   $$

   在 $(0,0)$ 处的 (1) 连续；(2) 可偏导；(3) 可微性。

2. （12分，每小题6分）

   1. 设二元函数 $z=f(s,t)$ 有二阶连续偏导数，求 $z=f(xy,x)$ 的偏导数 $\dfrac{\partial^2z}{\partial y\partial x}$。

   2. 求由方程 $z^3-3xyz=a^3$ 在点 $(0,0,1)$ 附近所确定函数 $z(x,y)$ 的偏导数 $\dfrac{\partial^2z}{\partial y\partial x}$，其中 $a$ 为给定的正常数。

3. （12分，每小题6分）

   1. 计算二重积分 $\displaystyle\iint_D\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y$，其中 $D=\{(x,y)\mid x^2+y^2\le1,\ y\ge0\}$。

   2. 计算三重积分 $\displaystyle\iiint_V(x+y+z)\,\mathrm{d} v$，其中积分区域 $V$ 由曲面 $z=\sqrt{x^2+y^2}$ 和曲面 $z=\sqrt{1-x^2-y^2}$ 所围成。

4. （15分）已知 $f(x,y)$ 满足：$f''_{xy}(x,y)=2(y+1)e^x$，$f'_x(x,0)=(1+x)e^x$，$f(0,y)=y^2+2y$。
   (1) 求 $f(x,y)$ 的极值；(2) 用拉格朗日乘数法求 $f(x,y)$ 在条件下 $ye^x=1$ 的极值。

5. （16分，每小题8分）

   1. 设 $a,b$ 是正数，$\Gamma$ 是椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$，计算第一型曲线积分 $\displaystyle\int_\Gamma|xy|\,\mathrm{d} s$。

   2. 设 $a,b,c$ 是常数，$S$ 是圆球面 $x^2+y^2+z^2=R^2$（$R>0$），计算第一型曲面积分 $\displaystyle\oiint_S(ax+by+cz)^2\,\mathrm{d} S$。

6. （10分）证明曲面 $z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)$ 上任意点处的切平面在 $Oz$ 轴上的截距与切点到原点的距离之比为常数，并求此常数。

7. （10分）设 $f(x,y)$ 为开区域 $D\subseteq\mathbb R^2$ 上的连续可偏导函数，$u,v$ 为 $\mathbb R^2$ 上夹角为 $a$ 的单位向量。证明：

   $$
   \left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\sin^2a\le2\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right).
   $$

8. （10分）二元函数 $f(x,y)$ 被称为凸函数是指：对任意 $(x_1,y_1),(x_2,y_2)\in\mathbb R^2$，$t\in[0,1]$，都有如下不等式：

   $$
   f(tx_1+(1-t)x_2,ty_1+(1-t)y_2)\le tf(x_1,y_1)+(1-t)f(x_2,y_2).
   $$

   假设函数 $f$ 是可微的，求证：$f$ 是凸函数等当且仅当对任意 $(x_1,y_1),(x_2,y_2)\in\mathbb R^2$，有

   $$
   (x_1-x_2)f'_x(x_1,y_1)+(y_1-y_2)f'_y(x_1,y_1)\ge f(x_1,y_1)-f(x_2,y_2).
   $$
