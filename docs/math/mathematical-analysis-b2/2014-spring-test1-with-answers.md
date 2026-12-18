---
title: "2014 年春季学期数学分析 B2 第一次测试试卷及参考解答"
---

# 2014 年春季学期数学分析 B2 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test1) / [答案](/math/mathematical-analysis-b2/2014-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test1/2014-spring-test1.tex) · [🗂️ 原合集（第 2-3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （10分，每小题5分）概念题。

   - (1) 叙述 $n$ 元函数 $z=f(x)=f(x_1,x_2,\ldots,x_n)$ 在其定义域 $D$ 中一点 $x$ 可微的定义。

     **【解答】** 设 $x$ 是定义域 $D\subset\mathbb R^n$ 的内点。若存在常数 $A_1,\ldots,A_n$，使

     $$
     f(x+h)-f(x)=\sum_{i=1}^nA_i h_i+o(\|h\|)\qquad(h\to0),
     $$

     则称 $f$ 在 $x$ 可微。这里 $\|h\|=(\sum h_i^2)^{1/2}$，余项除以 $\|h\|$ 的极限为零。取 $h=t e_i$ 即知 $A_i=\partial_i f(x)$；线性映射 $h\mapsto\sum_i A_i h_i$ 为该点的全微分。

   - (2) 叙述二元函数 $f(x,y)$ 在 $(x_0,y_0)$ 沿方向 $e=(u_0,v_0)$ 的方向导数的定义。

     **【解答】** 取方向 $e$ 的单位向量 $\boldsymbol s=e/\lVert e\rVert$（$e\ne0$），基点 $P=(x_0,y_0)$。按双侧定义，若极限

     $$
     D_{\boldsymbol s}f(P)=\lim_{t\to0}\frac{f(P+t\boldsymbol s)-f(P)}{t}
     $$

     存在，则称为 $f$ 沿该方向的方向导数。采用沿射线的单侧定义时同式取 $t\downarrow0$；双侧极限存在当且仅当正、反两方向的单侧导数存在且互为相反数。若 $e$ 已是单位向量，则 $\boldsymbol s=e$。

2. （15分）下面的函数在原点的连续性如何？偏导数是否存在？是否可微？（要说明理由）

   $$
   f(x,y)=\begin{cases}(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2} },&(x,y)\ne(0,0),\\0,&(x,y)=(0,0).
   \end{cases}
   $$

   **【解答】** **连续性.**
   记 $r=\sqrt{x^2+y^2}$。当 $r>0$ 时，$|f(x,y)|=r^2|\sin(1/r)|\le r^2\to0=f(0,0)$，故原点连续。

   **偏导数.**
   由定义，

   $$
   f_x(0,0)=\lim_{h\to0}h\sin(1/|h|)=0,
   $$

   因为差商的绝对值不超过 $|h|$。同理 $f_y(0,0)=0$，两个偏导数均存在。

   **可微性.**
   两个偏导数均为零。对 $r=\sqrt{h^2+k^2}>0$，

   $$
   \frac{|f(h,k)-f(0,0)-0h-0k|}{r}
    =r|\sin(1/r)|\le r\to0.
   $$

   故 $f$ 在原点可微，且 $\mathrm df(0,0)=0$。

3. （15分）求函数 $f(x,y)=(1+e^y)\cos x-ye^y$ 的极值点。

   **【解答】** 有

   $$
   f_x=-(1+e^y)\sin x,\qquad f_y=e^y(\cos x-1-y).
   $$

   驻点只能为 $P_k=(2k\pi,0)$ 或 $Q_k=((2k+1)\pi,-2)$，$k\in\mathbb Z$。又

   $$
   f_{xx}=-(1+e^y)\cos x,\quad f_{xy}=-e^y\sin x,\quad
    f_{yy}=e^y(\cos x-2-y).
   $$

   在 $P_k$，Hessian为 $\operatorname{diag}(-2,-1)$，负定，故均为严格局部极大值点，值为 $2$。在 $Q_k$，Hessian为 $\operatorname{diag}(1+e^{-2},-e^{-2})$，行列式小于零，故均为鞍点。函数处处光滑，极值点必为驻点，因此没有极小值点。

4. （15分）求函数 $\displaystyle f(x,y)=\frac{x}{a}+\frac{y}{b}$ 在条件 $x^2+y^2=1$ 之下的条件极值。

   **【解答】** 设 $\boldsymbol c=(1/a,1/b)$，其长度 $M=\sqrt{a^2+b^2}/|ab|$。单位圆上将 $\boldsymbol c/M$ 作为角参数零方向，目标函数即 $M\cos t$，所以极大值 $M$ 在 $\boldsymbol c/M$ 取得，极小值 $-M$ 在其对径点取得，且无其他极值点。题给分式要求 $a,b\ne0$。

5. （20分）求常数 $c$ 使得变换 $\begin{cases}u=2x+y,\\v=x+cy\end{cases}$ 将方程

   $$
   2\frac{\partial^2z}{\partial x^2}-5\frac{\partial^2z}{\partial x\partial y}+2\frac{\partial^2z}{\partial y^2}=0
   $$

   简化为 $\displaystyle\frac{\partial^2z}{\partial u\partial v}=0$，其中二阶偏导数都连续。

   **【解答】** 写 $z(x,y)=Z(u,v)$。链式法则给出

   $$
   \begin{aligned}
   z_{xx}&=4Z_{uu}+4Z_{uv}+Z_{vv},\\
   z_{xy}&=2Z_{uu}+(2c+1)Z_{uv}+cZ_{vv},\\
   z_{yy}&=Z_{uu}+2cZ_{uv}+c^2Z_{vv}.
   \end{aligned}
   $$

   因此原方程化为

   $$
   (3-6c)Z_{uv}+(2c-1)(c-2)Z_{vv}=0.
   $$

   必须使后一个系数为零且前一个非零。候选 $c=1/2$ 使变换Jacobian $2c-1=0$，不可取；$c=2$ 时Jacobian为 $3$，方程为 $-9Z_{uv}=0$。故唯一答案是 $c=2$。

6. （15分）求在 $\mathbb{R}^2$ 上满足方程组
   $\displaystyle\begin{cases}\dfrac{\partial f}{\partial x}=af,\\[4pt]\dfrac{\partial f}{\partial y}=bf\end{cases}$
   的二元可微函数 $f(x,y)$，其中 $a,b$ 是常数。

   **【解答】** 令 $g(x,y)=e^{-ax-by}f(x,y)$，由方程得 $g_x=g_y=0$。沿坐标线用一元中值定理，可知 $g$ 在全平面恒为常数。因此全部解是 $f=Ce^{ax+by}$。直接求偏导验证任意 $C$ 均可。

7. （10分）设 $z=z(x,y)$ 是由方程 $ax+by+cz=\varphi(x^2+y^2+z^2)$ 所确定的隐函数，其中 $\varphi$ 是一个可微的一元函数，$a,b,c$ 是常数。求证：

   $$
   (cy-bz)\frac{\partial z}{\partial x}+(az-cx)\frac{\partial z}{\partial y}=bx-ay.
   $$

   **【解答】** 在隐函数可微的点，记 $\Phi=\varphi'(x^2+y^2+z^2)$、$D=c-2z\Phi$。对原方程求导得

   $$
   Dz_x=2x\Phi-a,\qquad Dz_y=2y\Phi-b.
   $$

   若 $D\ne0$，则

   $$
   \begin{aligned}
   D[(cy-bz)z_x+(az-cx)z_y]
   &=(cy-bz)(2x\Phi-a)+(az-cx)(2y\Phi-b)\\
   &=(c-2z\Phi)(bx-ay)=D(bx-ay).
   \end{aligned}
   $$

   约去 $D$ 即得结论。若 $D=0$，前两式给出 $a=2x\Phi,\ b=2y\Phi$，而 $c=2z\Phi$。于是 $cy-bz=az-cx=bx-ay=0$，所证等式仍成立。
