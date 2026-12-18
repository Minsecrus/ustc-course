---
title: "2022 年春季学期数学分析 A2 第二次单元测试试卷及参考解答"
---

# 2022 年春季学期数学分析 A2 第二次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test2) / [答案](/math/mathematical-analysis-a2/2022-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test2/2022-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test2.pdf)

</div>

## 一、改换累次积分的次序（每小题 10 分）

- (1) $\displaystyle\int_0^{2a}\,\mathrm{d} x\int_{\sqrt{2ax} }^{\sqrt{2ax-x^2} }f(x,y)\,\mathrm{d} y\ (a>0)$.

  **【解答】** 原内层下限不小于上限，因此原积分是区域

  $$
  E=\{0\le x\le2a,\ \sqrt{2ax-x^2}\le y\le\sqrt{2ax}\}
  $$

  上积分的相反数。水平截线满足 $x\ge y^2/(2a)$ 及 $(x-a)^2+y^2\ge a^2$。当 $0\le y\le a$ 时，

  $$
  \frac{y^2}{2a}\le a-\sqrt{a^2-y^2},
  $$

  因为 $a-\sqrt{a^2-y^2}=y^2/(a+\sqrt{a^2-y^2})$。所以

  $$
  \boxed{\begin{aligned}
  I={}&-\int_0^a\,\mathrm{d} y\int_{y^2/(2a)}^{a-\sqrt{a^2-y^2} }f(x,y)\,\,\mathrm{d} x\\
  &-\int_0^a\,\mathrm{d} y\int_{a+\sqrt{a^2-y^2} }^{2a}f(x,y)\,\,\mathrm{d} x\\
  &-\int_a^{2a}\,\mathrm{d} y\int_{y^2/(2a)}^{2a}f(x,y)\,\,\mathrm{d} x.
  \end{aligned} }
  $$

  此处按题面给出的有向上下限计算。

- (2) $\displaystyle\int_{-1}^1\,\mathrm{d} x\int_{-\sqrt{1-x^2} }^{\sqrt{1-x^2} }\,\mathrm{d} y\int_{\sqrt{x^2+y^2} }^1f(x,y,z)\,\mathrm{d} z$ 将其积分次序 $z\to y\to x$ 改变为 $x\to y\to z$.

  **【解答】** 原区域等价于

  $$
  0\le z\le1,\qquad x^2+y^2\le z^2,
  $$

  因为这些条件也蕴含 $x^2+y^2\le1$。固定 $z$ 后截面为半径 $z$ 的圆盘，故所求次序为

  $$
  \boxed{\int_0^1\,\mathrm{d} z\int_{-z}^{z}\,\mathrm{d} y
  \int_{-\sqrt{z^2-y^2} }^{\sqrt{z^2-y^2} }f(x,y,z)\,\,\mathrm{d} x}.
  $$

## 二、（10 分）

举例说明存在 $\mathbf R^2$ 上的一个点集，它是零测集但不是零面积集。

**【解答】** 取 $S=\mathbb Q^2\cap[0,1]^2$。它可数，故为二维 Lebesgue 零测集。若有限个矩形覆盖 $S$，取各矩形的闭包不会改变面积；其有限并是闭集，必覆盖 $\overline S=[0,1]^2$。所以这些矩形面积之和至少为 $1$，不能任意小。故 $S$ 不是零面积集（这里零面积指 Jordan 外面积为零）。

## 三、（10 分）

计算积分 $\displaystyle\iint\limits_D\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2} }\,\mathrm{d} x\,\mathrm{d} y$，其中 $D=\{(x,y):x,y\ge0,\ \frac{x^2}{a^2}+\frac{y^2}{b^2}\le1\}$.

**【解答】** 分母要求 $a,b\ne0$。取 $x=|a|r\cos\theta,\ y=|b|r\sin\theta$，其中 $0\le r\le1,\ 0\le\theta\le\pi/2$。雅可比绝对值为 $|ab|r$，被积函数为 $r$，故原积分为

$$
|ab|\cdot\frac{\pi}{2}\int_0^1r^2\,\,\mathrm{d} r=\boxed{\frac{\pi|ab|}{6} }.
$$

## 四、（10 分）

设单变量函数 $f$ 在 $[0,1]$ 上连续，且 $f(0)=0$，$f'(0)=1$，求极限

$$
\lim_{r\to0^+}\frac1{r^3}\iint\limits_{x^2+y^2\le r^2}f(\sqrt{x^2+y^2})\,\mathrm{d} x\,\mathrm{d} y.
$$

**【解答】** 由右端导数条件 $f'(0)=1,\ f(0)=0$，有 $f(\rho)=\rho+\rho\eta(\rho)$，其中 $\eta(\rho)\to0$。对 $0<r\le1$ 用极坐标：

$$
\iint_{x^2+y^2\le r^2}f(\sqrt{x^2+y^2})\,\,\mathrm{d} x\,\mathrm{d} y
=2\pi\int_0^rf(\rho)\rho\,\,\mathrm{d}\rho.
$$

令 $\varepsilon(r)=\sup_{0<\rho\le r}|\eta(\rho)|\to0$，则

$$
\left|\int_0^rf(\rho)\rho\,\,\mathrm{d}\rho-\frac{r^3}{3}\right|
\le\varepsilon(r)\frac{r^3}{3}.
$$

因此所求极限为 $\boxed{2\pi/3}$。

## 五、（10 分）

求曲面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 和 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=\dfrac{z^2}{c^2}\ (z\ge0,\ a,b,c>0)$ 所围成立体的体积。

**【解答】** 取 $(x,y,z)=(a r\sin\theta\cos\varphi,\ b r\sin\theta\sin\varphi,\ c r\cos\theta)$，雅可比行列式为 $abc\,r^2\sin\theta$。题给上叶锥面与椭球上部围成的区域对应 $0\le r\le1,\ 0\le\theta\le\pi/4,\ 0\le\varphi\le2\pi$。体积为

$$
2\pi abc\int_0^1 r^2\,\,\mathrm{d} r\int_0^{\pi/4}\sin\theta\,\,\mathrm{d}\theta
=\boxed{\frac{\pi abc}{3}(2-\sqrt2)}.
$$

若取椭球内该上锥以外的另一部分，则由椭球总体积相减得 $\pi abc(2+\sqrt2)/3$；若还取 $z\ge0$ 截断锥外部分，则为 $\sqrt2\pi abc/3$，并多出赤道平面的边界。

## 六、（10 分）

$\Omega$ 为三个坐标平面与平面 $x+y+2z=1$，$x+y+2z=2$ 所围成的闭区域。计算

$$
\iiint\limits_\Omega\frac1{(x+y+2z)^2}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
$$

**【解答】** 该有界区域为 $x,y,z\ge0$、$1\le x+y+2z\le2$。在其内部作变量替换 $(x,y,z)\mapsto(x,y,t)$，其中 $t=x+y+2z$，体积元为 $\frac12\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} t$。对固定 $t\in[1,2]$，投影为 $x,y\ge0$、$x+y\le t$ 的直角三角形，面积 $t^2/2$。因此

$$
\iiint_\Omega\frac{\,\mathrm{d} V}{(x+y+2z)^2}
=\frac12\int_1^2\frac{t^2/2}{t^2}\,\,\mathrm{d} t
=\boxed{\frac14}.
$$

## 七、（10 分）

设 $f$ 是单变量连续函数，计算 $n$ 重累次积分 $\displaystyle\int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n$.

**【解答】** 原积分域为 $0\le x_n\le x_{n-1}\le\cdots\le x_1\le1$。固定 $x_n=t$，其余变量位于 $[t,1]^{n-1}$ 的一个有序部分。立方体按各坐标排列分成 $(n-1)!$ 个体积相等的部分，重合边界零测，所以截体积为 $(1-t)^{n-1}/(n-1)!$。由连续性可交换积分次序，得到

$$
\boxed{I_n=\frac1{(n-1)!}\int_0^1f(t)(1-t)^{n-1}\,\,\mathrm{d} t}.
$$

$n=1$ 时该式同样成立。

## 八、（12 分）

计算 $\displaystyle\iint\limits_{x^2+y^2\le1}|x^2+y^2-x-y|\,\mathrm{d} x\,\mathrm{d} y$.

**【解答】** 取极坐标，记 $c=\cos\theta+\sin\theta$。则

$$
I=\int_{-\pi/4}^{7\pi/4}A(c(\theta))\,\,\mathrm{d}\theta,\qquad
A(c)=\int_0^1r^2|r-c|\,\,\mathrm{d} r
=\begin{cases}
1/4-c/3,&c\le0,\\
1/4-c/3+c^4/6,&0\le c\le1,\\
c/3-1/4,&c\ge1.
\end{cases}
$$

$c\ge1$ 的区间为 $[0,\pi/2]$，贡献 $2/3-\pi/8$；
$c\le0$ 的区间为 $[3\pi/4,7\pi/4]$，贡献 $\pi/4+2\sqrt2/3$。
其余两个区间对称，均可令 $c=\cos t-\sin t$，$0\le t\le\pi/4$。其中

$$
\int_0^{\pi/4}c\,\,\mathrm{d} t=\sqrt2-1,\qquad
\int_0^{\pi/4}c^4\,\,\mathrm{d} t=\int_0^{\pi/4}(1-\sin2t)^2\,\,\mathrm{d} t
=\frac{3\pi}{8}-1.
$$

两侧贡献合计

$$
2\left[\frac{\pi}{16}-\frac{\sqrt2-1}{3}
+\frac16\left(\frac{3\pi}{8}-1\right)\right]
=\frac\pi4+\frac13-\frac{2\sqrt2}{3}.
$$

相加得 $\boxed{I=1+3\pi/8}$。

## 九、（8 分）

设函数 $f(t)$ 是实数域 $\mathbf R$ 上严格递增且连续的奇函数，$\displaystyle I=\iiint\limits_\Omega f(x-y+z)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，$\Omega$ 是由平面 $z=0$，球面 $x^2+y^2+z^2=a^2\ (a>0)$ 所围成的上半球体。试判断 $I$ 的值是大于 $0$，小于 $0$ 或者等于 $0$，请给出理由。

**【解答】** 交换 $x,y$ 保持区域与体积不变。由奇性，

$$
2I=\iiint_\Omega [f(x-y+z)+f(y-x+z)]\,\,\mathrm{d} V
=\iiint_\Omega [f(x-y+z)-f(x-y-z)]\,\,\mathrm{d} V.
$$

由 $f$ 严格递增，差在 $z\ge0$ 上非负，在 $z>0$ 的非空内部严格正。由于被积函数连续，故 $\boxed{I>0}$。
