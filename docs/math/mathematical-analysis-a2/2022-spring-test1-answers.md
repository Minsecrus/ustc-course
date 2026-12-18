---
title: "2022 年春季学期数学分析 A2 第一次单元测试试卷参考解答"
---

# 2022 年春季学期数学分析 A2 第一次单元测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test1) / **答案** / [试题+答案](/math/mathematical-analysis-a2/2022-spring-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test1-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test1/2022-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test1.pdf)

</div>

## 一、计算（给出必要的计算步骤）（每小题 10 分）

- (1) 当 $x\ne y$ 时，中值定理给出介于 $x,y$ 之间的 $\xi$ 使 $F(x,y)=f'(\xi)$；当 $x=y$ 时取 $\xi=x$，等式仍成立。$(x,y)\to(c,c)$ 时 $|\xi-c|\le\max\{|x-c|,|y-c|\}\to0$。由 $f'$ 在 $c$ 连续，所求极限为 $\boxed{f'(c)}$。

- (2) 系数矩阵 $\begin{pmatrix}x&-y\\y&x\end{pmatrix}$ 的行列式为 $x^2+y^2$。原点不满足第二个方程，其他点唯一解为

  $$
  u=\frac{y}{x^2+y^2},\qquad v=\frac{x}{x^2+y^2}.
  $$

  对 $u$、$v$ 分别求微分得

  $$
  \boxed{\,\mathrm{d} u=\frac{-2xy\,\,\mathrm{d} x+(x^2-y^2)\,\,\mathrm{d} y}{(x^2+y^2)^2} },\qquad
  \boxed{\,\mathrm{d} v=\frac{(y^2-x^2)\,\,\mathrm{d} x-2xy\,\,\mathrm{d} y}{(x^2+y^2)^2} },
  \qquad (x,y)\ne(0,0).
  $$

- (3) 由恒等式及余弦级数，

  $$
  \sin^2t=\frac{1-\cos2t}{2}
  =\sum_{k=1}^{\infty}\frac{(-1)^{k+1}2^{2k-1} }{(2k)!}t^{2k}.
  $$

  代入 $t=x^2+y^2$，得原点 Taylor 级数

  $$
  \boxed{\sin^2(x^2+y^2)=
  \sum_{k=1}^{\infty}\frac{(-1)^{k+1}2^{2k-1} }{(2k)!}(x^2+y^2)^{2k} }.
  $$

  它对所有实 $x,y$ 绝对收敛，前几项为

  $$
  (x^2+y^2)^2-\frac13(x^2+y^2)^4+\frac2{45}(x^2+y^2)^6
  +O((x^2+y^2)^8).
  $$

## 二、（10 分）

定义

$$
f(x,y)=\begin{cases}\dfrac{x^3y}{x^6+y^2},&(x,y)\ne(0,0),\\[2mm] 0,&(x,y)=(0,0).\end{cases}
$$

任取单位方向 $(a,b)$。当 $b=0$ 时 $f(ta,tb)=0$；当 $b\ne0$ 时，

$$
\frac{f(ta,tb)-f(0,0)}{t}=\frac{t a^3b}{t^4a^6+b^2}\longrightarrow0\qquad(t\to0).
$$

故任意方向导数存在。沿三次曲线 $y=x^3$ 有 $f(x,x^3)=1/2$（$x\ne0$），故原点不连续，也不可能在原点可微。

## 三、（10 分）

设 $C=(a,b,c)$，取曲面上有切平面的点 $P$。因为题式有定义，$P_z\ne c$；对 $t$ 在 $1$ 附近，$\gamma(t)=C+t(P-C)$ 的两个比值均与 $P$ 处相同。因此 $\gamma$ 是曲面上的直线段，其在 $P$ 的切向量为 $P-C$。通过 $P$ 的切平面含这个方向，故也含固定点 $C=(a,b,c)$。

## 四、（10 分）

在所求二阶导数存在的局部隐函数分支上，令 $P=(x_0,y_0)$，$z_0=z(P)$，$m=\varphi(z_0)$。直线 $y=y_0+m(x-x_0)$ 上 $z=z_0$ 始终满足原方程，局部唯一性给出沿线 $z$ 恒定。沿线求导两次得 $z_x+m z_y=0$ 及 $z_{xx}+2m z_{xy}+m^2z_{yy}=0$。后式乘以 $z_y^2$，用前式（$mz_y=-z_x$）即得所证，不必除以 $z_y$。

## 五、（20 分）

令 $g(x)=f(x,0)=e^{-x}(ax+b)$。若 $(-1,0)$ 为局部极大值点，则 $x=-1$ 必为 $g$ 的局部极大值点，故

$$
0=g'(-1)=e(2a-b),\qquad b=2a.
$$

在此条件下 $g'(x)=-a e^{-x}(x+1)$。若 $a<0$，则 $g$ 在 $-1$ 左侧严格递减、右侧严格递增，故 $-1$ 为严格极小值点，不能满足题设。若 $a>0$，则 $g$ 在 $-1$ 左侧严格递增、右侧严格递减，且

$$
f(x,y)=g(x)-e^{-x}y^2\le g(x).
$$

所以 $(-1,0)$ 为严格局部极大值点。若 $a=0$，则 $b=0$，此时 $f(x,y)=-e^{-x}y^2\le0=f(-1,0)$，仍为局部极大值点，但沿 $y=0$ 可取等号。教材的局部极大定义允许等号，故所求条件为 $\boxed{b=2a,\ a\ge0}$。

## 六、（10 分）

若 $f(x,y,z)=g(r)$，可取 $g(r)=f(r,0,0)$，故 $g$ 在 $r>0$ 可微。链式法则给出 $f_x=g'(r)x/r$、$f_y=g'(r)y/r$、$f_z=g'(r)z/r$，从而三坐标非零时所给三个比值相同。反之，所给等式使 $\nabla f(\mathbf x)\times\mathbf x=0$ 在 $\{xyz\ne0\}$ 成立；因 $f\in C^1(\mathbb R^3)$，由稠密性推广到全空间。对任意 $\rho>0$，$\nabla f$ 在球面 $|\mathbf x|=\rho$ 上正交于其切空间，故沿连接球面任意两点的分段光滑曲线 $f$ 的导数为零，$f$ 在该球面恒定。原点对应 $r=0$，所以 $f$ 只依赖 $r$。

## 七、（10 分）

记 $P=(x_0,y_0)$，$A=f_x,\ B=f_y$；它们在 $P$ 可微。对充分小的 $t\ne0$，令

$$
\Delta(t)=f(x_0+t,y_0+t)-f(x_0+t,y_0)-f(x_0,y_0+t)+f(P).
$$

沿 $x$ 方向应用中值定理，有 $|\xi_t|\le|t|$ 使

$$
\Delta(t)=t[A(x_0+\xi_t,y_0+t)-A(x_0+\xi_t,y_0)].
$$

由 $A$ 在 $P$ 可微，两个值的一阶 $x$ 项抵消，并且两个余项均为 $o(|t|)$，故

$$
\Delta(t)=t[A_y(P)t+o(|t|)],\qquad
\lim_{t\to0}\frac{\Delta(t)}{t^2}=A_y(P).
$$

同样沿 $y$ 方向先用中值定理，再用 $B$ 在 $P$ 的可微性，得到同一极限等于 $B_x(P)$。因此

$$
\boxed{\frac{\partial(f_x)}{\partial y}(P)
=\frac{\partial(f_y)}{\partial x}(P)}.
$$
