---
title: "第 8 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-final-math-upper) / [答案](/math/cmc/cmc-08-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（134 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-math-upper/cmc-08-final-math-upper.tex) · [🗂️ 原合集（第 48-49 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 281-288 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

（前 4 大题为必答题，从 5--10 大题中任选三题）

## 一、填空题

- (1) 设 $x^4+3x^2+2x+1=0$ 的 4 个根为 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$，则

  $$
  \begin{vmatrix}
  \alpha_1 & \alpha_2 & \alpha_3 & \alpha_4\\
  \alpha_2 & \alpha_3 & \alpha_4 & \alpha_1\\
  \alpha_3 & \alpha_4 & \alpha_1 & \alpha_2\\
  \alpha_4 & \alpha_1 & \alpha_2 & \alpha_3
  \end{vmatrix}=\underline{ }.
  $$

  **【解答】** $0$.

  因为该多项式无 3 次项，故 4 个根之和为 0. 行列式的每一列加到第一列即可得到行列式的值为 0.

- (2) 设 $a$ 为实数，关于 $x$ 的方程 $3x^4-8x^3-30x^2+72x+a=0$ 有虚根的充分必要条件是 $a$ 满足 ______ .

  **【解答】** $a>27$ 或 $a<-37$.

  记 $f(x)=3x^4-8x^3-30x^2+72x+a$，则

  $$
  \begin{aligned}
  f'(x)&=12x^3-24x^2-60x+72=12\left(x^3-2x^2-5x+6\right)\\
  &=12(x-1)(x-3)(x+2)
  \end{aligned}
  $$

  $f(x)$ 在 $-2$ 和 $3$ 取得极小值 $-152+a$ 和 $-27+a$. $f(x)$ 在 $1$ 取得极大值 $37+a$. 因此，当且仅当 $a>27$ 或 $a<-37$ 时方程有虚根.

- (3) 计算曲面积分 $I=\displaystyle\iint\limits_S\frac{ax\,\mathrm{d} y\,\mathrm{d} z+(z+a)^2\,\mathrm{d} x\,\mathrm{d} y}{\sqrt{x^2+y^2+z^2} }$（$a>0$ 为常数），其中 $S: z=-\sqrt{a^2-x^2-y^2}$，取上侧，则 $I=$ ______ .

  **【解答】** $-\dfrac{\pi}{2}a^3$.

  令曲面 $S_1:\begin{cases}x^2+y^2\leq a^2\\ z=0\end{cases}$ 取下侧，则 $S_1\cup S$ 为闭下半球面的内侧. 设其内部区域为 $\Omega$，令 $D$ 为 $xOy$ 平面上的圆域 $x^2+y^2\leq a^2$，则利用高斯公式，得

  $$
  \begin{aligned}
  I&=\frac1a\left\{\iint\limits_{S\cup S_1}-\iint\limits_{S_1}\left[ax\,\mathrm{d} y\,\mathrm{d} z+(z+a)^2\,\mathrm{d} x\,\mathrm{d} y\right]\right\}\\
  &=\frac1a\left\{-\iiint\limits_{\Omega}(3a+2z)\,\mathrm{d} V+\iint\limits_{D}a^2\,\mathrm{d} x\,\mathrm{d} y\right\}\\
  &=\frac1a\left\{-2\pi a^4-2\iiint\limits_{\Omega}z\,\mathrm{d} V+\pi a^4\right\}\\
  &=-\pi a^3-\frac2a\int_0^{2\pi}\mathrm{d}\theta\int_0^a r\,\mathrm{d} r\int_{-\sqrt{a^2-r^2} }^{0}z\,\mathrm{d} z\\
  &=-\frac{\pi}{2}a^3.
  \end{aligned}
  $$

- (4) 记两个特征值为 1，2 的 2 阶实对称矩阵的全体为 $\Gamma$. $\forall A\in\Gamma$，$a_{12}$（原文如此）表示 $A$ 的 $(2,1)$ 位置元素，则集合 $\bigcup\limits_{A\in\Gamma}\{a_{21}\}$ 的最小元等于 ______ .

  **【解答】** $-\dfrac12$.

  $A=Q\begin{pmatrix}1&0\\0&2\end{pmatrix}Q^T$，$Q$ 可以表示为 $\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}$ 或 $\begin{pmatrix}\cos t&\sin t\\ \sin t&-\cos t\end{pmatrix}$，所以 $a_{21}=-\sin t\cos t$，立即得到结果.

## 第二题

在空间直角坐标系中设旋转抛物面 $\Gamma$ 的方程为 $z=\dfrac12\left(x^2+y^2\right)$. 设 $P$ 为空间中的平面，它交抛物面 $\Gamma$ 于交线 $C$. 问：$C$ 是何种类型的曲线？证明你的结论.

**【解答】** 交线为抛物线或椭圆.

(1) 如果平面 $P$ 平行于 $z$-轴，则相交曲线 $C=\Gamma\cap P$ 可以经过以 $z$-为旋转轴的旋转，使得 $P$ 平行于 $yz$-平面，$C$ 的形式不变. 所以可不妨设 $P$ 的方程为 $x=c$，交线 $C$ 的方程为

$$
z=\frac12\left(c^2+y^2\right).
$$

将 $C$ 投影到 $yz$-平面上，得到抛物线 $z-\dfrac{c^2}{2}=\dfrac12y^2$. 由于平面 $P$ 平行于 $yz$-平面，故交线为抛物线.

(2) 如果平面 $P$ 不平行于 $z$-轴，设 $P$ 的方程为 $z=ax+by+c$. 代入 $\Gamma$ 的方程 $z=\dfrac12\left(c^2+y^2\right)$（原文如此），得

$$
(x-a)^2+(y-b)^2=a^2+b^2+2c:=R^2
$$

将 $C=\Gamma\cap P$ 垂直投影到 $xy$-平面，得到圆周

$$
(x-a)^2+(y-b)^2=R^2
$$

令 $Q$ 是以这个圆为底的圆柱，则 $C$ 也是圆柱 $Q$ 与平面 $P$ 的交线. 在圆柱 $Q$ 中从上或从下放置半径为 $R$ 的球体，它与平面 $P$ 相切于 $F_1,F_2$，与圆柱 $Q$ 相交于圆 $D_1,D_2$. 对 $C=Q\cap P$ 上的任意一点 $A$，过 $A$ 点的圆柱母线交圆 $D_1$ 于 $B_1$，交圆 $D_2$ 于 $B_2$，则线段 $B_1B_2$ 为定长. 这时，由于球的切线长相等，得到 $|AF_1|+|AF_2|=|AB_1|+|AB_2|=|B_1B_2|$ 为常数，故曲线 $C$ 为椭圆.

## 第三题

证明题：设 $n$ 阶方阵 $A,B$ 满足：秩 $(ABA)=$ 秩 $(B)$. 证明：$AB$ 与 $BA$ 相似.

**【解答】** 设 $A=P\begin{pmatrix}I_r&O\\O&O\end{pmatrix}Q$，$B=Q^{-1}\begin{pmatrix}B_1&B_2\\B_3&B_4\end{pmatrix}P^{-1}$，其中 $P$，$Q$ 为可逆方阵，$B_1$ 为 $r$ 阶方阵，则有

$$
\begin{gathered}
AB=P\begin{pmatrix}B_1&B_2\\O&O\end{pmatrix}P^{-1},\quad BA=Q^{-1}\begin{pmatrix}B_1&O\\B_3&O\end{pmatrix}Q\\
ABA=P\begin{pmatrix}B_1&O\\O&O\end{pmatrix}Q
\end{gathered}
$$

由 $\operatorname{rank} ABA=\operatorname{rank} B_1=\operatorname{rank} B$ 可得，存在矩阵 $X,Y$ 使得 $B_2=B_1X$，$B_3=YB_1$，从而有

$$
\begin{gathered}
AB=P\begin{pmatrix}I&-X\\O&I\end{pmatrix}\begin{pmatrix}B_1&O\\O&O\end{pmatrix}\begin{pmatrix}I&X\\O&I\end{pmatrix}P^{-1}\\
BA=Q^{-1}\begin{pmatrix}I&O\\Y&I\end{pmatrix}\begin{pmatrix}B_1&O\\O&O\end{pmatrix}\begin{pmatrix}I&O\\-Y&I\end{pmatrix}Q
\end{gathered}
$$

因此，$AB$ 与 $BA$ 相似.

## 第四题

对 $R$ 上无穷次可微的（复值）函数 $\varphi(x)$，称 $\varphi\in\mathscr{S}$，如果 $\forall m,k\geq0$ 成立

$$
\sup_{x\in R}\left|x^m\varphi^{(k)}(x)\right|<+\infty.
$$

若 $f\in\mathscr{S}$，可定义 $\hat f(x)=\displaystyle\int_Rf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y\ (\forall x\in R)$. 证明：$\hat f\in\mathscr{S}$，且 $f(x)=\displaystyle\int_R\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y\ (\forall x\in R)$.

**【解答】** 由于 $f\in\mathscr{S}$，因此存在 $M_1>0$ 使得

$$
\left|2\pi ixf(x)\right|\leq\frac{M_1}{x^2+1},\ \forall x\in R\tag{1}
$$

这样 $\displaystyle\int_R(-2\pi iy)f(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y$ 关于 $x\in R$ 一致收敛，从而可得

$$
\frac{\mathrm{d}\hat f(x)}{\mathrm{d}x}=\int_R-2\pi iyf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y.\tag{2}
$$

同理可得

$$
\frac{\mathrm{d}^n\hat f(x)}{\mathrm{d}x^n}=\int_R(-2\pi iy)^nf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y.\tag{3}
$$

利用分部积分法可得

$$
\left(f^{(n)}\right)^{\wedge}(x)=(2\pi ix)^n\hat f(x),\ \forall n\geq0\tag{4}
$$

结合 (3)(4) 并利用 $f\in\mathscr{S}$，可得对任何 $m,k\geq0$，有

$$
x^m\frac{\mathrm{d}^k\hat f(x)}{\mathrm{d}x^k}=\frac{1}{(2\pi i)^m}\int_R\frac{\mathrm{d}^m\left((-2\pi iy)^kf(y)\right)}{\mathrm{d}y^m}\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y
$$

在 $R$ 上有界. 从而 $\hat f\in\mathscr{S}$. 于是 $\displaystyle\int_{-\infty}^{+\infty}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y$ 收敛，

$$
\begin{aligned}
\int_{-A}^{A}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y&=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(t)\mathrm{e}^{2\pi i(x-t)y}\,\mathrm{d} t\\
&=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d} t=\int_{-\infty}^{+\infty}\mathrm{d}t\int_{-A}^{A}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d} t\\
&=\int_{-\infty}^{+\infty}f(x-t)\frac{\sin(2\pi At)}{\pi t}\,\mathrm{d} t=\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d} t+f(x)\qquad\text{(5)}
\end{aligned}
$$

由于 $f\in\mathscr{S}$ 易得积分 $\displaystyle\int_{-\infty}^{+\infty}\left|\frac{f(x-t)-f(x)}{\pi t}\right|\,\mathrm{d} t$ 收敛，从而由黎曼引理可得

$$
\lim_{A\to+\infty}\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d} t=0.\tag{6}
$$

组合 (5)(6) 即得结论成立.

## 第五题（抽象代数）

设 $(F,+,\cdot)$ 是特征为 $p\ (p\neq0)$ 的域，1 和 0 分别为 $F$ 的单位元和零元. 若 $\varphi$ 为其加群 $(F,+)$ 到其乘法半群 $(F,\cdot)$ 的同态，即 $\forall x,y\in F$ 有 $\varphi(x+y)=\varphi(x)\varphi(y)$. 证明：$\varphi$ 要么将 $F$ 的所有元映照为 0，要么将 $F$ 的所有元映照为 1.

**【解答】** 假设 $\varphi$ 不恒为 0，则 $\exists a\in F$ 使得 $\varphi(a)\neq0$. 于是由 $\varphi(0+a)=\varphi(a)$ 可知

$$
\varphi(a)=\varphi(0)\varphi(a)
$$

导致 $\varphi(0)=1$. 进而 $\forall x\in F$ 有

$$
1=\varphi(0)=\varphi(\underbrace{x+\cdots+x}_{p})=\left(\varphi(x)\right)^p,\quad \left(\varphi(x)\right)^p-1=0
$$

注意到 $\mathrm{Ch}F=p$，$p$ 为素数，故有 $\forall a,b\in F$，

$$
(a+b)^p=a^p+b^p,\quad\text{进而}\quad (a-b)^p=a^p-b^p.
$$

结果由 $\left(\varphi(x)\right)^p-1=0$ 可得 $\left(\varphi(x)-1\right)^p=0$，即 $\varphi(x)=1$.

## 第六题（实变函数）

(1) 设 $E$ 是三分 Cantor 集，证明 $\chi_E(x)$ 不是 $[0,1]$ 上的有界变差函数.

(2) 设 $E\subset[0,1]$，证明 $\chi_E(x)$ 在 $[0,1]$ 上有界变差的充要条件是 $E$ 的边界点集是有限集.

**【解答】** (1) 做 $[0,1]$ 的划分 $\Delta: 0=x_0<x_1<\cdots<x_n=1$，其中

$$
x_0\in E,\ x_2\in E,\ \cdots,\ x_n\in E;\quad x_1\notin E,\ x_3\notin E,\ \cdots,\ x_{n-1}\notin E.
$$

构造如下：$\forall n\geq1$，先取 $x_0=0$，$x_2,x_4,x_{n-2}\in E$，$x_n=1$. 由 $E$ 的构造知：

$$
[x_0,x_2],\ [x_2,x_4],\ \cdots,\ [x_{n-2},x_n]
$$

中有无穷多不属于 $E$ 的点，取 $x_1\in(x_0,x_2)\setminus E$，$x_3\in(x_2,x_4)\setminus E$，$\cdots$，$x_{n-1}\in(x_{n-2},x_n)\setminus E$，于是

$$
\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|=n.
$$

当 $n\to\infty$ 时，$\displaystyle\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\to\infty$，即 $\bigvee\limits_0^1\left(\chi_E(x)\right)=+\infty$.

(2) 证明：($\Rightarrow$) 反证法. 假设 $E$ 有无穷多边界点 $\{c_j\}_{j=1}^\infty$. $\forall n>1$，造 $[0,1]$ 的分划 $\Delta$ 如下：取 $x_0=0$，在 $\{c_j\}_{j=1}^\infty$ 中任取 $n$ 个点按大小排列记作 $\{c_1,\cdots,c_n\}$.

由边界点的定义：$\forall\varepsilon>0$，$U(c_i,\varepsilon)\cap E\neq\varnothing$ 且 $U(c_i,\varepsilon)\cap\mathscr{C}E\neq\varnothing\ (1\leq i\leq n)$. 对

$$
0<\varepsilon<\frac12\min\left\{c_{i+1}-c_i,\ i=1,2,\cdots,n-1\right\},
$$

若取 $x_0\in E$，取 $x_1\in(x_0,c_1+\varepsilon)\cap\mathscr{C}E$，$x_2\in(x_1,c_2+\varepsilon)\cap E$，

$$
x_3\in(x_2,c_3+\varepsilon)\cap\mathscr{C}E,\quad x_4\in(x_3,c_4+\varepsilon)\cap E,\ \cdots;
$$

若 $x_{n-2}\in\mathscr{C}E$，取

$$
x_{n-1}\in(x_{n-2},c_{n-1}+\varepsilon)\cap E,\quad x_n=1.
$$

于是 $\displaystyle\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\geq n-1$，当 $n\to\infty$ 时，

$$
\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\to\infty,
$$

即 $\bigvee\limits_0^1\left(\chi_E(x)\right)=+\infty$. 与 $\chi_E(x)$ 在 $[0,1]$ 上有界变差矛盾，故假设不真.

($\Leftarrow$) 设 $c_1,c_2,\cdots,c_m$ 是 $E$ 的边界点，$m$ 有限. 对任意 $[0,1]$ 分划 $\Delta: 0=x_0<x_1<\cdots<x_n=1$，$n$ 各小区间

$$
[x_i,x_{i+1}]\ (0\leq i\leq n-1)
$$

中至多 $m$ 个含有 $\{c_i\}_{i=1}^m$ 的点，也即

$$
[x_i,x_{i+1}]\ (0\leq i\leq n-1)
$$

中至多 $m$ 个小区间中既有 $E$ 的点同时也有 $\mathscr{C}E$ 的点. 由 $\chi_E(x)$ 的定义，有

$$
\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|=\begin{cases}1, & x_i\in E,\ x_{i-1}\in\mathscr{C}E,\ \text{or}\ x_{i-1}\in E,\ x_i\in\mathscr{C}E\\[2pt] 0, & x_i,x_{i-1}\in E,\ \text{or}\ x_i,x_{i-1}\in\mathscr{C}E.\end{cases}
$$

于是

$$
\sum_{i=1}^n\left|\chi_E(x_i)-\chi_E(x_{i-1})\right|\leq m\Rightarrow\bigvee\limits_0^1\left(\chi_E(x)\right)\leq m<\infty.
$$

## 第七题（微分几何）

设 $S$ 为三维欧式空间中的一张连通光滑的正则曲面，过 $S$ 上每一点都存在不同的三条直线落在曲面 $S$ 上. 证明：$S$ 是平面的一部分.

**【解答】** 设 $k_1,k_2$ 为曲面 $S$ 的两个主曲率，它对应的单位主方向为 $e_1,e_2$. 设 $v$ 是 $p\in S$ 点处单位切向量，它与 $e_1$ 的交角为 $\theta$，则沿 $v$ 的方向法曲率为

$$
k_n(v)=k_1\cos^2\theta+k_2\sin^2\theta.
$$

在 $p\in S$ 点记 $\sigma$ 为曲面法向量 $N$ 和 $v$ 张成的平面，它截曲面 $S$ 为曲线 $C$，$C$ 称为 $S$ 沿 $v$ 方向的法截线，则法曲率 $k_n(v)$ 等于法截线 $C$ 在平面 $\sigma$ 上 $p$ 点处的相对曲率.

因为 $p$ 点处沿三个不同方向 $v_1,v_2,v_3$ 的法截线 $C$ 为直线，故存在不同的 $\theta_1,\theta_2,\theta_3\ (0\leq\theta_1,\theta_2,\theta_3<\pi)$ 使得

$$
\begin{aligned}
k_n(v_1)&=k_1\cos^2\theta_1+k_2\sin^2\theta_1=0;\\
k_n(v_2)&=k_1\cos^2\theta_2+k_2\sin^2\theta_2=0;\\
k_n(v_3)&=k_1\cos^2\theta_3+k_2\sin^2\theta_3=0.
\end{aligned}
$$

如果 $(k_1,k_2)\neq(0,0)$，则存在 $\varepsilon_1=\pm1$，$\varepsilon_2=\pm1$，有

$$
\begin{aligned}
\sin\theta_1\cos\theta_2+\varepsilon_1\cos\theta_1\sin\theta_2&=\sin(\theta_1+\varepsilon_1\theta_2)=0;\\
\sin\theta_1\cos\theta_3+\varepsilon_2\cos\theta_1\sin\theta_3&=\sin(\theta_1+\varepsilon_2\theta_3)=0;\\
\sin\theta_2\cos\theta_3-\varepsilon_1\varepsilon_2\cos\theta_2\sin\theta_3&=\sin(\theta_2-\varepsilon_1\varepsilon_2\theta_3)=0.
\end{aligned}
$$

由于 $0\leq\theta_1,\theta_2,\theta_3<\pi$，所以有

$$
\theta_1+\varepsilon_1\theta_2=0,\quad\theta_1+\varepsilon_2\theta_3=0,\quad\theta_2-\varepsilon_1\varepsilon_2\theta_3=0.
$$

于是推出 $\theta_1,\theta_2,\theta_3$ 必有两个相同，矛盾. 故在曲面 $S$ 的任何点 $p$ 有 $k_1=k_2=0$.

由此推出 Weingarten 变换 $W\equiv0$. 将曲面 $S$ 参数化为 $x(u,v)$，它的法向量为 $N(u,v)$，则有

$$
W(x_u)=-N_u=0,\quad W(x_v)=-N_v=0.
$$

故法向量 $N$ 为常向量. 再由 $x_u\cdot N=x_v\cdot N=0$，得到 $x\cdot N=c$ 为常数，故 $S$ 落在一张平面上.

## 第八题（数值分析）

考虑求解一阶常微分方程的初值问题 $\begin{cases}y'=f(x,y)\\ y(x_0)=y_0\end{cases}$ 的 Runge-Kutta 法.

(1) 确定下列三级三阶 Runge-Kutta 法中的所有特定参数化：

$$
y_{n+1}=y_n+h\left(c_1K_1+c_2K_2+c_3K_3\right),
$$

其中 $K_1=f(x_n,y_n)$，$K_2=f(x_n+ah,y_n+b_{21}hK_1)$，

$$
K_3=f(x_n+a_3h,y_n+b_{31}hK_1+b_{32}hK_2)
$$

(2) 讨论上述 Runge-Kutta 法格式的稳定性.

**【解答】** (1) 对 $y'=f(x,y)$ 两边取积分得

$$
y(x_{n+1})=y(x_n)+\int_{x_n}^{x_{n+1} }f\left(x,y(x)\right)\,\mathrm{d} x
$$

由 Simpson 公式，有

$$
\begin{aligned}
y(x_{n+1})=y(x_n)&+\frac h6\Big[f\left(x_n,y(x_n)\right)+4f\left(x_n+h/2,y(x_n+h/2)\right)\\
&+f\left(x_{n+1},y(x_{n+1})\right)\Big]+o\left(h^5\right)
\end{aligned}
$$

由此可令 $c_1=\dfrac16$，$c_2=\dfrac46$，$c_3=\dfrac16$.

令 $y_n=y(x_n)$，可得

$$
\begin{aligned}
y(x_{n+1})-y_{n+1}={}&\frac{2h}{3}\Big[f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)\Big]\\
&+\frac h6\Big[f\left(x_{n+1},y(x_{n+1})\right)-f\left(x_n+a_3h,y_n+b_{32}hK_1+b_{32}hK_2\right)\Big]
\end{aligned}
$$

（其中第二个方括号内的 $b_{32}hK_1$ 原文如此）. 我们只需要选取参数化 $a_2,a_3,b_{21},b_{31},b_{32}$ 使得上式右端为 $O\left(h^4\right)$.

注意到 $y'(x_n)=f\left(x_n,y(x_n)\right)$，记 $f_n=f\left(x_n,y(x_n)\right)$，将 $y(x_n+h/2)$ 做 Taylor 展开得

$$
\begin{aligned}
&f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)\\
={}&f\left(x_n+h/2,y(x_n)+hf_n/2+h^2y''(x_n)/8+O\left(h^3\right)\right)\\
&-f\left(x_n+a_2h,y_n+b_{21}hK_1\right)
\end{aligned}
$$

为了使得上式达到精度的要求，应取 $a_2=\dfrac12$，$b_{21}=\dfrac12$. 于是利用 Taylor 展开有

$$
\begin{aligned}
&f\left(x_n+h/2,y(x_n+h/2)\right)-f\left(x_n+h/2,y_n+hK_1/2\right)\\
={}&\frac{h^2}{8}y''(x_n)f_y(x_n,y_n)+O\left(h^3\right)
\end{aligned}
$$

另一方面

$$
\begin{aligned}
&f\left(x_n+h,y(x_n+h)\right)-f\left(x_n+a_3h,\ y_n+b_{31}hf_n+b_{32}hf\left(x_n+h/2,y_n+h/2\,f_n\right)\right)\\
={}&f\left(x_n+h,y(x_n)+hf_n+h^2y''(x_n)/2+O\left(h^3\right)\right)\\
&-f\left(x_n+a_3h,y_n+(b_{31}+b_{32})hf_n+b_{32}h^2/2\left(f_x(x_n,y_n)+f_y(x_n,y_n)f_n\right)+O\left(h^3\right)\right)
\end{aligned}
$$

为了使得上式达到给定的精度，令 $a_3=1$，$b_{31}+b_{32}=1$. 注意到

$$
y''(x_n)=f_x(x_n,y_n)+f_y(x_n,y_n)f_n,
$$

再次利用泰勒展开得

$$
\begin{aligned}
&f\left(x_n+h,y(x_n+h)\right)-f\left(x_n+a_3h,\ b_{31}hf_n+b_{32}hf\left(x_n+h/2,y_n+h/2\,f_n\right)\right)\\
={}&\frac{h^2}{3}\left(1-b_{32}\right)y''(x_n)f_y(x_n,y_n)+O\left(h^3\right)
\end{aligned}
$$

综合上面的结果得

$$
y(x_{n+1})-y_{n+1}=\frac{h^3}{12}\left(2-b_{32}\right)y''(x_n)f_y(x_n,y_n)+O\left(h^4\right)
$$

令 $h_{32}=2$（原文如此），得到三级三阶 Runge-Kutta 格式的所有参数.

(2) 下面讨论格式的稳定性. 对微分方程 $y'=\lambda y$ 应用上述 Runge-Kutta 格式，得

$$
K_1=\lambda y_n,\quad K_2=\lambda\left(1+\frac12\lambda h\right)y_n,\quad K_3=\lambda\left(1+\lambda h+(\lambda h)^2\right)y_n
$$

从而有 $y_{n+1}=\left(1+\lambda h+\dfrac12(\lambda h)^2+\dfrac16(\lambda h)^3\right)y_n$，故格式稳定的条件是

$$
\left|1+\lambda h+\frac12(\lambda h)^2+\frac16(\lambda h)^3\right|<1.
$$

## 第九题（复变函数）

设函数 $f(z)$ 在单位圆 $|z|<1$ 内解析，并且 $|f(z)|\leq M\ (M>0)$，$M$ 为常数. 证明：

$$
|f'(0)|\leq M-\frac{|f(0)|^2}{M}.
$$

**【解答】** 令 $w=w(z)=\dfrac{f(z)}{M}$，做变换 $F(z)=\dfrac{w(z)-w(0)}{1-\overline{w(0)}w(z)}$，这里 $w(0)=\dfrac{f(0)}{M}$. 则该变换把单位圆 $|w|<1$ 映射为 $|F(z)|<1$. 由施瓦兹引理 $|F'(0)|\leq1$. 由于

$$
F'(z)\big|_{z=0}=\left(\frac{w(z)-w(0)}{1-\overline{w(0)}w(z)}\right)'\Bigg|_{z=0}=\frac{w'(0)}{1-|w(0)|^2}=\frac{f'(0)M}{M^2-|f(0)|^2}
$$

则 $\left|\dfrac{f'(0)M}{M^2-|f(0)|^2}\right|\leq1$，$|f'(0)|M\leq\left|M^2-|f(0)|^2\right|$. 由于在单位圆 $|z|<1$ 内

$$
|f(z)|\leq M\ (M>0),
$$

特别地有 $|f(0)|\leq M$.

于是 $\left|M^2-|f(0)|^2\right|=M^2-|f(0)|^2$，即 $|f'(0)|M\leq M^2-|f(0)|^2$.

## 第十题（概率统计）

设 $\{X_n\}$ 是独立同分布的随机变量序列，且

$$
P(X_n=0)=P(X_n=a)=\frac12
$$

其中常数 $a>0$. 记 $Y_n=\displaystyle\sum_{k=1}^n\frac{X_k}{2^k}$，求 $Y_n$ 的特征函数，并证明其分布收敛于区间 $[0,a]$ 上的均匀分布.

**【解答】** $X_k$ 的特征函数为

$$
f_{X_k}(t)=E\mathrm{e}^{itX_k}=\frac12\left(\mathrm{e}^{iat}+1\right)=\exp\left\{\frac{iat}{2}\right\}\cos\frac{at}{2}\quad(k=1,2,\cdots)
$$

所以 $X_k/2^k$ 的特征函数为

$$
f_{X_k/2^k}(t)=f_{X_k}\left(t/2^k\right)=\exp\left\{\frac{iat}{2^{k+1} }\right\}\cos\frac{at}{2^{k+1} }
$$

于是应用 $\cos\dfrac{at}{2^2}\cos\dfrac{at}{2^3}\cdots\cos\dfrac{at}{2^{n+1} }=\dfrac{1}{2^n}\dfrac{\sin\dfrac{at}{2} }{\sin\dfrac{at}{2^{n+1} } }$ 得 $Y_n$ 的特征函数为

$$
\begin{aligned}
f_{Y_n}(t)&=\prod_{k=1}^nf_{X_k/2^k}(t)=f_{X_k}\left(t/2^k\right)=\cos\frac{at}{2^2}\cos\frac{at}{2^3}\cdots\cos\frac{at}{2^{n+1} }\exp\left\{iat\left[\frac{1}{2^2}+\cdots+\frac{1}{2^{k+1} }\right]\right\}\\
&=\frac{1}{2^n}\frac{\sin\dfrac{at}{2} }{\sin\dfrac{at}{2^{n+1} } }\exp\left\{\frac{iat}{2}\left(1-\frac{1}{2^n}\right)\right\}
\end{aligned}
$$

应用 $\displaystyle\lim_{n\to\infty}\frac{\sin\dfrac{at}{2^{n+1} } }{\dfrac{at}{2^{n+1} } }=1$，$\displaystyle\lim_{n\to\infty}\frac{1}{2^n}=0$，以及

$$
\exp\left(\frac{iat}{2}\right)-\exp\left(-\frac{iat}{2}\right)=2i\sin\frac{at}{2}
$$

得 $\displaystyle\lim_{n\to\infty}f_{Y_n}(t)=\frac{2}{at}\exp\left(\frac{iat}{2}\right)\sin\frac{at}{2}=\frac{1}{iat}\left[\exp(iat)-1\right]$.

由于在区间 $[0,a]$ 上均匀分布随机变量的特征函数

$$
\varphi(t)=\frac{1}{iat}\left[\exp(iat)-1\right]
$$

所以 $Y_n$ 的分布收敛于区间 $[0,a]$ 上均匀分布.
