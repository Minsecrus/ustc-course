---
title: "2023 年春季学期数学分析 A2 第一次单元测试试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 第一次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test1) / [答案](/math/mathematical-analysis-a2/2023-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test1/2023-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test1.pdf)

</div>

## 一、（20 分）

研究函数

$$
f(x,y)=\begin{cases}xy\sin\dfrac1{\sqrt{x^2+y^2} },&(x,y)\ne(0,0),\\[2mm]0,&(x,y)=(0,0)\end{cases}
$$

在 $(0,0)$ 处的连续性，一阶偏导数的存在性和连续性，函数的可微性。

**【解答】** 记 $r=\sqrt{x^2+y^2}$。

**连续性**：$|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)$，所以 $f$ 在原点连续。

**偏导数存在性**：因 $f(h,0)=f(0,h)=0$，有 $f_x(0,0)=f_y(0,0)=0$。在 $r>0$ 时，

$$
f_x=y\sin\frac1r-\frac{x^2y}{r^3}\cos\frac1r,\qquad
f_y=x\sin\frac1r-\frac{xy^2}{r^3}\cos\frac1r.
$$

故两个一阶偏导数在每一点均存在。

**偏导数连续性**：取 $x=y=t_n=\dfrac1{2\sqrt2\pi n}$，则 $r_n=\dfrac1{2\pi n}$，$\sin\dfrac1{r_n}=0$，$\cos\dfrac1{r_n}=1$，代入得

$$
f_x(t_n,t_n)=f_y(t_n,t_n)=-\frac{t_n^3}{r_n^3}=-\frac1{2\sqrt2}\not\to0,
$$

故两个偏导数在原点均不连续（在原点外显然连续）。

**可微性**：原点两个偏导均为零。对 $(h,k)\ne(0,0)$，

$$
\frac{|f(h,k)-f(0,0)|}{\sqrt{h^2+k^2} }
\le\frac{|hk|}{\sqrt{h^2+k^2} }
\le\frac12\sqrt{h^2+k^2}\longrightarrow0.
$$

故 $f$ 在原点可微，$\,\mathrm{d} f(0,0)=0$；原点外 $f$ 光滑，亦可微。

## 二、（20 分）

设函数 $u=f(x,y,z)$ 有连续的二阶偏导数，又函数 $y=y(x),\ z=z(x)$ 由下列二方程确定：$e^{xy}-xy=2$，$e^x=\displaystyle\int_0^{x-z}\frac{\sin t}{t}\,\mathrm{d} t$，求 $\dfrac{\,\mathrm{d} u}{\,\mathrm{d} x}$ 和 $\dfrac{\,\mathrm{d}^2u}{\,\mathrm{d} x^2}$。

**【解答】** 把 $\sin t/t$ 在 $t=0$ 处连续补为 $1$。

**一阶导数**：令 $w=xy$。由 $e^w-w=2$ 可知 $w\ne0$，故 $x\ne0$ 且 $e^w-1\ne0$。求导得

$$
(e^w-1)(y+xy')=0,\qquad y'=-\frac yx.
$$

令 $q=x-z$。第二个方程保证 $q\ne0$，求导得

$$
e^x=\frac{\sin q}{q}(1-z').
$$

左端非零，所以 $\sin q\ne0$。记

$$
A=z'=1-e^x\frac q{\sin q}.
$$

于是

$$
\boxed{\frac{\,\mathrm{d} u}{\,\mathrm{d} x}=f_x-\frac yx f_y+Af_z},
$$

偏导均在 $(x,y(x),z(x))$ 处取值。

**二阶导数**：由 $y'=-y/x$ 得 $y''=\dfrac{2y}{x^2}$。由 $q'=1-z'=e^xq/\sin q$，有

$$
B:=z''=-q''=-e^x\frac q{\sin q}
-e^{2x}\frac{q(\sin q-q\cos q)}{\sin^3q}.
$$

两次使用链式法则，并用 $f\in C^2$ 合并混合偏导，

$$
\boxed{\begin{aligned}
\frac{\,\mathrm{d}^2u}{\,\mathrm{d} x^2}={}&f_{xx}-\frac{2y}{x}f_{xy}+2Af_{xz}
+\frac{y^2}{x^2}f_{yy}-\frac{2yA}{x}f_{yz}+A^2f_{zz}\\
&+\frac{2y}{x^2}f_y+Bf_z,
\end{aligned} }
$$

所有偏导仍在 $(x,y(x),z(x))$ 处计算。

## 三、（20 分）

设二元函数 $f(x,y)$ 在点 $(0,0)$ 的某个邻域内有二阶连续偏导数，且

$$
\lim_{(x,y)\to(0,0)}\frac{f(x,y)-xy}{(x^2+y^2)^2}=1,
$$

求 $f(0,0)$ 及 $f(x,y)$ 在点 $(0,0)$ 处的一阶和二阶偏导数的值。

**【解答】** 题设给出

$$
f(x,y)=xy+(x^2+y^2)^2(1+o(1)).
$$

**函数值**：$f(x,y)\to0$，由 $f$ 在原点连续，$\boxed{f(0,0)=0}$。

**一阶偏导**：沿两坐标轴，$f(h,0)=h^4+o(h^4)$，$f(0,h)=h^4+o(h^4)$。又 $f(0,0)=0$，故

$$
\boxed{f_x(0,0)=f_y(0,0)=0}.
$$

**二阶偏导**：由已求的函数值及一阶偏导，二阶 Taylor 公式为

$$
f(x,y)=\tfrac12 f_{xx}(0,0)x^2+f_{xy}(0,0)xy+
\tfrac12f_{yy}(0,0)y^2+o(x^2+y^2).
$$

题设也给出 $f(x,y)=xy+o(x^2+y^2)$。由二次 Taylor 多项式的唯一性，

$$
\boxed{f_{xx}(0,0)=f_{yy}(0,0)=0,\qquad
f_{xy}(0,0)=f_{yx}(0,0)=1}.
$$

最后一个相等由二阶偏导连续保证。

## 四、（10 分）

证明曲面 $z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)$（$f$ 可微）上任意点处的切平面在 $oz$ 轴上的截距与切点到坐标原点的距离之比为常数，并求此常数。

**【解答】** 设切点为 $P=(x,y,z)$，$r=\sqrt{x^2+y^2+z^2}$。因 $x\ne0$，有 $r>|z|$，所以 $x^3f(y/x)=r+z>0$。令 $H=z+r-x^3f(y/x)$，则

$$
H_z=\frac{r+z}{r}>0,\qquad
xH_x+yH_y=\frac{x^2+y^2}{r}-3x^3f\left(\frac yx\right)
=\frac{r^2-z^2}{r}-3(r+z).
$$

切平面 $H_x(X-x)+H_y(Y-y)+H_z(Z-z)=0$ 与 $Oz$ 轴的交点满足

$$
Z=z+\frac{xH_x+yH_y}{H_z}
=z+(r-z)-3r=-2r.
$$

故（有向）截距与距离之比为常数 $\boxed{-2}$；若取截距的长度，其比为 $2$。

## 五、（10 分）

已知曲面 $4x^2+4y^2-z^2=1$ 与平面 $x+y-z=0$ 的交线在 Oxy 平面上的投影为一椭圆，求此椭圆的面积。

**【解答】** 由 $z=x+y$ 消去 $z$，投影方程为

$$
3x^2-2xy+3y^2=1.
$$

其二次型矩阵 $\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$ 的特征值为 $2,4$。正交变换不改变面积，在新坐标下椭圆为 $2X^2+4Y^2=1$，半轴为 $1/\sqrt2,\ 1/2$，故

$$
\boxed{S=\frac{\pi}{2\sqrt2} }.
$$

## 六、（10 分）

设可微函数 $F(x,y)$ 可写成 $F(x,y)=f(x)+g(y)$，又令 $x=r\cos\theta,\ y=r\sin\theta$ 时，有 $F(r\cos\theta,r\sin\theta)=S(r)$，试求 $F(x,y)$ 的表达式。

**【解答】** 由 $F(x,0)=f(x)+g(0)$、$F(0,y)=f(0)+g(y)$ 可知 $f,g$ 可微。固定 $r>0$，对 $\theta$ 求导，得

$$
-yf'(x)+xg'(y)=0
$$

对所有 $(x,y)\ne(0,0)$ 成立。取 $y=1$，得 $f'(x)=cx$，$c=g'(1)$；取 $x=1$，并用 $f'(1)=c$，得 $g'(y)=cy$。因此

$$
F(x,y)=\frac c2(x^2+y^2)+C.
$$

反之此形式显然满足可分离及径向条件，故全部解为 $\boxed{F(x,y)=A(x^2+y^2)+B}$（$A,B$ 为常数）。

## 七、（10 分）

设 $B=\{(x_1,x_2)\in\mathbb R^2:x_1^2+x_2^2<1\}$ 是 $\mathbb R^2$ 中的单位开球，函数 $u,v$ 在 $\overline B$ 上连续，在 $B$ 内二阶连续可导，满足

$$
\begin{cases}-\Delta u(x)-(1-u^2(x)-v^2(x))u(x)=0,&x\in B,\\-\Delta v(x)-(1-u^2(x)-v^2(x))v(x)=0,&x\in B,\\u(x)=v(x)=0,&x\in\partial B.\end{cases}
$$

其中 $x=(x_1,x_2)$，$\Delta u(x)=\dfrac{\partial^2u(x)}{\partial x_1^2}+\dfrac{\partial^2u(x)}{\partial x_2^2}$。

证明：$u^2(x)+v^2(x)\le1\ (\forall x\in\overline B)$。

**【解答】** 令 $q=u^2+v^2\in C(\overline B)\cap C^2(B)$。它在边界为零，并在紧集 $\overline B$ 上取得最大值。若最大值大于 $1$，则在某内点 $p$ 取得，故 $\Delta q(p)\le0$。但方程给出

$$
\Delta u=(q-1)u,\qquad \Delta v=(q-1)v,
$$

从而

$$
\Delta q=2q(q-1)+2|\nabla u|^2+2|\nabla v|^2.
$$

在 $p$ 处右边严格为正，矛盾。因此 $\boxed{u^2+v^2\le1\text{ 于 }\overline B}$。
