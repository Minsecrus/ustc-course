---
title: "2023 年春季学期数学分析 A2 第二次单元测试试卷参考解答"
---

# 2023 年春季学期数学分析 A2 第二次单元测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test2) / **答案** / [试题+答案](/math/mathematical-analysis-a2/2023-spring-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test2/2023-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test2.pdf)

</div>

## 一、计算累次积分（每小题 15 分）

- (1) 积分域等价于 $0\le y\le\pi,\ 0\le x\le2y$。由连续性可交换积分次序：

  $$
  I=\int_0^\pi e^{y^2}\left[\frac{x^3}{3}-x\right]_0^{2y}\,\mathrm{d} y
  =\int_0^\pi e^{y^2}\left(\frac83y^3-2y\right)\,\mathrm{d} y.
  $$

  直接求导可知其原函数为 $e^{y^2}\left(\dfrac{4y^2}3-\dfrac73\right)$，故

  $$
  \boxed{I=\frac{(4\pi^2-7)e^{\pi^2}+7}{3} }.
  $$

- (2) 积分域为 $x,y,z\ge0,\ x+y+z\le1$。先对 $x$ 积分（$0\le x\le1-y-z$），再令 $s=1-y-z$，则范围为 $0\le y\le1,\ 0\le s\le1-y$。于是

  $$
  I=\int_0^1(1-y)\int_0^{1-y}s e^{-s^2}\,\,\mathrm{d} s\,\mathrm{d} y
  =\frac12\int_0^1(1-y)\left(1-e^{-(1-y)^2}\right)\,\mathrm{d} y.
  $$

  令 $t=1-y$，

  $$
  I=\frac12\int_0^1t(1-e^{-t^2})\,\,\mathrm{d} t
  =\frac12\left[\frac{t^2}{2}+\frac{e^{-t^2} }2\right]_0^1
  =\boxed{\frac1{4e} }.
  $$

## 二、（10 分）

若 $\lambda=0$，则 $\lambda B$ 为空集或单点，显然是零面积集。设 $\lambda\ne0$。任给 $\varepsilon>0$，取有限个矩形覆盖 $B\subset\bigcup_{j=1}^NR_j$，使 $\sum_j|R_j|<\varepsilon/\lambda^2$。则 $\lambda R_j$ 仍为矩形且覆盖 $\lambda B$，且

$$
\sum_j|\lambda R_j|=\lambda^2\sum_j|R_j|<\varepsilon.
$$

因此 $\lambda B$ 为零面积集。

## 三、（10 分）

对 $-1\le x\le1$，令 $a=x^2\in[0,1]$，则

$$
\int_0^1|x^2-y|\,\,\mathrm{d} y=\frac{a^2+(1-a)^2}{2}=x^4-x^2+\frac12.
$$

再对 $x$ 积分得

$$
\boxed{\iint_{[-1,1]\times[0,1]}|x^2-y|\,\mathrm{d} x\,\mathrm{d} y=2\left(\frac15-\frac13+\frac12\right)=\frac{11}{15} }.
$$

## 四、（10 分）

题式中 $a,b\ne0$。对 $0<t\le1$，令 $x=au,\ y=bv$，再在 $uv$ 平面用极坐标，得到

$$
F(t)=2\pi|ab|\int_0^t f(r^2)r\,\,\mathrm{d} r
=\pi|ab|\int_0^{t^2} f(s)\,\,\mathrm{d} s.
$$

由 $f$ 的连续性（$t=1$ 处按闭区间端点取左导数），

$$
F'(t)=2\pi|ab|\,t\,f(t^2),\qquad
\boxed{F'(1)=2\pi|ab|\,f(1)=2\pi|ab|}.
$$

（当 $a,b>0$ 时即 $F'(1)=2\pi ab$。）

## 五、（10 分）

用球坐标 $x=\rho\sin\varphi\cos\theta,\ y=\rho\sin\varphi\sin\theta,\ z=\rho\cos\varphi$，曲面为 $\rho^4=a^3\rho^3\cos^3\varphi$。由 $z^3\ge0$ 知立体位于上半空间，$0\le\varphi\le\pi/2$，径向上界为 $\rho=a^3\cos^3\varphi$。体积为

$$
V=\int_0^{2\pi}\!\,\mathrm{d}\theta\int_0^{\pi/2}\frac{a^9\cos^9\varphi}{3}\sin\varphi\,\,\mathrm{d}\varphi
=\frac{2\pi a^9}{3}\cdot\frac1{10}
=\boxed{\frac{\pi a^9}{15} }.
$$

## 六、（10 分）

令 $u=x/z,\ v=y/z,\ w=xyz$。所围区域对应

$$
\frac14\le u,v\le1,\qquad1\le w\le4.
$$

由 $w=uvz^3>0$ 知 $z>0$，且逆变换为 $z=(w/(uv))^{1/3},\ x=uz,\ y=vz$，故变换一一对应。计算

$$
\frac{\partial(u,v,w)}{\partial(x,y,z)}
=\begin{vmatrix}1/z&0&-x/z^2\\0&1/z&-y/z^2\\yz&xz&xy\end{vmatrix}
=\frac{3xy}{z^2}=3uv.
$$

因此

$$
\begin{aligned}
I&=\int_{1/4}^1\int_{1/4}^1\int_1^4
\frac{uf'(u)+vf'(v)}{3uv}\,\,\mathrm{d} w\,\mathrm{d} v\,\mathrm{d} u
=\int_{1/4}^1\int_{1/4}^1
\left(\frac{f'(u)}v+\frac{f'(v)}u\right)\,\mathrm{d} v\,\mathrm{d} u\\
&=2\Bigl(f(1)-f\bigl(\tfrac14\bigr)\Bigr)\ln4
=\boxed{8\ln2}.
\end{aligned}
$$

## 七、（10 分）

设 $\Delta=\{0\le x_n\le\cdots\le x_1\le1\}$，左端即为 $\Delta$ 上的 $n$ 重积分。立方体 $[0,1]^n$ 按坐标大小的 $n!$ 种排列分成 $n!$ 个有序单纯形，其交叠部分位于有限个超平面 $x_i=x_j$ 上，体积为零。被积函数 $\prod_{j=1}^nf(x_j)$ 在任意坐标置换下不变，置换的雅可比行列式绝对值为 $1$，故各部分上的积分相等。于是

$$
n!\int_\Delta\prod_{j=1}^nf(x_j)\,\,\mathrm{d} x_1\cdots\,\mathrm{d} x_n
=\int_{[0,1]^n}\prod_{j=1}^nf(x_j)\,\,\mathrm{d} x_1\cdots\,\mathrm{d} x_n
=\left(\int_0^1f(t)\,\,\mathrm{d} t\right)^n.
$$

两边除以 $n!$ 即得结论。

## 八、（10 分）

对固定 $x$，由 $f(x,c)=0$ 及 $f_y$ 连续，

$$
f(x,y)=\int_c^yf_y(x,s)\,\,\mathrm{d} s.
$$

由 Cauchy--Schwarz 不等式，

$$
f^2(x,y)\le(y-c)\int_c^yf_y^2(x,s)\,\,\mathrm{d} s
\le(y-c)\int_c^df_y^2(x,s)\,\,\mathrm{d} s.
$$

先对 $y$ 积分，$\int_c^d(y-c)\,\,\mathrm{d} y=(d-c)^2/2$，再对 $x$ 积分，得到

$$
\iint_If^2\,\,\mathrm{d} x\,\mathrm{d} y\le
\frac{(d-c)^2}{2}\iint_If_y^2\,\,\mathrm{d} x\,\mathrm{d} y.
$$
