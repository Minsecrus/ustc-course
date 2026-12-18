---
title: "2021 年春季学期数学分析 A2 第一次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第一次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test1) / [答案](/math/mathematical-analysis-a2/2021-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test1/2021-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test1.pdf)

</div>

## 一、计算（给出必要的计算步骤）（每小题 10 分）

- (1) 对方程 $e^z-xyz=0$，求 $\dfrac{\partial z}{\partial x}$，$\dfrac{\partial^2z}{\partial x^2}$，$\dfrac{\partial^2z}{\partial x\partial y}$。

  **【解答】** **求 $\dfrac{\partial z}{\partial x}$.** 令 $H=e^z-xyz$。在零集上 $xyz=e^z>0$，故 $x,y,z$ 均非零，且 $H_z=e^z-xy=xy(z-1)$。当 $z\ne1$ 时存在光滑局部隐函数，由链式法则

  $$
  (e^z-xy)z_x-yz=0,\qquad
  \boxed{z_x=\frac{yz}{e^z-xy}=\frac{z}{x(z-1)} }.
  $$

  当 $z=1$ 时，若存在具有有限 $x$ 偏导的隐函数，则同一链式关系会给出 $0\cdot z_x=y$，与 $y\ne0$ 矛盾，因此此处没有这样的有限偏导。

  **求 $\dfrac{\partial^2z}{\partial x^2}$.** 在 $z\ne1$ 的局部隐函数分支上，

  $$
  z_x=\frac1x\frac z{z-1},\qquad
  \frac{\,\mathrm{d} }{\,\mathrm{d} z}\frac z{z-1}=-\frac1{(z-1)^2}.
  $$

  故

  $$
  z_{xx}=-\frac{z}{x^2(z-1)}-\frac{z_x}{x(z-1)^2}
  =\boxed{-\frac{z(z^2-2z+2)}{x^2(z-1)^3} }.
  $$

  **求 $\dfrac{\partial^2z}{\partial x\partial y}$.** 当 $z\ne1$ 时，隐函数求导给出 $z_y=z/[y(z-1)]$。因此

  $$
  z_{xy}=\frac{\partial}{\partial y}\frac{z}{x(z-1)}
  =-\frac{z_y}{x(z-1)^2}
  =\boxed{-\frac{z}{xy(z-1)^3} }.
  $$

  局部分支光滑，故 $z_{yx}=z_{xy}$。

- (2) 设 $\mathbf f(x,y)=(e^x\cos y,e^x\sin y)$，求 $\mathbf J\mathbf f$ 和 $\mathbf J(\mathbf f^{-1})$。

  **【解答】** **求 $\mathbf J\mathbf f$.**

  $$
  \boxed{\mathbf J\mathbf f(x,y)=
  \begin{pmatrix}e^x\cos y&-e^x\sin y\\mathrm{e}^x\sin y&e^x\cos y\end{pmatrix} },
  \qquad \det \mathbf J\mathbf f=e^{2x}>0.
  $$

  **求 $\mathbf J(\mathbf f^{-1})$.** 因为 $\mathbf f(x,y+2\pi)=\mathbf f(x,y)$，映射没有整体反函数。但由 $\det \mathbf J\mathbf f=e^{2x}>0$，每一点附近都有光滑局部逆。在 $(u,v)=\mathbf f(x,y)$ 处，

  $$
  \boxed{\mathbf J(\mathbf f^{-1})(u,v)
  =[\mathbf J\mathbf f(x,y)]^{-1}
  =\frac1{u^2+v^2}\begin{pmatrix}u&v\\-v&u\end{pmatrix} }.
  $$

  这里 $\mathbf f^{-1}$ 仅表示选定的局部逆。也可用 $x=\frac12\ln(u^2+v^2)$ 和局部光滑角度 $y=\theta(u,v)$ 求导验证；相邻角度分支相差常数 $2k\pi$，不影响该矩阵。

  注：第一题的隐函数和逆函数导数按正则局部分支理解；题面不主张全局单值逆函数存在。

## 二、（15 分）

将函数 $z=\dfrac1{1-xy}$ 在 $(0,0)$ 处作 Taylor 展开，并求出 $\dfrac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)$，其中 $n$ 和 $m$ 是任意非负整数。

**【解答】** **Taylor 展开.** 当 $|xy|<1$ 时，几何级数给出

$$
\boxed{\frac1{1-xy}=\sum_{k=0}^{\infty}x^ky^k}.
$$

更具体地，令 $K=\lfloor N/2\rfloor$，则

$$
\frac1{1-xy}=\sum_{k=0}^Kx^ky^k+\frac{(xy)^{K+1} }{1-xy}.
$$

若 $r=\sqrt{x^2+y^2}\to0$，余项为 $O(r^{2K+2})=o(r^N)$，故其 $N$ 阶 Taylor 多项式为 $\sum_{k=0}^{\lfloor N/2\rfloor}x^ky^k$。

**高阶偏导.** 由原点 Taylor 级数 $\sum_{k\ge0}x^ky^k$，单项式 $x^ny^m$ 的系数在 $n=m$ 时为 $1$，否则为 $0$。所以

$$
\boxed{\frac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)=
\begin{cases}(n!)^2,&n=m,\\0,&n\ne m.\end{cases} }
$$

该式也包括 $n=m=0$ 的情形。

## 三、（15 分）

设 $f(x,y)=|x-y|\varphi(x,y)$，其中 $\varphi(x,y)$ 在点 $(0,0)$ 的某个邻域内连续，问：

- (1) 当且仅当 $\varphi(x,y)$ 满足什么条件时？偏导数 $f_x'(0,0)$ 和 $f_y'(0,0)$ 存在（需说明理由）。

  **【解答】** 记 $c=\varphi(0,0)$。由于 $f(0,0)=0$，

  $$
  \frac{f(h,0)}h=\frac{|h|}h\varphi(h,0),\qquad
  \frac{f(0,h)}h=\frac{|h|}h\varphi(0,h).
  $$

  由连续性，两式的右极限均为 $c$、左极限均为 $-c$。因此每个偏导存在当且仅当 $c=0$；条件成立时两偏导都为 $0$。故所求充要条件为 $\boxed{\varphi(0,0)=0}$。

- (2) 当且仅当 $\varphi(x,y)$ 满足什么条件时？$f(x,y)$ 在 $(0,0)$ 处可微（需说明理由）。

  **【解答】** 若 $f$ 在原点可微，则偏导存在，故由前问必有 $\varphi(0,0)=0$。反之设该条件成立，由连续性，

  $$
  \frac{|f(x,y)-f(0,0)|}{\sqrt{x^2+y^2} }
  =\frac{|x-y|\,|\varphi(x,y)|}{\sqrt{x^2+y^2} }
  \le\sqrt2|\varphi(x,y)|\longrightarrow0.
  $$

  故 $f$ 可微且微分为零。充要条件仍为 $\boxed{\varphi(0,0)=0}$。

## 四、（10 分）

设 $F(x,y,z)$ 和 $G(x,y,z)$ 有连续偏导数，$\dfrac{\partial(F,G)}{\partial(x,z)}\ne0$，曲线 $\Gamma:\begin{cases}F(x,y,z)=0,\\G(x,y,z)=0\end{cases}$ 过点 $(x_0,y_0,z_0)$，记 $\Gamma$ 在 $oxy$ 平面上的投影曲线为 $L$，求 $L$ 上过点 $(x_0,y_0)$ 的切线方程。

**【解答】** 记 $D_{xz}=\dfrac{\partial(F,G)}{\partial(x,z)}\ne0$，$D_{yz}=\dfrac{\partial(F,G)}{\partial(y,z)}$，均在 $(x_0,y_0,z_0)$ 处计算。

由隐函数定理，在给定空间点附近，交线可由 $y$ 参数化为 $(x(y),y,z(y))$。对 $F=G=0$ 求导并解线性方程组，得 $x'(y_0)=-D_{yz}/D_{xz}$。投影速度为 $(x'(y_0),1)$，必非零，所以切线方程是

$$
D_{xz}(x-x_0)+D_{yz}(y-y_0)=0.
$$

$D_{yz}=0$ 时是 $x=x_0$。此切线对应题给空间点的局部投影支；若全局投影还有别支经过同一平面点，题设未要求各支切线相同。

## 五、（10 分）

设函数 $u=f(x,y)$ 具有二阶连续偏导数，且满足 $\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}=0$，证明函数 $v=f(x^2-y^2,2xy)$ 也满足 $\dfrac{\partial^2v}{\partial x^2}+\dfrac{\partial^2v}{\partial y^2}=0$。

**【解答】** 令 $X=x^2-y^2,Y=2xy$，以下 $f$ 的偏导均在 $(X,Y)$ 处计算。链式法则给出

$$
\begin{aligned}
v_{xx}&=2f_X+4x^2f_{XX}+8xyf_{XY}+4y^2f_{YY},\\
v_{yy}&=-2f_X+4y^2f_{XX}-8xyf_{XY}+4x^2f_{YY}.
\end{aligned}
$$

两式相加得到

$$
\boxed{v_{xx}+v_{yy}=4(x^2+y^2)(f_{XX}+f_{YY})=0},
$$

其中最后一步用了题设的调和条件。

## 六、（10 分）

设平面点集 $D\subset\mathbf R^2$，且 $D$ 上每个连续函数都有界，证明 $D$ 是紧致集。

**【解答】** 若 $D=\varnothing$ 则紧致。否则连续函数 $q\mapsto\|q\|$ 在 $D$ 上有界，故 $D$ 有界。若 $D$ 不闭，取 $p\in\overline D\setminus D$，则

$$
h(q)=\frac1{\|q-p\|},\qquad q\in D,
$$

处处有定义且连续。但存在 $q_k\in D$ 趋于 $p$，从而 $h(q_k)\to+\infty$，与题设矛盾。因此 $D$ 闭。由欧氏空间的闭有界紧致定理，$D$ 为紧集。

## 七、（10 分）

设二元函数 $F(x,y)$ 在 $\mathbf R^2$ 上具有二阶连续偏导数，$F(x,y)=0$ 的解集形成一条不自交的封闭曲线 $L$，记 $L$ 所围成的区域为 $D$。证明：

- (1) $F(x,y)$ 必在区域 $D$ 的内部取到最大值或最小值。

  **【解答】** 由 Jordan 曲线定理，$D^\circ$ 是非空有界连通域，$\partial D^\circ=L$，其闭包紧。由于 $F$ 的零集恰为 $L$，连续函数 $F$ 在 $D^\circ$ 内恒正或恒负，且在 $L$ 上为零。若恒正，$F$ 在紧集 $\overline{D^\circ}$ 的最大值为正，故在内部取得；若恒负，最小值为负，同样在内部取得。

- (2) 若对 $D$ 内任意点 $(x,y)$，$F_{xx}''+F_{yy}''>0$，则 $F(x,y)$ 在 $D$ 内恒小于 $0$。

  **【解答】** 按教材的区域定义，$D$ 指曲线 $L$ 围成的开区域，$\partial D=L$。闭包 $\overline D$ 有界且闭，$F$ 在 $\overline D$ 上连续，在 $L$ 上恒为零。若存在 $p\in D$ 使 $F(p)\ge0$，则 $F$ 在 $\overline D$ 上的最大值一定能在内点取得。确切地说，最大值为正时，任一最大值点都不能在 $L$ 上。最大值为零时，$p$ 就是一个最大值点。

  设 $q\in D$ 为这样的最大值点。将 $F$ 分别沿过 $q$ 的两条坐标直线限制为一元函数，由二阶必要条件得到 $F_{xx}(q)\le0$ 和 $F_{yy}(q)\le0$。这与 $F_{xx}(q)+F_{yy}(q)>0$ 矛盾。因此 $F<0$ 在 $D$ 内恒成立，且 $F=0$ 在边界 $L$ 上成立。

## 八、（10 分）

设二元函数 $z=f(x,y)$ 在 $\mathbf R^2$ 上具有一阶连续偏导数，且满足 $xf_x'(x,y)+yf_y'(x,y)=0$，证明 $f(x,y)$ 是常数。

**【解答】** 固定任意 $(x,y)$，令 $g(t)=f(tx,ty)$，$t>0$。由题设，

$$
g'(t)=xf_x(tx,ty)+yf_y(tx,ty)
=\frac{(tx)f_x(tx,ty)+(ty)f_y(tx,ty)}t=0.
$$

故 $g(t)=g(1)=f(x,y)$。令 $t\to0^+$，利用 $f$ 在原点连续，得 $f(x,y)=f(0,0)$。因此 $f$ 在 $\mathbf R^2$ 上为常数。
