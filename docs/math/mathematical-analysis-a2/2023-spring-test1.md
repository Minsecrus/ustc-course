---
title: "2023 年春季学期数学分析 A2 第一次单元测试试卷"
---

# 2023 年春季学期数学分析 A2 第一次单元测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2023-spring-test1-answers) / [试题+答案](/math/mathematical-analysis-a2/2023-spring-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1.pdf) · [⬇️ 下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test1/2023-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test1.pdf)

</div>

## 一、（20 分）

研究函数

$$
f(x,y)=\begin{cases}xy\sin\dfrac1{\sqrt{x^2+y^2} },&(x,y)\ne(0,0),\\[2mm]0,&(x,y)=(0,0)\end{cases}
$$

在 $(0,0)$ 处的连续性，一阶偏导数的存在性和连续性，函数的可微性。

## 二、（20 分）

设函数 $u=f(x,y,z)$ 有连续的二阶偏导数，又函数 $y=y(x),\ z=z(x)$ 由下列二方程确定：$e^{xy}-xy=2$，$e^x=\displaystyle\int_0^{x-z}\frac{\sin t}{t}\,\mathrm{d} t$，求 $\dfrac{\,\mathrm{d} u}{\,\mathrm{d} x}$ 和 $\dfrac{\,\mathrm{d}^2u}{\,\mathrm{d} x^2}$。

## 三、（20 分）

设二元函数 $f(x,y)$ 在点 $(0,0)$ 的某个邻域内有二阶连续偏导数，且

$$
\lim_{(x,y)\to(0,0)}\frac{f(x,y)-xy}{(x^2+y^2)^2}=1,
$$

求 $f(0,0)$ 及 $f(x,y)$ 在点 $(0,0)$ 处的一阶和二阶偏导数的值。

## 四、（10 分）

证明曲面 $z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)$（$f$ 可微）上任意点处的切平面在 $oz$ 轴上的截距与切点到坐标原点的距离之比为常数，并求此常数。

## 五、（10 分）

已知曲面 $4x^2+4y^2-z^2=1$ 与平面 $x+y-z=0$ 的交线在 Oxy 平面上的投影为一椭圆，求此椭圆的面积。

## 六、（10 分）

设可微函数 $F(x,y)$ 可写成 $F(x,y)=f(x)+g(y)$，又令 $x=r\cos\theta,\ y=r\sin\theta$ 时，有 $F(r\cos\theta,r\sin\theta)=S(r)$，试求 $F(x,y)$ 的表达式。

## 七、（10 分）

设 $B=\{(x_1,x_2)\in\mathbb R^2:x_1^2+x_2^2<1\}$ 是 $\mathbb R^2$ 中的单位开球，函数 $u,v$ 在 $\overline B$ 上连续，在 $B$ 内二阶连续可导，满足

$$
\begin{cases}-\Delta u(x)-(1-u^2(x)-v^2(x))u(x)=0,&x\in B,\\-\Delta v(x)-(1-u^2(x)-v^2(x))v(x)=0,&x\in B,\\u(x)=v(x)=0,&x\in\partial B.\end{cases}
$$

其中 $x=(x_1,x_2)$，$\Delta u(x)=\dfrac{\partial^2u(x)}{\partial x_1^2}+\dfrac{\partial^2u(x)}{\partial x_2^2}$。

证明：$u^2(x)+v^2(x)\le1\ (\forall x\in\overline B)$。
